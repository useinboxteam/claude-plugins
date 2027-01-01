# HTML rules

Limits live in `config/rules.json`.

## INBOX rules (official, always apply, marketing and cold)
1. Content is always full HTML: `<html><body>CONTENT</body></html>`. Nothing stands outside it, and there is only one `<html>` and one `<body>`. A `<head>` before `<body>` is fine.
2. Unsubscribe and web version links never stand in the HTML. Remove them from templates that come from another tool.
   - **Marketing:** INBOX adds both links when it sends.
   - **Cold:** there is no unsubscribe link and no unsubscribe page, by design. Nothing is added. The reader says no by replying, so every step has a plain line for that.
3. Merge tags come only from the account's own fields: custom fields for marketing, system fields for cold.

The rest of this file is general good practice for email.

## Structure
- Marketing: `<!DOCTYPE html>`, `<html lang>`, `<head>` with UTF-8 charset, viewport and title, `<body>`.
- Nested tables with `role="presentation"`, 600 px wide. No flex, grid or CSS position.
- Inline styles on every element. The `<style>` block is only for phone rules (`@media`).
- Total HTML under 100 KB, so Gmail does not clip it.

## Not allowed
`<script>`, `<form>`, `<input>`, `<button>`, `<iframe>`, `<video>`, `<object>`, external stylesheets, `on...` handlers, `javascript:` links, base64 images.

## Text and fonts
- Main message as live text, never only inside an image.
- Body 15-16 px, line height about 1.5. Email-safe fallback font on every text cell.
- Text contrast at least 4.5:1, also on buttons.

## Images
- Full `https` address, `width` attribute, `alt` on every image (empty `alt=""` only for decoration), `display:block`.
- Under 1 MB in total. JPG or PNG, not SVG.
- The mail must make sense with images off.

## Buttons and links
- Button is a table cell with `bgcolor` and an `<a>` with padding. At least 44 px high.
- One main action. The same action may repeat once in a long mail.
- Full `https` links. No shorteners. Visible web address and real target must match.

## INBOX tags
- Marketing: `%%FieldName%%`, with the name exactly as `get_custom_fields` gives it, capitals and spaces included. First name is a custom field too: one account has `firstName`, another `Ad`, another none.
- Cold: `{{Firstname}}`, `{{Lastname}}`, `{{Company}}`, `{{Job Title}}`, `{{Phone Number}}`, `{{Website}}`, `{{Industry}}`, `{{Country}}`, `{{City}}`, `{{District}}`, and `{{Field 1}}` to `{{Field 5}}` for values set per prospect in one campaign. Spelling and capitals count. `{{first_name}}` is not an INBOX tag and would go out as plain text.
- A `{{...}}` tag in marketing mail is wrong, also when it came with a template from another tool.
- Write sentences so that they still read well when the name is empty.

### Finding merge tags
- **Marketing:** call `get_custom_fields`. The tag is the field's `name` between `%%`. If there is no name field, write a greeting without a name. Check `defaultValue`: when it is empty, the sentence must work with nothing in that place.
- Use a field only when the mail needs it. Never put fields with card, identity, salary or health data into a mail, and never show their values. If such fields exist (card number, CVV), tell the user that they do not belong in a contact list.
- **Cold:** call `get_prospect_system_fields`. It gives the field IDs for adding prospects. Its titles (`TextFirstName`) are not tags: take the tag from the list above. INBOX rewrites a tag to the account's language when it saves, so a Turkish account can show `{{Şirket}}` for `{{Company}}` afterwards. That is right. For a field that is not on the list, such as LinkedIn, there is no confirmed tag; do not use it.
- Pass confirmed tags to the checker: `--tags "%%City%%,%%Plan%%"`.

## Preheader
35-110 characters, hidden at the top of the body, adds to the subject instead of repeating it.

## Footer
Legal company name, postal address, and why the person gets the mail. No unsubscribe or web version link, INBOX adds them. Cold mail has no designed footer, only a signature.
