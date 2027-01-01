---
name: account-check
description: This skill should be used when the user asks whether the INBOX account is ready to send, for example "check my account", "can we send", "hesabı kontrol et", "gönderime hazır mıyız", "SPF DKIM kontrolü". Reads only, and covers credits, senders, domain records, lists and past bounce rates.
---

# Account check

Read only. Launch the `inbox-analyst` agent with the task "account check", or read `agents/inbox-analyst.md` in the plugin folder (two levels above this SKILL.md) and do its steps directly if agents are not available. Say which product is meant: marketing, cold or both, and which brand: give the agent its domains, sender and lists (see "Choosing the brand" in the `setup` skill). If the user means the whole account, check every brand, and report account-wide items once and the rest per brand.

Report in the user's language:
- **Brand** and its sending domains.
- **Verdict:** Ready / Ready with risks / Not ready.
- **Must fix:** each item with what was found, why it matters and who fixes it.
- **Should fix.**
- **Could not check:** every tool that failed or returned `resultStatus: false`. Never count these as passed.
