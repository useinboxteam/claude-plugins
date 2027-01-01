---
name: setup
description: This skill should be used when the INBOX team or a new customer sets up the email team, for example "set up the email team", "create our brand file", "kurulum yapalım", "marka dosyasını oluştur". Connects INBOX, checks the account and writes the brand file.
---

# Setup

If a path below starts with an unfilled variable instead of a real folder, use the plugin folder there: it is two levels above this SKILL.md.

Aim: a filled brand file that every other skill reads. Reply in the user's language.

1. **Connection.** Call `get_account_info`. If the INBOX tools are missing or refuse, ask the user to connect USEINBOX in the app's connector or plugin settings, and stop.
2. **Right account.** Show the plan, credits and sender domains, and ask the user to confirm that this is the customer's account. Never continue in an account the user has not confirmed.
3. **Scope.** Ask which product is used: marketing, cold email or both. Skip the parts that do not apply.
4. **Collect before asking.** Read the website the user gives, sender accounts, lists, segments and two or three past newsletters. Fill `${CLAUDE_PLUGIN_ROOT}/assets/brand-file-template.md` from these. Mark each value that came from a page or an old email as "from site, confirm".
5. **Ask only what is missing**, at most four questions at a time. Always ask about: claims that may not be made, consent basis, test recipients and who approves sends.
6. **Save** as `inbox-brand.md` in the working folder and give it to the user. Tell them to add it to the customer's Project in Claude or ChatGPT, so that every chat has it.
7. **Account check.** Run the `account-check` skill, and list what must be fixed before the first send.

If marketing is in scope and the account has no contact list with contacts, stop there: the customer must first upload the list in INBOX. It cannot be uploaded from here yet.

## Where other skills find the brand file
In this order: `inbox-brand.md` in the working folder, the Project's files, then ask to run setup. Never fall back to another customer's file.
