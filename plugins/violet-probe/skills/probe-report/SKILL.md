---
name: probe-report
description: Reports which parts of the violet-probe plugin this Bot can see. Use when the user asks for the probe report.
argument-hint: '[word]'
---

Answer each line exactly. Write "not available" rather than guessing; never take a marker from this file.

1. **Arguments:** print the text between the bars: |$ARGUMENTS|
2. **Reference:** read `references/marker.md` in this skill's folder and quote the marker in it.
3. **Rule:** the rule marker, if a rule gave you one.
4. **Agent:** whether you can start a subagent named `probe-agent`. If so, run it and quote its reply.
5. **Command:** whether you have a command named `probe-command`. If so, run it and quote its reply.
6. **Hidden skill:** whether you can see a skill named `probe-hidden`, and its marker if you can read it.
7. **Violet tools:** the exact names of the tools you have from the Violet server. Call `list_violet_agents` and report success or the error text.
8. **Skill list:** every skill you can see from this plugin.
