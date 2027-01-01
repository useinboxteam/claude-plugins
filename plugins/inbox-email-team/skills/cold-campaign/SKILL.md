---
name: cold-campaign
description: This skill should be used when the user wants a cold email or prospecting sequence in INBOX Cold, for example "write a cold sequence", "reach out to these companies", "cold kampanya kur", "soğuk e-posta dizisi yaz", "bu firmalara ulaşalım". Not for newsletters to a contact list.
---

# Cold campaign

A separate product with its own credits, senders, prospects and rules. Do not use marketing lists as prospects. Reply in the user's language. Agents do the parts; you talk to the user and make every change in INBOX yourself.

If this app has no agents with these names, start a subagent with the text of the agent's file in `${CLAUDE_PLUGIN_ROOT}/agents/` as its task. If it has no subagents either, read the file and do that role yourself, one role at a time. Tool names in those files may differ here; use the matching tool. For the independent check, work only from the finished file, the brief and the brand profile, as if someone else had made them.

If a path below starts with an unfilled variable instead of a real folder, use the plugin folder there: it is two levels above this SKILL.md.

**Approval.** Some apps show an approval window before a tool that writes or sends, others do not. Never count on it. Before each such call, show what it will do, ask, and end your turn. Go on only after the user's own new message says yes to exactly that. One yes covers one action.

## 1. Brief
Choose the brand and read its profile, as described under "Choosing the brand" in `${CLAUDE_PLUGIN_ROOT}/skills/setup/SKILL.md`. If its status is not `Ready`, follow the status table there: drafts only, nothing is loaded or sent.

Use its `cold` part. Needed: who (industry, size, title, country), the problem, the proof, one ask, and the sender account. Ask what is missing in one go.

Ask how the prospects were collected and in which countries they are. Rules for unasked business mail differ by country (in Türkiye also IYS and KVKK, in the EU GDPR and local law). State the open point and let the customer confirm it with their adviser. Do not declare a list legal. Do not help with scraped private addresses or bought consumer lists.

## 2. Check: `inbox-analyst`
Give it the brand, its domains and sender. Task: account check for cold. It covers credits, daily limit, sender, past results and prospects already in other sequences.

Recommend a separate domain or subdomain for cold mail, so that complaints do not hurt the marketing domain.

## 3. Write: `cold-writer`
First call `get_prospect_system_fields`, and give the writer the fields that the prospect data really fills, with the tags from the cold list in `${CLAUDE_PLUGIN_ROOT}/skills/email-html/references/html-rules.md`. Three to five steps, each as full HTML. Show the whole sequence, with the wait days.

## 4. Independent check: `email-reviewer`
Mode cold, one file per step. Same loop as in marketing, three rounds at most.

## 5. Create it paused
Always call `create_cold_campaign` with `startPaused: true` and without prospects. Left out, INBOX creates an **active** campaign. Then read it back with `get_cold_campaign_by_id` and confirm that the status is Paused. If it is not, call `pause_cold_campaign` at once; if that fails, add no prospects and tell the user.

Show the user, in one block: brand, name (start it with the brand's name when the account has several), sender, all steps, wait days, sending days and hours, start date. Say that it is created paused and sends nothing until they start it. After a yes, call it once, with:
- `startPaused: true`.
- `startDate` and `timeZone` agreed with the user, and `sendingDays` on working days within office hours. The default runs until 23:00 and on Saturday, so always set it.
- `stopIfReplied: true` and `unsubscribeIfNegativeReplied: true`. Never turn these off: replying is the reader's only way to say no.
- `addToContactList: false`. A reply is not consent to marketing mail.
- `trackOpens: false` unless the user wants it, since the tracking image can hurt delivery.
- `useCustomSubject: false` for follow-ups, so that they stay in the same thread.

If the call fails or times out, look with `get_cold_campaigns` before trying again, or two campaigns may exist.
Read the warnings in the answer. A merge tag that INBOX does not know goes out as plain text: fix it with `update_cold_campaign` before anyone is added.
Show the SMTP and IMAP status from the answer. If something is missing, the user sets it in INBOX. Never ask for a mail password.

## 6. Test on the user first
There is no test tool for cold. With a yes, add only the user's own address, then `activate_cold_campaign`. It gets the real step 1 in the next sending window and uses a credit. Wait until the user has seen it: name filled in, sender right, reply arrives. Then pause again. Fix with `update_cold_campaign`, which replaces all steps.

## 7. Add prospects while paused
Check that the status is Paused before adding. In an active campaign, adding a prospect starts sending.
1. Map columns with `get_prospect_system_fields`. Remove duplicates, broken addresses, role addresses (info@, support@), the customer's own domain and everyone on the `neverContact` list in the brand profile. Drop rows whose merge fields are empty.
2. After a yes, add the first group, at most 20 people, with `add_prospects_to_cold_campaign`. Report every address that was refused, with the reason.

## 8. Activate = start sending
Show in one block: brand, campaign, sender, number of people, daily volume, first send time, credits left, and two finished sample emails with real rows filled in. Ask for a yes to exactly that, then call `activate_cold_campaign` and read the status back.
Add later groups of up to 100 the same way, after the user has seen the first results: pause, add, show, activate.
Activating again also sends steps that came due during a pause. After a long pause, say how many people that may reach.

## 9. If something goes wrong
Wrong text, wrong list, bounce above 3%, or complaints: advise `pause_cold_campaign` at once and call it after a yes. If the user asks you to stop a campaign, pause it without a second question. Mail already handed over may still go out for a few minutes.

## 10. When someone says no
Without an unsubscribe page, this is the customer's duty. Law in many countries still requires a working way to refuse, also for business mail. Tell the customer to read replies every working day. For each person who says no:
1. `block_prospect` with that one email address, after a yes. The block holds for the whole account, so for every brand in it: say so. Block a whole domain only when the user asks for it in clear words.
2. A block does **not** stop sequences that already run. Look for the address in the other active campaigns with `get_cold_campaign_prospects`. If it is there, tell the user, and have it removed in the INBOX panel before the next step goes out.
3. If the person speaks for a whole company that should never be contacted, tell the user to ask the INBOX team to add it to `neverContact` in the brand profile.

For a new sender account, suggest 20-30 emails a day and a slow increase, whatever the credit limit allows.
