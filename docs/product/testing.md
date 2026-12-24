# Testing and proof

## Test cases with screenshot proof

The agent writes test cases from the requirements in plain language, then runs them in a browser.

Each test case contains:

- steps taken
- expected result (from the requirements, not from the app's behavior)
- actual result
- Pass or Fail
- screenshot as proof

All are collected into one report the user can open. Parts without a UI use command output as proof instead of a screenshot.

Report format: one local HTML file, no setup.

- Top: fail and pass counts.
- Test cases grouped by module (from the feature list in the requirements), each module with its own summary.
- Modules with failures open automatically and come first; fully passing modules are closed.
- Each test case can be opened and closed. Both passing and failing ones have screenshots.
- Failed test cases have a button that copies a fix prompt to paste to the agent.

Google Sheets is only an optional extra for sharing with others who need to fill in or comment.

Also used by the loop breaker (before and after proof) and the break-in check. Screenshots use test data only.

## Point at what's wrong

Vibecoders struggle to describe bugs in words, so they just point.

1. In the report, click the wrong part of a screenshot.
2. Type a note, for example "should be 150,000", then press Save.
3. Type in chat: "check my notes".
4. The agent reads the notes, fixes, retests, and updates the report.

A note stores the page and clicked spot, is passed to the loop breaker, and becomes a new test case. A screenshot does not know which element is at a spot, so the position and selector of each element must be recorded when the screenshot is taken.

Click-and-annotate already exists in Agentation (React only, on the running app). The difference here: from the test report, and notes become test cases.

Saving notes directly from HTML is supported only by some browsers (Chrome and Edge, not Firefox or Safari) and has not been tried for local files, so the tool runs a small server on the user's computer. The server accepts connections only from that computer (`127.0.0.1`) and writes only the notes file.

Later: pointing directly on the running app.

## Second feature: try to break your app

After a feature is finished, the agent opens the app in a browser and acts as someone else:

- creates a second account and tries to see the first account's data
- fills forms with odd input
- looks for API keys visible on the page

The result is a plain-language report with screenshots, for example:

- Pass: "Only you can see your orders."
- Fail: "Someone else can open your orders by changing the number in the address. Fix it now?"

The list tested comes from the requirements at the entry point. After a fix, failed checks are run again.

Limit: only the user's own app running locally, with test data. Passing means that check passed, not a guarantee the app is secure.
