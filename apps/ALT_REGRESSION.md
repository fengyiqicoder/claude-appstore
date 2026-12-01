# Unified regression for the 23 AI Alt apps (2026-11-28)

Goal: **zero open P0/P1 in every app**, verified by someone who did not build it. Read `apps/TEST_STANDARD.md` (all of it, including 2.6) and `apps/TEST_REPORT_2026-11-27-r3.md` first, then `apps/ALT_GUIDE.md` for what each app is supposed to be.

## Scratch and shared scripts
- Shared scripts (read-only, copy them into your own folder before changing anything): `/private/tmp/claude-501/-Users-fengyq-Desktop/530f795f-6ddd-440f-8936-3e641a0bf47f/scratchpad/qa-std/` — `smoke_all.mjs` (TEST_STANDARD §2.1) and `deadbuttons2.mjs` (every visible button must do something). They write into `scratchpad/t2/` and `scratchpad/qa-std/out/` with per-app file names; that is fine to share. Playwright lives in `scratchpad/pw/node_modules/playwright-core`.
- Earlier malicious-import suites are in `scratchpad/qa3-*` folders (see TEST_REPORT r3 for the method); reuse their approach.
- Your own private folder is given in your task. Never delete directories.

## Where each app's source lives (fix there, then rebuild so the shipped file equals a fresh build)
| App (name) | Shipped file | Build sources in scratchpad | Rebuild |
|---|---|---|---|
| Word AI Alt | apps/document-editor | alt-word2/ | `bash build.sh` |
| Excel AI Alt | apps/spreadsheet | alt-excel2/build/ | `bash mk.sh` |
| PowerPoint AI Alt | apps/slide-maker | alt-ppt2/ | `bash mk.sh` |
| Acrobat AI Alt | apps/pdf-chat | alt-acrobat/ (index.orig.html + patch1-3.py, NOTES.md) | read NOTES.md; if the patches don't reproduce the shipped file, edit index.html directly |
| Canva AI Alt | apps/design-studio | alt-canva/src/ | `python3 build.py` (see README) |
| Miro AI Alt | apps/whiteboard | alt-miro/ | edit index.html directly unless a build script exists there |
| Lucidchart AI Alt | apps/alt-lucidchart | alt-lucidchart/src/ | `python3 src/build.py` |
| Grammarly AI Alt | apps/grammar-checker | alt-grammarly/ | `bash build.sh` |
| DeepL AI Alt | apps/translator | alt-deepl/ | `bash build.sh` |
| QuillBot AI Alt | apps/rewriter | alt-quillbot/ | `python3 src/build.py --install` |
| Speechify AI Alt | apps/read-aloud | alt-speechify/src/ | `rebuild.sh` (README) |
| Anki AI Alt | apps/flashcards | alt-anki/ | `bash build.sh` |
| Photomath AI Alt | apps/homework-helper | alt-photomath/ | `python3 src/mk.py` |
| Xmind AI Alt | apps/mind-map | alt-xmind/ | `python3 src/rebuild.py <app path>` |
| MindNode AI Alt | apps/alt-mindnode | alt-mindnode/ | `bash build.sh` |
| Notion AI Alt | apps/alt-notion | alt-notion/ | `python3 build.py` |
| Evernote AI Alt | apps/alt-evernote | alt-evernote/ | `python3 src/build.py` |
| Bear AI Alt | apps/alt-bear | alt-bear/ | `python3 zh.py && python3 build.py` |
| Day One AI Alt | apps/alt-dayone | alt-dayone/ | `python3 mki18n.py && python3 build.py` |
| Todoist AI Alt | apps/alt-todoist | alt-todoist/ | `python3 build.py` |
| Things AI Alt | apps/alt-things | alt-things/src/ | `python3 build.py` (README) |
| Fantastical AI Alt | apps/alt-fantastical | alt-fantastical/ | `python3 build.py` |
| Sketch AI Alt | apps/alt-sketch | alt-sketch/src/ | `python3 build.py` (README) |
(Paths above are relative to the scratchpad folder.) Before you change anything, rebuild once and `cmp` against the shipped file; if they already differ, report it and treat the shipped file as the truth (port its differences into the sources).
After any change also re-run `python3 data/i18n/apply.py <id>` if the build doesn't, and copy the updated sources over the backup in the repo at `research/alt-src/<name>/` (create the folder if missing). Those two locations, plus the app folder and its `data/i18n/<id>.json`, are the only places you may write besides your scratch folder.

## Checks for every app (independent of what the builder reported)
1. `smoke_all.mjs <id>`: en/zh × browser/installed; then your own run of widths 1280/900/600/400 × light/dark. Zero page errors, zero covered controls, nothing under the drag strip, no horizontal scroll.
2. `deadbuttons2.mjs <id>`: every flagged button investigated; a real dead button is P0/P1.
3. Key user paths with real mouse and keyboard (3–5 per app), both Mac ⌘ and Windows Ctrl keys, including Chinese IME typing in the main editor and Enter during composition in every input.
4. **Formula audit (the owner's explicit requirement):** open FEATURES.md, pick at least 6 rows marked AI, and write your own stubbed-`sample` test that returns the tool calls a real Claude would plausibly make for that request, then verify in the app's data that the change really happened, is one undo step, and that a failing or fake "done" answer is reported honestly. Also check 6 rows marked BUILT are really in the UI where the original puts them. A BUILT row that is missing or broken is P1; an AI row that cannot be achieved with the exposed tools is P1.
5. Migration: import the app's sample (from the builder's scratch `sample/` or `samples/` folder, or build one) and at least one hostile file per import format (script tags, event handlers, javascript: links, absurd numbers, deep nesting, wrong types, huge sizes). Nothing executes, nothing hangs, data counts are right. Round-trip export → import.
6. Two tabs, storage throwing, poisoned localStorage/IndexedDB, reload persistence, undo to the bottom and redo to the top.
7. Claude failure modes: not_granted, rate_limited, offline, truncated, malformed JSON, Stop during a slow answer, double send, `claude.use` null.
8. No leftover English in zh-CN, no Chinese in en-US (user content excepted).

## Quadrant-one coverage (owner, 2026-11-30): mandatory
Every control that FEATURES.md places in the "many users + frequent" quadrant must be tested individually for P0/P1, no sampling. For each such control, with real mouse and keyboard: (1) it does what the original does, from every entry it has (button, menu, context menu, shortcut on Mac ⌘ and Windows Ctrl); (2) on an empty document, a normal one and a large one; (3) with multiple selection where it applies; (4) undo and redo restore exactly; (5) the result survives save/reload and the file round trip; (6) Chinese IME does not break it; (7) en and zh, light and dark. Record the result per control in a table "Quadrant-one test matrix" (control / entries tested / cases / result / bug found) in the QA report and append it to FEATURES.md. A quadrant-one control without a row, or with an open P0/P1, blocks release.

## Networked-feature removal check (owner, 2026-11-30): mandatory
Per the REMOVED rule in ALT_GUIDE.md. Workflow for every app, builder first and QA again independently:
1. While writing FEATURES.md, tag every control of the original that needs the network, a server or other people (collaboration, invite/members, presence, comments and mentions of others, permissions, share links, publish to web / public pages, teamspaces and team libraries, cloud sync, accounts, subscriptions and upsells, usage statistics, integrations with online services).
2. For each: if a real local equivalent exists, build it in the same slot (LOCAL); otherwise do not build the control at all (REMOVED). Never a disabled button, tooltip, placeholder or empty slot.
3. FEATURES.md keeps a row per removed control (REMOVED + reason) so the inventory still covers 100% of the original.
4. QA: an automated test asserts that none of the removed controls' names appear anywhere in the UI in en or zh (menus, context menus, settings, command palette, tooltips), and a manual pass checks there are no orphaned separators, empty sections or dead ends where they used to be.
5. Controls that cannot work for a non-network reason (no microphone, cannot start at login, etc.) are listed separately for the owner to decide; QA does not decide.
A networked control still visible, enabled or disabled, blocks release.

## File exchange with the ORIGINAL product (owner, 2026-11-30): mandatory for every app that opens or saves the original's files
Stubbed round trips inside our own app are not enough. The real original (its website for web-studied apps, its desktop app otherwise) is driven directly and both directions are tested with real files:
1. **Ours -> original.** Save from our app a sample that uses every feature FEATURES.md claims to write (for a document: styles, lists, tables, images, comments if kept, headers/footers...; for a sheet: formulas, formats, charts, several sheets...; for a map: markers, labels, links, notes, shapes, boundaries, summaries, relationships, several sheets, attachments...). Open it in the original. It must open with no repair/compatibility/older-version warning, show every item correctly, and still be editable and savable there. Any warning the original shows is a bug to fix (at least P2; data loss or "file is corrupt" is P0).
2. **Original -> ours.** Create or edit a file in the original using the same feature list plus things only the original writes, save or download it, open it in our app through the real open path (file picker and drag), and check every item. Edit in ours, save, and open the result in the original again (full circle); nothing the original wrote may be lost or corrupted beyond what FEATURES.md openly lists as not kept.
3. Keep the genuine files made by the original as permanent fixtures for the automated suites (scratch and `research/` only; never in public repos, never the owner's own documents).
4. How to drive the original: websites through `browser-use` in the owner's signed-in Chrome (own tabs only; one new test file named `alt-test-<app>`; never open, change or delete the owner's files; never change account settings; stop at any sign-in, payment or CAPTCHA); desktop apps through computer use by the main session (the builder/QA prepares the files and the checklist, the main session does the on-screen part). Uploading our test file to the original's own storage (e.g. OneDrive) is allowed for the test; report the file names left behind.
5. Report a table: feature / ours->original result / original->ours result / full-circle result / warnings shown by the original. Append it to FEATURES.md as "File exchange with the original". A missing table, a warning from the original, or a lost item not listed as a known limit blocks release.
**When it runs (owner, 2026-11-30):** this test is the last gate and may wait. Order: the app's first version finishes QA and is published -> the owner installs it on this computer as an app -> the main session then drives the INSTALLED app and the original side by side and runs the full file storage test: open by picker, by drag and by "Open with", save, save as, save back to the same file, autosave/recents after quitting and reopening the app, large files, non-ASCII file names, read-only and missing files, plus directions 1-2 above with the original. Any permission or save dialog that Claude itself shows is clicked by the owner, never by the agent; the agent stops there and says so.

## Severity and fixing
- P0/P1 per TEST_STANDARD: fix them, in the sources, then re-run the checks that cover them. Do not ship a fix you have not re-tested.
- P2/P3: list them; fix the cheap ones.
- Do not redesign. Keep layouts, names (`<Target> AI Alt`), shortcuts and the BUILT/AI split as the builders made them, except for the specific items listed for your apps in your task.

## Report (short)
Per app: checks run with counts, P0/P1 found and fixed (one line each), P2/P3 left, the formula-audit result (which AI and BUILT rows you checked and the outcome), and anything you could not test. End with a single line: `OPEN P0/P1: <n>` per app.

## P0 gate: side-by-side with the original (owner, 2026-12-01)

Before any publish: screenshots of the app next to the original at the same width / language / theme for the default first screen and every tab's default view, light and dark, and at narrow widths. Any visible difference on the default view is P0. Office apps default to the Classic ribbon. Save the pairs under research/ (never in the public repo). See ALT_GUIDE "What 100% layout means".

### The screenshot comparison is a TEST, not a review step (owner, 2026-12-01)

The comparison with the original's screenshots runs inside the test suite of every build and every QA round, next to the behaviour tests, and a failure fails the build:

- Reference set: the research screenshots of the original (default first screen, each tab's default view, menus, dialogs, panes, context menus), stored in `research/` with width, language, theme and state recorded for each. Research must deliver this set; a view without a reference is listed as "no reference" in the test output, never silently skipped.
- For each reference the test puts the app in the same state at the same width / language / theme, takes the screenshot, and compares: (1) structure: the same controls at the same positions and sizes within a stated tolerance (bounding boxes of groups, buttons, labels measured from the reference); (2) image: a region-by-region difference score of the chrome areas (title bar, tab row, ribbon, panes, status bar); (3) a saved side-by-side pair with differences marked.
- A reference over tolerance on the default view is P0; elsewhere it follows the row's quadrant (quadrant one = P1).
- The test output lists every pair with its score; the main session opens the pairs for the default view before publishing.

## Screenshot comparison is no longer a gate (owner, 2026-12-01, later the same day)

The two sections above ("P0 gate: side-by-side with the original" and "The screenshot comparison is a TEST, not a review step") are WITHDRAWN: the automated per-control comparison cost too much time. The owner accepts the interface by eye. What replaces them:

- Builders still work from the original's reference screenshots, by eye. The default view must look like the original; Office apps default to the Classic ribbon; a toolbar never scrolls and shrinks the way the original does.
- Each build delivers a small set of plain screenshots of the app (default view, each main tab or list, narrow widths, light and dark, en and zh) under research/ for the owner's manual review. No markers, no scores.
- The gates before publishing are the earlier ones: layout audit against the inventory, quadrant-one behaviour tests with real mouse and keyboard, Claude paths, file exchange with the original, regressions.
- Existing comparison scripts stay in research/ as optional tools.
