# INBOX Email Team (v0.7.0)

An email marketing team that works on top of an INBOX account. Marketing and Cold ship in the same package but are separate workflows.

## Team
| Agent | Role | Product |
|---|---|---|
| inbox-analyst | Account, lists, past results, send time. Read-only | Both |
| email-copywriter | Subject line and copy | Marketing |
| email-designer | HTML | Marketing |
| cold-writer | Cold email sequence | Cold |
| email-reviewer | Independent final check. Does not edit | Both |

## Commands
| Command | Purpose |
|---|---|
| `/inbox-email-team:setup` | Setup and brand file |
| `/inbox-email-team:account-check` | Are we ready to send? |
| `/inbox-email-team:marketing-campaign` | Campaign from idea to scheduled send |
| `/inbox-email-team:send-plan` | Day and time based on past results, calendar |
| `/inbox-email-team:email-html` | Create and check HTML |
| `/inbox-email-team:marketing-report` | Campaign report |
| `/inbox-email-team:cold-campaign` | Cold sequence setup |
| `/inbox-email-team:cold-report` | Cold results |

You don't have to type a command: "Prepare a discount email for Friday" is enough.

## Customer setup
1. The customer's INBOX account must have a sender, domain records (SPF, DKIM, DMARC) and, for marketing, a contact list ready.
2. The plugin is added to the customer's Claude, and the USEINBOX connection is signed in with the customer's INBOX account.
3. A Claude Project is created for the customer.
4. `setup` is run; the resulting `inbox-brand.md` is added to the Project.
5. The first email is sent to test recipients; the name tag and the unsubscribe and web version links added by INBOX are checked.

## Safety
- Approval is requested before every tool that writes to INBOX or sends email.
- Invalid HTML is automatically stopped before it is uploaded. This requires `python3`.
- Agents do not make changes in INBOX; the main conversation makes them, after approval.
- A cold campaign that is not set to start paused is stopped before it is created.
- These automatic checks do not work in environments without hook support. There, the same rules apply as instructions.

## Claude and Codex
Skills, role files, scripts and templates are shared. Only the wiring differs.

| | Claude (Cowork, Claude Code) | OpenAI Codex |
|---|---|---|
| Approval before writing or sending | `hooks/hooks.json` | `.codex-plugin/mcp.json`: every tool asks, except the listed read-only tools and pausing a cold campaign |
| HTML check before upload | `hooks/hooks.json` | `.codex-plugin/hooks.json`, after the user trusts the hook |
| Specialists | Five agents | Subagents that get the role file, or the main conversation takes each role in turn |

In Codex, approval windows do not appear when the user has turned approvals off (full access mode). ChatGPT on the web has not been tested. There, count only on the written approval rules and ChatGPT's own confirmations.

## About Cold
- A campaign is created paused and sends nothing. Contacts are added while it is paused, and sending is started with a separate approval.
- Cold emails have no unsubscribe link. Every step includes a sentence meaning "reply if you'd rather not hear from me".
- Anyone who says no is blocked account-wide, after approval. Blocking does not stop running sequences; if the person is in another active sequence, they are removed from it in the INBOX panel.

## Marketing sends
1. `check_campaign` counts the recipients and checks the sender and account; it creates nothing.
2. The user sees the subject, sender, list, recipient count and time on one screen and approves.
3. `create_campaign` schedules the campaign with a single-use code valid for 10 minutes.

## Known limitations
- All personalization fields, including the name, are account-specific and are read with `get_custom_fields`.
- An uploaded newsletter cannot be updated; changes are uploaded as a new version.
- Contact lists are uploaded from the INBOX panel.
