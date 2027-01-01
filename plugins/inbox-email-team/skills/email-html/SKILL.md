---
name: email-html
description: This skill should be used when the user asks to create, fix, convert or check email HTML for INBOX, for example "make the HTML", "check this HTML", "is this template valid", "HTML oluştur", "HTML'i kontrol et", "şablon hazırla". Holds the HTML rules, the base template and the checker.
---

# Email HTML

If a path below starts with an unfilled variable instead of a real folder, use the plugin folder there: it is two levels above this SKILL.md.

Read `${CLAUDE_PLUGIN_ROOT}/skills/email-html/references/html-rules.md` before writing or judging HTML. The customer's request decides content and look. The rules decide how it is built. When they conflict, follow the rule and tell the user in one line what changed.

## Create
1. Get the approved copy, the brand profile and the image URLs. Never invent an image URL, price, code or claim. If something essential is missing, ask.
2. Start from `${CLAUDE_PLUGIN_ROOT}/assets/base-template.html`, or from the customer's own template when you were given one; its HTML is a newsletter in INBOX, listed under `templates` in the brand profile. Replace every `__FIELD__`, and remove rows that are not used. Set `lang` to the mail's language.
3. Save to `email-<short-name>.html` in the working folder.
4. Run the check below.

## Check
```
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/check_html.py" FILE --mode marketing --subject "SUBJECT" --preheader "PREHEADER"
```
Use `--mode cold` for a cold email step. Add confirmed merge tags with `--tags`.

- Fix every error and run it again. Never call HTML valid while the checker returns errors, or if it could not run.
- Fix each warning, or tell the user why it stays.
- If a browser or image renderer is available, look at the page at 600 px and 375 px wide. If not, say that it was not checked by eye.
- If the connector has a `validate_html` tool, run it as well. Its result comes first when the two disagree.

The checker cannot see how real mail apps display the message. A test email is the final check.
