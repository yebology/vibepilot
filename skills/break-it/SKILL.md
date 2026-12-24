---
name: break-it
description: Try to break the user's own local app like a stranger would: second account, odd input, exposed API keys. Use after a feature with login or data is done.
---

# Try to break your app

Only the user's own app, on localhost, with test data. Never test someone else's app.

Add test cases (module "Security") from the requirements, then run them with skill vibepilot:test:

- **Second account**: create data as user a, `switch_user` to b, open a's data address, `expect_no_text` of a's data.
- **Signed out**: `switch_user` to a fresh visitor, open a page that needs login.
- **Odd input**: empty, very long, `<script>`, quotes, negative numbers. Check what the requirements say.
- **Visible keys**: `expect_no_secret` on the main pages.

Report in plain sentences ("Someone else can open your orders. Fix it now?"). Passing means that check passed, not that the app is secure.
