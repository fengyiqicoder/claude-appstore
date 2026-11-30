# Local tests

Headless Chromium runs each app the way the store serves it: the app's `index.html` inside a page at
`https://app.test/`, with the `window.claude` runtime stubbed (Claude replies, downloads, the installed-window
`desktop` API) and every request outside the CDN hosts the artifact CSP allows blocked and recorded.
CDN files are taken from the npm registry tarballs of the same package and version, cached in `tests/.cache/`.

## Run

```
npm i playwright-core          # or have playwright on the path
export CHROME_PATH=/path/to/chromium
node tests/smoke.mjs all --jobs=4       # every app, 16 combinations each
node tests/smoke.mjs slide-maker        # one app
node tests/ppt-parity.mjs --shots       # PowerPoint AI Alt key paths, screenshots in tests/out/
```

In the cloud sandbox Chromium comes from `@sparticuz/chromium` and Node needs
`NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=<proxy CA bundle>` to reach the registry.

## smoke.mjs (TEST_STANDARD §2.1 and the §2.3 matrix)

Per app: en-US and zh-CN, in the browser and as an installed window at 1280, then 900 and 600 (installed) and
400 (browser), each in light and dark. Fails on:

- a page error (uncaught exception or rejection)
- a request to a host the CSP would block
- horizontal page scroll
- a visible control whose centre is covered by another element, unless that element is a dialog or a painted
  full-window layer that does not itself hold the control
- in the installed window: a control under the drag strip or in an `app-region: drag` area, window options
  that change after start-up, or no Dock icon

A control whose top few pixels sit under the drag strip but whose centre is clickable is a warning.
The report goes to `tests/out/smoke-<id|all>.json`; the exit code is 1 if any app fails.

## ppt-parity.mjs

Real mouse and keyboard in the installed window at 1440x900, en-US and zh-CN: first launch opens the editor with
the bring-your-files card, Skip persists, a reload reopens the last deck, the Design tab theme and variant
galleries apply and undo, More Themes opens the picker, the account menu sets the comment author, All
presentations and Create with Claude reach the start page.
