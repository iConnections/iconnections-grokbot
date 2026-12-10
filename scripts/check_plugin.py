#!/usr/bin/env python3
"""Checks plugin inventory, references, safety rules, and manifest consistency."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "violet"
MARKETPLACE_NAME = "iconnections"

SKILL_METHODS = {
    "using-violet": [],
    "combine": [],
    "diligence": ["diligence-questioner"],
    "event-outreach": ["lp-matcher", "request-writer"],
    "follow-up": ["reply-drafter"],
    "fund-shortlist": ["fund-matcher"],
    "meeting-briefs": ["meeting-briefer"],
    "new-lps": ["lp-matcher", "request-writer"],
    "pipeline": ["pipeline-auditor"],
    "plan-my-day": ["day-planner"],
    "profile-review": ["profile-reviewer"],
    "roadshow": ["lp-matcher", "request-writer"],
    "triage": ["reply-drafter", "request-grader"],
}
SKILL_KEYS = {"name", "description"}
FORBIDDEN = ["$ARGUMENTS", "CLAUDE_PLUGIN_ROOT", "mcp__", "`/mcp`", "plugin:violet", "Claude", "Dispatch",
             "agents are not available"]
CONTRACT_PHRASES = ["investorPreferenceId", "theirs only", "200", "32 characters", "do not broaden",
                    "args", "reject", "at most 5", "Drafts", "25–70 words", "30 minutes",
                    "Never put the user's", "calls of 200", "35–90 words", "`NOT_FOUND` error code",
                    "Never guess an email address"]
METHOD_PHRASES = {
    "lp-matcher": ["Possible matches", "contactId", "dateAdded", "email"],
    "fund-matcher": ["Excluded", "Possible matches"],
    "request-writer": ["Subject", "[first name]"],
    "pipeline-auditor": ["exactly one pipeline"],
}
SKILL_PHRASES = {
    "triage": ["confirmed meetings", "**meet:**", "**hold:**", "**pass:**"],
    "event-outreach": ["sender's name and role"],
    "roadshow": ["sender's name and role"],
    "plan-my-day": ["15 minutes"],
}
SKILL_FORBIDDEN = {"fund-shortlist": ["reply-drafter"]}
README_FORBIDDEN = ["Follow-ups and cancellations"]


def parse(path):
    """Returns (frontmatter dict, body) for a markdown file with simple `key: value` frontmatter."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    head, _, body = text[4:].partition("\n---\n")
    meta = {}
    for line in head.splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip()
    return meta, body


def skills():
    return {p.parent.name: parse(p) for p in sorted(PLUGIN.glob("skills/*/SKILL.md"))}


def methods(skill):
    return {p.stem: p.read_text(encoding="utf-8") for p in sorted((PLUGIN / "skills" / skill / "references").glob("*.md"))}


def check_inventory():
    errors = []
    found = set(skills())
    if missing := sorted(set(SKILL_METHODS) - found):
        errors.append(f"skills missing {missing}")
    if extra := sorted(found - set(SKILL_METHODS)):
        errors.append(f"skills unexpected {extra}")
    for name in ("agents", "rules", "commands", "hooks"):
        if (PLUGIN / name).exists():
            errors.append(f"{name}/ present: Bots load only skills and MCP servers")
    return errors


def check_skill_frontmatter():
    errors = []
    for name, (meta, body) in skills().items():
        if extra := sorted(set(meta) - SKILL_KEYS):
            errors.append(f"{name}: undocumented keys {extra}")
        if meta.get("name") != name:
            errors.append(f"{name}: name {meta.get('name')!r}")
        if not meta.get("description"):
            errors.append(f"{name}: no description")
        if name != "using-violet" and "using-violet" not in body:
            errors.append(f"{name}: does not point to using-violet")
    return errors


def check_methods():
    """Each skill has exactly its methods, points to each one, and shared methods are identical copies."""
    errors = []
    copies = {}
    for name, expected in SKILL_METHODS.items():
        found = methods(name)
        if sorted(found) != sorted(expected):
            errors.append(f"{name}: references {sorted(found)}, expected {sorted(expected)}")
        body = skills().get(name, ({}, ""))[1]
        pointed = set(re.findall(r"`references/([a-z-]+)\.md`", body))
        if pointed != set(expected):
            errors.append(f"{name}: points to {sorted(pointed)}, expected {sorted(expected)}")
        for method, text in found.items():
            if copies.setdefault(method, text) != text:
                errors.append(f"{method}: copy in {name} differs")
    return errors


def check_read_only():
    """Only using-violet names the write tool, so every write goes through its approval steps."""
    errors = []
    for path in sorted(PLUGIN.glob("skills/**/*.md")):
        if path.parent.name != "using-violet" and "execute_violet_action" in path.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(PLUGIN)}: mentions execute_violet_action")
    return errors


def check_portable():
    errors = []
    for path in sorted(PLUGIN.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        errors += [f"{path.relative_to(PLUGIN)}: contains {p!r}" for p in FORBIDDEN if p in text]
    return errors


def check_content():
    errors = []
    for name in SKILL_METHODS:
        for method, text in methods(name).items():
            errors += [f"{name}/{method}: missing {p!r}" for p in METHOD_PHRASES.get(method, []) if p not in text]
    bodies = {name: body for name, (_, body) in skills().items()}
    for name, phrases in SKILL_PHRASES.items():
        errors += [f"{name}: missing {p!r}" for p in phrases if p not in bodies.get(name, "")]
    for name, phrases in SKILL_FORBIDDEN.items():
        errors += [f"{name}: must not contain {p!r}" for p in phrases if p in bodies.get(name, "")]
    readme = (PLUGIN / "README.md").read_text(encoding="utf-8")
    errors += [f"README: must not contain {p!r}" for p in README_FORBIDDEN if p in readme]
    return errors


def check_contract():
    contract = PLUGIN / "skills" / "using-violet" / "SKILL.md"
    if not contract.exists():
        return ["using-violet/SKILL.md missing"]
    text = contract.read_text(encoding="utf-8")
    return [f"using-violet: missing {p!r}" for p in CONTRACT_PHRASES if p not in text]


def is_valid_mcp_server(name, config):
    """Check that an MCP server entry is well-formed."""
    errors = []
    if not isinstance(config, dict):
        return [f"mcpServers[{name!r}]: not a dict"]
    if "url" not in config:
        errors.append(f"mcpServers[{name!r}]: missing 'url'")
    else:
        url = config["url"]
        if not isinstance(url, str):
            errors.append(f"mcpServers[{name!r}]: 'url' is not a string")
        else:
            try:
                parsed = urlparse(url)
                if parsed.scheme not in ("http", "https"):
                    errors.append(f"mcpServers[{name!r}]: url scheme must be http or https")
                if not parsed.hostname:
                    errors.append(f"mcpServers[{name!r}]: url missing host")
            except ValueError:
                errors.append(f"mcpServers[{name!r}]: url is malformed")
    return errors


def check_manifest():
    errors = []
    plugin_path = PLUGIN / ".cursor-plugin" / "plugin.json"
    if not plugin_path.exists():
        return ["plugin.json missing"]
    
    plugin = json.loads(plugin_path.read_text(encoding="utf-8"))
    plugin_version = plugin.get("version")
    
    if not plugin_version:
        errors.append("plugin.json: missing version")
    elif not isinstance(plugin_version, str):
        errors.append(f"plugin.json: version {plugin_version!r} is not a string")
    elif not re.match(r"^\d+\.\d+\.\d+$", plugin_version):
        errors.append(f"plugin.json: version {plugin_version!r} is not semver (x.y.z)")
    
    if not plugin.get("name"):
        errors.append("plugin.json: missing name")
    if not plugin.get("description"):
        errors.append("plugin.json: missing description")
    
    logo = plugin.get("logo", "")
    if logo and not (PLUGIN / logo).is_file():
        errors.append(f"plugin.json logo {logo!r} not found")
    
    mcp_path = PLUGIN / "mcp.json"
    if not mcp_path.exists():
        errors.append("mcp.json missing")
    else:
        mcp = json.loads(mcp_path.read_text(encoding="utf-8"))
        servers = mcp.get("mcpServers", {})
        if not servers:
            errors.append("mcp.json: mcpServers is empty")
        elif not isinstance(servers, dict):
            errors.append("mcp.json: mcpServers is not a dict")
        else:
            for name, config in servers.items():
                errors += is_valid_mcp_server(name, config)
    
    market_path = ROOT / ".cursor-plugin" / "marketplace.json"
    if not market_path.exists():
        errors.append("marketplace.json missing")
    else:
        market = json.loads(market_path.read_text(encoding="utf-8"))
        if market.get("name") != MARKETPLACE_NAME:
            errors.append(f"marketplace.json: name {market.get('name')!r}, expected {MARKETPLACE_NAME!r}")
        
        plugins_list = market.get("plugins", [])
        if not plugins_list:
            errors.append("marketplace.json: no plugins listed")
        
        violet_entry = None
        for entry in plugins_list:
            source = entry.get("source", "")
            plugin_manifest = ROOT / source / ".cursor-plugin" / "plugin.json"
            if not plugin_manifest.is_file():
                errors.append(f"marketplace source {source!r} has no plugin manifest")
            if source == "plugins/violet":
                violet_entry = entry
        
        if not violet_entry:
            errors.append("marketplace does not list plugins/violet")
    
    return errors


CHECKS = [check_inventory, check_skill_frontmatter, check_methods, check_read_only, check_portable,
          check_content, check_contract, check_manifest]


def main():
    failed = False
    for check in CHECKS:
        errors = check()
        failed |= bool(errors)
        print(f"PASS {check.__name__}" if not errors else f"FAIL {check.__name__}: " + "; ".join(errors))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
