# INBOX Plugins

Plugins for INBOX (useinbox.com). Built for Claude, and also installable in OpenAI Codex.

| Plugin | What it does |
|---|---|
| [inbox-email-team](plugins/inbox-email-team) | An email marketing team that works on top of INBOX |

## Installation in Claude

1. In Claude, open **Customize > Plugins**.
2. Select **Add > Add marketplace** and enter the address of this repository.
3. Add the **inbox-email-team** plugin.
4. In the plugin's **Connectors** tab, add USEINBOX and sign in with your own INBOX account.
5. In the desktop app, run `/inbox-email-team:setup` in Cowork.

Agents and automatic safety checks work only in Cowork and Claude Code.

## Installation in Codex

```bash
codex plugin marketplace add useinboxteam/claude-plugins
```

```bash
codex plugin add inbox-email-team@inbox-claude-plugins
```

Then sign in to USEINBOX with your own INBOX account, and review and trust the plugin's hook when Codex asks. Until the hook is trusted, the HTML check does not run automatically.

See [Claude and Codex](plugins/inbox-email-team/README.md#claude-and-codex) for the differences.

## Releasing a new version (INBOX team)

1. Make your change in `plugins/inbox-email-team`.
2. Set the same new `version` in `plugins/inbox-email-team/.claude-plugin/plugin.json` and `plugins/inbox-email-team/.codex-plugin/plugin.json`.
3. If INBOX has a new read-only tool, add it to `.codex-plugin/mcp.json`. A tool that is not listed there asks for approval in Codex.
4. Run `claude plugin validate .`.
5. Push to the default branch.

Do not put customer data, brand details, tokens or passwords in this repository.
