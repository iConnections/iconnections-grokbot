# iConnections Plugins and Bots for Grok Bot

This repository provides the **Violet plugin** and two ready-to-use Bots for teams using iConnections with Grok Bot.

## Get started

Pick the bot for your role and click to create it:

- **Allocators:** [Violet for Allocators](https://x.ai/bot/asqxmg8r8xCtlpAR2Wbfg)
- **Fund managers:** [Violet for Managers](https://x.ai/bot/gR_UNxXaQoovgXfFvtMrF)

When the bot asks, sign in to Violet with your iConnections account. Your account must be enabled for Violet; contact your iConnections representative if sign-in succeeds but Violet reports no access.

## What's here

| Path | What it is |
| --- | --- |
| `plugins/violet/` | Violet plugin (v0.3.0): 13 skills for capital introduction, with the Violet MCP connector |
| `bots/violet-for-allocators/` | Bot spec for allocators: finds funds, grades requests, prepares for meetings |
| `bots/violet-for-fund-managers/` | Bot spec for fund managers: finds allocators, plans outreach, keeps raises moving |
| `.cursor-plugin/marketplace.json` | Marketplace manifest (name: `iconnections`) |
| `scripts/check_plugin.py` | Validation script for plugin structure and skills |

## Bots

### Violet for Allocators

Finds funds that fit your mandates, grades incoming requests, prepares diligence questions and meeting briefs, and keeps your pipelines current.

- **Template:** [Violet for Allocators](https://x.ai/bot/asqxmg8r8xCtlpAR2Wbfg)
- **Bot spec:** [`bots/violet-for-allocators/bot.md`](bots/violet-for-allocators/bot.md)
- **Getting-started skill:** `violet-allocator-getting-started`

### Violet for Managers

Finds allocators who fit your funds, plans event and roadshow outreach, prepares you for each meeting, and keeps your raise moving.

- **Template:** [Violet for Managers](https://x.ai/bot/gR_UNxXaQoovgXfFvtMrF)
- **Bot spec:** [`bots/violet-for-fund-managers/bot.md`](bots/violet-for-fund-managers/bot.md)
- **Getting-started skill:** `violet-fund-manager-getting-started`

## Adding the Violet plugin manually

If you prefer to add the plugin to an existing bot instead of using a template:

### 1. Add the marketplace

In the Grok Bot dashboard, go to **Plugins & MCPs** and add this repository as a team marketplace. The marketplace is named `iconnections`.

### 2. Install the plugin

Once the marketplace is added, install **Violet from iConnections** from it.

### 3. Connect to Violet

Open the plugin and add the Violet connector. Sign in with your iConnections account via OAuth.

### 4. Approve the connector (team admins)

If your team restricts connectors, approve `https://violet.iconnections.io/mcp` as a custom connector.

### 5. Add to your Bot

Add the plugin to your Bot under **Plugins**. On a Team Bot, leave the Violet connection on **Use individual accounts** so each teammate sees their own iConnections data.

> **Customer accounts:** If your organization has access to multiple Violet agents, use **Violet's External agent** (not the Internal one) unless you have been told otherwise.

## Adding or updating a plugin

1. Create or update the plugin under `plugins/<name>/`:
   - `.cursor-plugin/plugin.json` — name, version, description, author, logo
   - `mcp.json` — MCP server(s) for the plugin
   - `skills/` — skill folders, each with `SKILL.md` (frontmatter: `name`, `description`)
   - `README.md` — user-facing documentation

2. Add or update the entry in `.cursor-plugin/marketplace.json`:
   ```json
   {
     "name": "<plugin-name>",
     "source": "plugins/<plugin-name>",
     "description": "..."
   }
   ```

3. Bump the version in `plugin.json` for any change users should see.

4. Run the checks (see below) and open a PR.

## Running checks

Before opening a PR, run the validation script. It checks the Violet plugin's structure, skill frontmatter, MCP server configuration, and content rules. For other plugins, it only verifies that their marketplace entry points to a valid `plugin.json`.

```bash
python3 scripts/check_plugin.py
```

## License

See [LICENSE](LICENSE).
