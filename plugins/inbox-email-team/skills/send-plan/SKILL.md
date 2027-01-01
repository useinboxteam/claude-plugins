---
name: send-plan
description: This skill should be used when the user asks when to send or for a mailing calendar, for example "best day to send", "which day gets the most opens", "hangi gün gönderelim", "gönderim takvimi çıkar", "okuma oranlarına göre gün belirle". Uses the account's own send history.
---

# Send plan

If a path below starts with an unfilled variable instead of a real folder, use the plugin folder there: it is two levels above this SKILL.md.

1. Choose the brand as described under "Choosing the brand" in `${CLAUDE_PLUGIN_ROOT}/skills/setup/SKILL.md`, and take its time zone, or ask. Without a profile, ask for the sending domain and time zone.
2. Call `get_campaigns` with status `Done`, the brand's `domain` (one call per domain) and a date range of the last 18 months, saving the result to a file. Raise `limit` until all are in. INBOX times are UTC, and the script converts them.
3. Run:
```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/send_time.py" campaigns.json --tz Europe/Istanbul
```
4. Read `confidence` and follow it:
   - **none / low:** do not name a "best day". Suggest a sensible first slot, call it an assumption, and give a test plan: same list type, same kind of content, two days, at least four sends each.
   - **medium / high:** recommend a day and time window, with the number of campaigns and the click and open rates behind it.
5. Put clicks before opens. Apple Mail opens mail by itself, so open rates run high.
6. Name what may explain a difference besides the day: another list, subject or offer. Do not compare Turkish and English sends as if they were the same list.
7. If the average bounce rate is above 2%, say so first. List cleaning then matters more than the send day.

For a calendar, give date, day, time with zone, audience, theme and goal per send. Respect the maximum per week and quiet days in the brand profile. Check public holidays of the target country on the web; do not list them from memory.
