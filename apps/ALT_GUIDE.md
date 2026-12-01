# AI Alt lineup: what every one of the 23 apps must be (2026-11-28)

Read `apps/BUILD_GUIDE.md` first (technical contract, Mobbin paths, testing, rules). This file adds the product rules for the "AI Alt" lineup and wins where the two disagree.

## 0. The formula

User value = (new experience − old experience) − switching cost.

- **New experience** = the original product's layout and everyday features, plus Claude built in, for free.
- **Switching cost** must be as close to zero as we can get: same places, same words, same shortcuts, and the person's old data comes in on day one.

A person who has used the original for years should sit down and work without reading anything.

## The split rule (owner, 2026-11-30, final wording; replaces every "20% / 80%" wording in this file and in BENCHMARK_GUIDE.md)

**100% of the original's layout + a first-level entry to talk to Claude about the current file. Commonly used features run as code; uncommonly used features are executed by AI.**
(方针：100% 布局 + AI 对话一级入口；常用功能代码执行，不常用功能 AI 执行。)

Why: people anchor a product's value on the old screen. A missing button reads as "worth less than the original", whatever the AI can do.

1. **Layout is 100% of what can work offline.** Networked features are removed (see REMOVED below); everything else: every toolbar button, ribbon tab and command, panel section, menu and menu item, context-menu item and settings entry of the original exists here with the same name, place and order. Draw our own icons; never copy artwork.
2. **Behind each control, one of four implementations** (record which in FEATURES.md):
   - GUI (code): hand-built, behaves like the original. Required for the "many users + frequent" quadrant and for everything caught by the filter in item 3.
   - AI: the control runs a prepared Claude request through the app's tools on the current selection/document. If the original opens a dialog with options, show a small dialog with the same options first, then run. Result is one undo step with the verified change summary. While running the control shows progress; if Claude is unavailable it says so, it never fails silently.
   - LOCAL: the cloud feature's local equivalent in the same slot (Share -> export/copy, account -> local profile).
   - REMOVED (owner, 2026-11-30, replaces the earlier "shown disabled with a reason"): features that need the network, a server or other people are deleted from the interface entirely: collaboration (invite, members, presence, comments and mentions of other people, permissions), share links and publish-to-web / public pages, teamspaces and team libraries, cloud sync and accounts, usage statistics, integrations with online services. No disabled button, no tooltip, no empty slot; the remaining controls close the gap and keep the original's order. If the feature has a real local equivalent it stays as LOCAL in the same slot (Share -> export / copy; cloud file list -> local library; version history -> local history). FEATURES.md keeps a row for each removed control marked REMOVED with the reason, so the inventory still accounts for 100% of the original.
3. **Deciding "commonly used" (owner, 2026-11-30): the quadrant method.** For every control estimate two things: how many users use it (many / few) and how often those users use it (frequent / occasional).
   | | few users | many users |
   |---|---|---|
   | **frequent** | AI | **CODE** |
   | **occasional** | AI | AI |
   Only "many users + frequent" is commonly used and runs as code. The other three quadrants are executed by AI (the owner accepts the wait for power users and for occasional actions).
   - Evidence for the two estimates, written in FEATURES.md per control: (a) shown in the original's default screen vs. needs switching/expanding; (b) marked paid/PRO by the original (=> few users); (c) on the path of a typical task (5-8 tasks walked from launch to saved result); (d) how many times it is used while making one document (adding a subtopic: dozens; changing the colour scheme: once).
   - **Filter applied before the quadrant: what AI cannot do must be code regardless of quadrant.** Continuous manipulation (drag, resize, zoom, pan, typing, selection); choosing among things you must see (colour, font, shape, theme pickers: the picker is code, applying it broadly can be AI); producing exact files or output (open/save the native format, export, print); live modes (presentation playback, preview). Rule of thumb: if there is no decision for Claude to make and no document edit to perform, it is not an AI task.
   - Features already hand-built stay hand-built even if they now fall in an AI quadrant.
4. **A first-level chat entry (owner, 2026-11-30).** Every app has one always-visible, top-level button (in the main window's top bar, never inside a menu) that opens a conversation with Claude about the current file: read it, answer about it, and change it through the same tools. One click or Cmd/Ctrl+J; it opens as a panel beside the document and already knows the current file and selection. This is in addition to the AI entries placed where the original puts its own AI (Rule 4 of BENCHMARK_GUIDE), and it can do anything any control can do.
5. FEATURES.md: one row per control of the original, grouped by where it lives, with the implementation (GUI / AI / LOCAL / NO) and, for AI rows, the tool operations used. A control of the original with no row is a defect.

## 1. Name and identity

- `<title>` is exactly `<Target> AI Alt` (for example `Word AI Alt`). Chinese name in `data/i18n/<id>.json`: `<Target> AI 替代`.
- Never call the app by the bare product name, and never "version / edition / pro / plus".
- Do not copy the original's logo, icon artwork, illustrations, brand fonts or marketing copy. Layout conventions, command names, menu structure and keyboard shortcuts are fine and wanted.
- Keep `function dockIcon()`; the maintainer swaps in the real icon from `data/icons/<id>.svg`.

## 2. Research the original before touching code

Workflow order (owner, 2026-11-30): (1) inventory every control of the original; (2) strike the networked ones (REMOVED rule above; checklist in ALT_REGRESSION.md "Networked-feature removal check"); (3) quadrant each remaining control: many+frequent = code, rest = AI, filter items = code; (4) build at 100% layout of what remains; (5) independent QA incl. the quadrant-one matrix, the removal check and the file exchange test against the real original (ALT_REGRESSION.md); (6) after-build steps (i18n, Dock icon, install dialog) and publish.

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

## Lineup changes (owner)
- 2026-11-30: **Sketch AI Alt is replaced by Figma AI Alt** (`apps/alt-sketch` -> to be rebuilt as a Figma alternative). It is a local version: Figma's layout, files stored on this computer, no accounts, no team/multiplayer features (those slots are shown disabled with a reason or mapped to local equivalents per Rule 5 of BENCHMARK_GUIDE.md). Work starts after the two benchmarks are approved.
- 2026-11-30: **Day One AI Alt is dropped for now** (`apps/alt-dayone`). Do not work on it, test it or list it in the store until the owner says otherwise; keep the folder and sources as they are. The lineup is 22 apps.
- 2026-11-30: **Lineup cut to 15 apps (owner).** Keep: Word, Excel, PowerPoint, Acrobat; Notion; Xmind; Things; Grammarly, QuillBot, DeepL; Canva, Figma (replaces Sketch), Miro; Speechify; Fantastical. Dropped for now (keep folders and sources untouched; no work, no tests, no store listing): Evernote, Bear, MindNode, Todoist, Lucidchart, Anki, Photomath, Day One.
- 2026-11-30: **Fantastical AI Alt is dropped from the first batch** (`apps/alt-fantastical`; keep folder and sources untouched; no work, no tests, no store listing). The first batch is 14 apps: Word, Excel, PowerPoint, Acrobat; Notion; Xmind; Things; Grammarly, QuillBot, DeepL; Canva, Figma, Miro; Speechify.
- 2026-11-30: **Canva AI Alt is dropped from the first batch** (`apps/design-studio`; reason from the owner: without a stock asset library it has little point. Keep folder and sources untouched; no work, no tests, no store listing). The first batch is 13 apps: Word, Excel, PowerPoint, Acrobat; Notion; Xmind; Things; Grammarly, QuillBot, DeepL; Figma, Miro; Speechify.
- 2026-11-30: **Speechify AI Alt and QuillBot AI Alt are dropped from the first batch** (`apps/read-aloud`, `apps/rewriter`; keep folders and sources untouched; no work, no tests, no store listing). The first batch is 11 apps: Word, Excel, PowerPoint, Acrobat; Notion; Xmind; Things; Grammarly, DeepL; Figma, Miro.
- 2026-11-30: **Build order and which original to study (owner):** Word, Excel, PowerPoint (web versions) -> Things (desktop) -> Figma (desktop) -> Miro (web) -> Acrobat (desktop) -> DeepL (desktop) -> Grammarly (desktop). Step 1 of the workflow (live inventory of the original's controls) runs ahead, asynchronously, for all of them; briefs in the scratch folder `bench/_brief/`.
- 2026-12-01: **Acrobat AI Alt, DeepL AI Alt and Grammarly AI Alt are dropped from the first batch** (`apps/pdf-chat`, `apps/translator`, `apps/grammar-checker`; keep folders and sources untouched; no work, no tests, no store listing). The first batch is 8 apps: Word, Excel, PowerPoint; Notion; Xmind; Things; Figma, Miro. Build order is now Word, Excel, PowerPoint (web) -> Things (desktop) -> Figma (desktop) -> Miro (web).
- 2026-11-30: **Two serial lanes (owner).** Research lane: step 1 (live inventory) for one app at a time, in the build order, running ahead. Build lane: steps 2-6 for one app at a time, start to finish (strike networked controls -> quadrant -> build -> independent QA -> after-build steps and publish), starting an app only when its step 1 is done; if the next app's step 1 is not ready, the build lane waits. Never two researches at once, never two builds at once.

## Owner decisions per app (2026-12-01)

**Miro AI Alt**
1. Integration-only areas are deleted entirely (third-party connectors, marketplace, Google Drive, embed, interactive display, video call / Talktrack, Engage activities and the integration items in the Tools panel).
2. Timer, Voting, Private mode, Assign status and Save as template are built as LOCAL features (they are paywalled in the original; ours work on this computer).
3. Translate and "Convert to ..." go to Claude (AI behind the same control).
4. The recent-tool slot and pin-to-toolbar are NOT built.

**Figma AI Alt**
1. Build the first two modes only: Draw and Design. Motion and Dev Mode are not built in this version.
2. Video fill, Shader, Make an image, Build this with code, Add motion, Prototype with Agent: a local replacement where code can do it, otherwise Claude behind the same control.
3. Present is the in-app Preview overlay, not a separate window.
4. Context menus keep the older useful items (Select layer, Move to page, Cut ...) in addition to the current ones.

**Jellykit-based products (owner, 2026-12-01)**
Two new products are cloned from jellykit.site, each as ONE big app (not a collection of small tools): a PDF processing app (its 61 PDF tools unified in one workspace) and a "PS" image editing app (its Photo Editor plus the image tools). Research first, same method as the other apps; build after the first batch unless the owner says otherwise.

### PDF product: owner decisions (2026-12-01)

1. Name: our own generic name in the style of "PDF Editor" (zh "PDF 编辑器"), not "<Product> AI Alt" and not Acrobat's naming. Layout follows the Jellykit PDF Editor.
2. Organize view: keep the separate page grid (the Studio grid) next to the Editor's thumbnail column.
3. The original's defects are FIXED, not copied: page operations keep bookmarks, metadata and links; compression that shrinks images but keeps text; redaction of single words; highlight and ink written as real PDF annotations.
4. Office / Markdown / HTML to PDF: generate the PDF directly, not through the browser print dialog.
5. OCR: added, done by Claude.
6. (Not answered; default) Claude button in the header next to Export PDF; the seven inspector page names survive as launcher search aliases.
7. Local storage: keep the automatic recovery copy (and recent files).

## What "100% layout" means (owner, 2026-12-01) — P0

A user who opens the app must see the SAME interface as the original product: the first screen, in the original's default state, side by side at the same window width. This is the definition of 100% layout, and any visible difference on the default view is **P0** (blocks publishing), not a layout miss to fix later.

- The default state is the original's own default as a normal user sees it (Office apps: the **Classic ribbon** is the default; Single Line stays available in Ribbon Display Options).
- Checking labels, order and behaviour is not enough. Every QA round must render the app and the original at the same width, language and theme, put the two images side by side (default view of every tab, plus the narrow-width behaviour), and save the pairs. Structure, sizes, grouping, big/small buttons, labels, icon colour accents, spacing, and what happens when the window is too narrow (the original's own collapse behaviour; never a scrollbar the original does not have) must match.
- The main session looks at the pairs itself before publishing; a test count is not evidence of likeness.

## Owner decisions on what cannot match the original (2026-12-01)

Principle (owner approved): the control keeps the original's position and label; what happens after the click is replaced by what can be done locally; only what cannot be done at all is deleted (never shown disabled).

- **Claude shortcut (all apps):** every shortcut of the original keeps its original meaning (⌘J / Ctrl+J is Justify again in Word and PowerPoint). Ask Claude gets a shortcut the original does NOT use and that the browser and OS do not take: check the vendor's published shortcut list for the app (web and desktop, mac and Windows) plus Chrome / Safari / macOS / Windows before choosing; prefer the same key in every app. First candidate ⌘⇧Y / Ctrl+Shift+Y; if taken in an app, pick the next free one and record it here.
- **Word:** Print = message + Export PDF (kept); ODT export deleted from the menu; spelling suggestions by Claude (kept).
- **Excel:** View > New Window deleted; printing as in Word (PDF); comments are single-author notes without reply threads; shapes exported as pictures (known limit); sheet protection without password.
- **PowerPoint:** Presenter View in the same window as the show; presenter Camera button deleted.
- **Things:** of the 48 system-integration rows, what an installed desktop app can do (global shortcuts, notifications, menu bar item) is built LOCAL; what it cannot (Reminders import, Calendar events, Shortcuts app, URL scheme from other apps, share sheet) is deleted.

### Photo product (Jellykit image tools): owner decisions (2026-12-01)

1. Lightweight editor on the Jellykit Photo Editor layout; not a Photoshop/Photopea-class product, and the "PS gap" (selections, masks, curves, healing, blend modes…) is NOT closed.
2. Name: our own generic name in the style of "Photo Editor" (zh "照片编辑器"), like "PDF Editor".
3. Menu row: design our own (the original has none) to hold the folded-in tools.
4. Screenshot Studio and the mockups go into Frame & border, not a separate mode.
5. The original's defects are fixed (transparency loss, no-op defaults, dead controls, Esc, GIF handling, formats).
6. Camera photo and screen recording are deleted (owner wrote "单调"; read as 删掉, to be confirmed).
7. Neighbouring tools included: social size presets, colour picker, gradient, opening SVG, EXIF viewer/remover; QR and barcode not included for now.
8. Projects can be saved locally as a downloadable project file (in addition to recovery in the browser).
9. Export has a "keep metadata" option (default as the original: strip).

## Lineup change (owner, 2026-12-01)

Miro is dropped from this batch (not built for now). Build order: Word, Excel, PowerPoint, Things, Figma, PDF Editor, Photo Editor, then Notion and Xmind.

## Narrow windows: shrink the way the original does (owner, 2026-12-01)

A toolbar or ribbon never gets a scroll box. At every width the app must reduce itself the way the original does, in the original's order and at the original's breakpoints. For the Office web Classic ribbon that is: small buttons drop their labels, then a group re-flows into three rows, then a whole group becomes one big group button with a chevron that opens the group's controls as a menu; the first groups (Undo, Clipboard) never collapse; tabs that do not fit go into a chevron after the last visible tab; title-bar buttons shrink to icons. Research must capture the original at several widths (1600, 1366, 1280, 1100, 920, 760) and the per-control screenshot test runs at those widths too. A width with no reference prints "no reference"; it is not a pass.

## Interface acceptance is manual (owner, 2026-12-01, later the same day)

The automated per-control screenshot comparison is dropped as a requirement (too slow). The owner checks the interface by eye. "100% layout" keeps its meaning (the default view looks like the original; Classic ribbon by default for Office apps; shrink like the original, never a scroll box), but it is verified by the owner from plain review screenshots and the published app, not by a pixel test. Where earlier sections ask for a comparison test or for references at fixed widths as a gate, read them as guidance for building. See ALT_REGRESSION "Screenshot comparison is no longer a gate".
