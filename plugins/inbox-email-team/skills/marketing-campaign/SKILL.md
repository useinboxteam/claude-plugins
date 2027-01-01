---
name: marketing-campaign
description: This skill should be used when the user wants a marketing email or newsletter to their contact list in INBOX, from idea to test email, for example "prepare a campaign", "write this week's newsletter", "kampanya hazırla", "bülten hazırla", "yılbaşı maili yapalım". Not for cold email to people who did not sign up.
---

# Marketing campaign

You lead the team. Agents do the parts; you talk to the user, get approvals and make every change in INBOX yourself. Reply in the user's language.

If this app has no agents with these names, start a subagent with the text of the agent's file in `${CLAUDE_PLUGIN_ROOT}/agents/` as its task. If it has no subagents either, read the file and do that role yourself, one role at a time. Tool names in those files may differ here; use the matching tool. For the independent check, work only from the finished file, the brief and the brand profile, as if someone else had made them.

If a path below starts with an unfilled variable instead of a real folder, use the plugin folder there: it is two levels above this SKILL.md.

**Approval.** Some apps show an approval window before a tool that writes or sends, others do not. Never count on it. Before each such call, show what it will do, ask, and end your turn. Go on only after the user's own new message says yes to exactly that. One yes covers one action.

**Marketing means people on a contact list who agreed to get mail.** If the user wants to reach people who never signed up, move to `cold-campaign`. Never send a marketing newsletter to cold prospects, or the reverse.

## 1. Brief
Choose the brand and read its profile, as described under "Choosing the brand" in `${CLAUDE_PLUGIN_ROOT}/skills/setup/SKILL.md`. If its status is not `Ready`, follow the status table there: drafts only, nothing is loaded or sent.

From the user's message take goal, audience, offer, action and date. Ask only what blocks the work, in one go. Personal fields, the first name included, come from `get_custom_fields` (see "Finding merge tags" in the `email-html` rules).

## 2. Check and plan: `inbox-analyst`
Give it the brand, its domains, sender and lists. Task: account check for marketing, the right list or segment of this brand, send time, and what worked before.
- **No contact list, or an empty one:** stop. Tell the user to upload contacts in INBOX, and what the file needs: email address, first name, language, consent source. Copy work may go on if they want.
- **Not ready:** show what must be fixed before a send. The draft can continue.

Show the user a short plan: audience and size, angle, send time with its confidence, and risks. Wait for a yes if you chose the audience or offer yourself.

## 3. Copy: `email-copywriter`
Give it the brief, brand profile and what worked before. Show the user three subject lines and the body text. Take changes here, before design.

## 4. Design: `email-designer`
If a template in the brand profile suits this mail, read it with `get_newsletter_by_id`, save its HTML to a file unchanged, and name that file to the designer as the starting point. Give it the approved copy, brand profile and image URLs. It returns an HTML file that passed the checker.

## 5. Independent check: `email-reviewer`
Give it only the HTML file, subject, preheader, brief and brand profile, not the team's reasoning.
On FAIL, send the findings to the designer or copywriter and check again. After three rounds, stop and show the user what is still open.

## 6. Load and test
Show the preview, subject, preheader and open warnings. Then, each after a yes:
1. `create_newsletter` with the exact approved HTML and the brand's `domainId`, the one its marketing sender is on. Keep the returned ID.
2. `send_test_email` to the test recipients in the brand profile. Never use a contact list here.

Ask the user to look at the test on a phone and a computer, click every link, and check that the name tag filled in, and that the unsubscribe and web version links INBOX adds are there and work. If a test email does not carry them, say that this is still open, and never add them by hand.
If something changes, there is no update tool: load a new version and say which ID is the right one.

## 7. Check the campaign: `check_campaign`
Only after the test email was approved. It creates nothing.
1. Call `get_iys_brands`. With an integration, ask the user for `iysConsentRequired`, brand and recipient type. Never choose these yourself. Without one, if the list holds people in Türkiye (`policy: Turkey`, or the brand profile says so), tell the user that INBOX cannot check İYS consent for this send, and ask who confirms the consent.
2. Always give `plannedTime` with a UTC offset (`2027-01-31T10:00+03:00`). Without one INBOX takes the time zone of the **account**, which may not be the user's. Use `sendNow` only when the user says in clear words to send now.
3. `canCreate: false`: explain each issue and who fixes it. Do not work around an issue with another sender or list unless the user picks it.
4. `warnings` do not block the send, so you must not pass over them. Show each one in plain words:
   - `PlaceholderContent`, `EmptyLinks`: stop. Fix the HTML, load it again and start over. Never ask the user to accept these.
   - `UnverifiedContacts`: advise to verify the list or take another. Go on only if the user decides so after seeing the numbers.
   - `IysIntegrationMissing`: ask the user to confirm that these recipients gave consent, and repeat the answer in the approval block.
   - Any other code: explain it and ask.
5. `totalRecipients` already leaves out people who are on two lists. Compare it with the plan. A large difference needs a reason before you go on.

`check_campaign` does not report unknown merge tags, broken images or wrong link targets. Steps 5 and 6 stay necessary.

## 8. Approve and schedule: `create_campaign`
Show in one block, from the answer and not from memory: **brand, subject, sender name and address, lists, recipient count, date and time in the user's time zone and in the account's, İYS choice, every open warning.** Say that a yes schedules a real send. Ask for a yes to exactly that. If the sender's domain is not one of the brand's `domains`, stop.

- The code is valid for 10 minutes and for one use. If it ran out, or anything changed (subject, HTML, list, time), check again and ask again.
- An earlier "go ahead" or a yes to the test email is not a yes to this block.
- If the call times out, repeat it with the **same** code. Never run a new check for that, or a second campaign may come out.
- Afterwards read it back with `get_campaigns`, and report status, time and ID. With `requiresManualApproval: true`, say that INBOX reviews it first and the time may move.

## 9. Change or stop
A planned campaign cannot be edited. To change it: show what changes, `cancel_campaign` after a yes, confirm the status is Canceled, then start again at step 7. Cancelling works only while the status is Waiting and cannot be undone. Once sending has begun, tell the user to go to the INBOX panel at once.

Offer a results report about 48 hours after the send.
