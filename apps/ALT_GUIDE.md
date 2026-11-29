# AI Alt lineup: what every one of the 23 apps must be (2026-11-28)

Read `apps/BUILD_GUIDE.md` first (technical contract, Mobbin paths, testing, rules). This file adds the product rules for the "AI Alt" lineup and wins where the two disagree.

## 0. The formula

User value = (new experience − old experience) − switching cost.

- **New experience** = the original product's layout and everyday features, plus Claude built in, for free.
- **Switching cost** must be as close to zero as we can get: same places, same words, same shortcuts, and the person's old data comes in on day one.

A person who has used the original for years should sit down and work without reading anything.

## 1. Name and identity

- `<title>` is exactly `<Target> AI Alt` (for example `Word AI Alt`). Chinese name in `data/i18n/<id>.json`: `<Target> AI 替代`.
- Never call the app by the bare product name, and never "version / edition / pro / plus".
- Do not copy the original's logo, icon artwork, illustrations, brand fonts or marketing copy. Layout conventions, command names, menu structure and keyboard shortcuts are fine and wanted.
- Keep `function dockIcon()`; the maintainer swaps in the real icon from `data/icons/<id>.svg`.

## 2. Research the original before touching code

1. Mobbin local database first (paths in BUILD_GUIDE §2). If the product is there, read its `flows[]` names: that list is close to "what people do in this product". Look at 10-20 screens of the main working screen, creation flow, settings and empty states.
2. If it is not in Mobbin, use the official help center / keyboard shortcut pages / feature pages (WebSearch standard mode, WebFetch). Do not download or install the original app. Do not log in anywhere.
3. Write `apps/<id>/FEATURES.md`:
   - every feature of the original you could find, one line each, grouped by area;
   - a usage rank (your best estimate of how often a normal user touches it: daily / weekly / rarely);
   - a decision per feature: **BUILT** (hand-built UI), **AI** (reachable by asking Claude, see §4), **NO** (impossible in an artifact, with the reason).
   - the layout map of the original's main window: what is in the top bar, left, center, right, bottom; names of menus and tabs.

## 3. The 20%: hand-built, and built like the original

- Take the features ranked "daily" plus the most common "weekly" ones: about the top 20% by usage. These get real UI, in the same place and with the same name and shortcut as the original.
- The main window's layout follows the original's layout map: same regions, same order of tabs/menus, same default view on launch, same primary shortcuts (new, save, find, undo, the product's own signature shortcuts).
- Quality bar for these: a long-time user cannot tell a behavioural difference in the first ten minutes. Selection, keyboard navigation, drag, context menus, undo/redo granularity all match.
- Existing apps: keep everything that already works. Re-arrange and rename to match the original where they differ. Do not remove working features unless they belong to a different product (for example MindNode-style behaviour inside the Xmind app).

## 4. The other 80%: "Ask Claude" does it

Every app has one prominent, always-available assistant, opened with Cmd/Ctrl+K and from a visible button, docked where the original puts its own AI or help (usually a right-hand panel).

- The person types what they want in plain words ("make every heading blue and add page numbers", "split this column by comma", "turn this list into a kanban by status"). Claude does it **to the document**, not just in chat.
- Implement it with `sample` and `tools`: expose page functions that read the current selection/document model and apply changes. Keep the tool set small and general (read, query, apply a batch of typed operations), and describe the document model in the prompt.
- Every action is one undo step, shows a short summary of what changed, and can be reverted from the chat.
- When Claude cannot do something, it says so and says the closest thing it can do. It never claims a change it did not make: verify the change in code before reporting success.
- Discoverability: the command palette / menu search lists the BUILT commands; anything not found falls through to "Ask Claude to: <what they typed>".
- In FEATURES.md, each feature marked **AI** must name the tool operations that make it possible. Test at least 10 of them with a stubbed `sample` that returns tool calls, and check the document really changed.
- Handle failure the way TEST_STANDARD requires: not granted, rate limited, offline, truncated, wrong JSON, cancel, double-click, null.

## 5. Common AI generation

Add the generation features people now expect in this category, placed where the original puts its own AI (or in the assistant if it has none). Typical: create from a prompt, rewrite / shorten / expand / change tone, summarize, translate, explain, turn one kind of content into another. Every AI edit to the person's content is reviewable or undoable.

## 6. Old data comes in on day one

Each app has a migration tier (given in your task). First launch shows a "Bring your <Target> data" step that can be skipped and found again later in the File menu.

- **A (no data):** nothing to import. Match layout and shortcuts.
- **B (files):** open the original's file by drag, file picker and "Open with". Save back to the same format. Round-trip test with real files: open → edit → save → reopen, compare.
- **C (export package):** import the original's export in one step (drop the zip/file). Keep notebooks/projects, tags, dates, attachments, completion state. Show a summary with counts when done. Test with a realistic sample you build to the documented format, at least a few hundred items.
- **New data only (Canva, Miro):** no import of old designs/boards. Make starting fresh fast: templates and "describe it and Claude drafts it".
- Sanitize everything imported (see TEST_REPORT_2026-11-27-r3.md: ids, colors, numbers, dates, links and HTML from files must never reach the page as markup).

## 7. Lessons already paid for (do not repeat)

Read `apps/TEST_STANDARD.md` (all of it, including 2.6 deep test) and `apps/TEST_REPORT_2026-11-27-r3.md`. The recurring bug classes:
- Enter during Chinese IME composition must not submit, move cells or fire shortcuts.
- Two tabs open: merge by id and updated time; never let one tab overwrite the other.
- Malicious files/backups/localStorage: sanitize by field type at every entry point.
- Claude output truncated or malformed must not wipe content; there is always a Stop; no double send.
- Installed window: nothing clickable under the drag strip.

## 8. Rules

- Write only inside `apps/<id>/`, `data/i18n/<id>.json` and your private scratch folder (given in your task). Never delete directories. Do not commit, publish, or edit other apps, the store or shared files.
- Close every browser tab you open. Google searches at least 60 seconds apart. No paid data quotas. Prefer public pages and data we already have.
- If you run long, save progress to disk often; the file on disk is the deliverable.

## 9. Report back (short)

- Path, `<title>`, capabilities object, manifest permissions.
- Layout map: how the main window maps to the original.
- Counts from FEATURES.md: BUILT / AI / NO, and the 5 most important things a long-time user would still miss.
- Migration: formats in and out, what the round-trip or import test showed.
- Tests run and results (P0/P1 found and fixed), and what you could not test.
- Store entry: `subtitle` (≤ 6 words) and `desc` (2-3 sentences) in English and Chinese, `perms` list.
