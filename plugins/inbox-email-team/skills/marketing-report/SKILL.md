---
name: marketing-report
description: This skill should be used when the user asks how marketing campaigns or newsletters performed, for example "how did the last campaign do", "monthly email report", "son kampanya nasıl geçti", "aylık rapor", "okuma oranları".
---

# Marketing report

Read only. Use `get_campaigns`, `get_campaign_by_id` for each campaign that matters, `get_summary` for the period and `get_contact_summary` for list health.

- **Brand.** Choose it as described under "Choosing the brand" in the `setup` skill; a profile that is not `Ready`, or none, does not stop a report. Give its `domain` to `get_campaigns`, one call per domain. `get_summary` and `get_contact_summary` cover the whole account: say so when you use them. If the user asks for the whole account, show each brand apart and never mix their averages.
- Count only `campaignType: Newsletter` with status `Done`. Leave out test sends with few recipients, and keep automations apart.
- Compare with the brand's own average for the last 12 months, not with industry numbers.
- Watch limits: bounce above 2%, unsubscribe above 0.5%, spam reports above 0.1%. Say hard and soft bounce separately.
- INBOX's open rate is opens divided by sent minus bounced. Opens include automatic ones from Apple Mail, so judge by clicks.
- A campaign younger than 48 hours is not final. Say so.

Give: one sentence with the verdict, a small table, two or three findings with their numbers, and one thing to test next. Do not claim a cause that the data does not show.
