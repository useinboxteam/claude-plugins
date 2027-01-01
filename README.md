# INBOX Claude Plugins

Claude plugins for INBOX (useinbox.com).

| Plugin | What it does |
|---|---|
| [inbox-email-team](plugins/inbox-email-team) | An email marketing team that works on top of INBOX |

## Installation

1. In Claude, open **Customize > Plugins**.
2. Select **Add > Add marketplace** and enter the address of this repository.
3. Add the **inbox-email-team** plugin.
4. In the plugin's **Connectors** tab, add USEINBOX and sign in with your own INBOX account.
5. In the desktop app, run `/inbox-email-team:setup` in Cowork.

Agents and automatic safety checks work only in Cowork and Claude Code.

## Releasing a new version (INBOX team)

1. Make your change in `plugins/inbox-email-team`.
2. Increase the `version` value in `plugins/inbox-email-team/.claude-plugin/plugin.json`.
3. Run `claude plugin validate .`.
4. Push to the default branch.

Do not put customer data, brand files, tokens or passwords in this repository.
