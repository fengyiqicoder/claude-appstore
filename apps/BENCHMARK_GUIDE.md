# Benchmark apps: the five rules (2026-11-30)

Two apps are being taken to "benchmark" quality first; the other 21 will then be brought to the same bar. **Notion AI Alt** stands for products that have a web version, **Xmind AI Alt** for desktop-only products. Read `apps/ALT_GUIDE.md` first; this file adds five rules from the owner and wins where they disagree.

The formula still holds: user value = (new experience − old experience) − switching cost. New experience = free + Claude woven in. Everything below is about driving switching cost toward zero.

The split rule is now: **everything the original's interface shows, ours shows in the same place; commonly used features are hand-built, uncommonly used ones are carried out by AI behind the same button** (see "The split rule" in ALT_GUIDE.md). It replaces the 20% / 80% wording everywhere.

## Rule 1. Benchmark first
Finish these two to a standard the owner can hold up as the model. Prefer depth and polish on the screens people see every day over more features.

## Rule 2. Common screens show the same information as the original
A long-time user must see what they are used to seeing, in the same place, from the first second.
- **Launch state is the original's launch state.** Never drop the person into an empty editor if the original opens somewhere else. (The owner's example: Excel does not open on a blank sheet; it opens on a start page with recent files and templates.)
- For every common screen (launch/home, the main working screen, new-item flow, search, settings, empty states) write the list of information items the original shows and where, then show the same items in the same places. Put this "screen parity" table in FEATURES.md.
- If an item cannot exist here (an account, a cloud count), do not delete the slot: show its local equivalent in the same position (see Rule 5).
- First-run content matters too: if the original gives a new user a starter page or sample file, ship an original equivalent of it (our own wording and artwork, same purpose and structure).

## Rule 3. English and Chinese, complete
- Every string in both languages, chosen by browser language with a manual switch in Settings.
- Use the original product's **own official terms** in each language (its real menu names in Chinese and in English), not our paraphrase. Reference captures are listed in each app's task.
- No leftover English in zh-CN and no Chinese in en-US, except user content and product names.

## Rule 4. AI is woven in the way the original weaves in its own AI
Two kinds of AI entry, both required: (a) AI woven in where the original puts its own AI (below), and (b) one first-level, always-visible button in the top bar that opens a chat with Claude about the current file (panel beside the document, Cmd/Ctrl+J). The chat panel is closed by default; it is not permanently docked. Study how the original inserts AI and do the same, powered by Claude. Notion is the reference pattern for document-style apps:
- **Inline, in the flow of the page.** On an empty line pressing Space (and the "Ask AI" chip on a new page, and the slash menu) opens a slim prompt bar *inside the document*, not a dialog or side panel.
- **While it works:** a small inline "Writing…" state with a Stop control; text streams into the page.
- **The result lands in the page, tinted as "new", with a compact review bar attached:** a one-line summary of what was done, accept (✓ / Enter), discard (Esc), try again, continue in chat. Nothing is final until accepted; accept and discard are each one undo step.
- **On a selection:** the floating format toolbar's first item is "Ask AI", opening a short menu (improve writing, fix spelling and grammar, shorter, longer, change tone, simplify, translate, explain, plus a free prompt). The change is shown in place with the same review bar.
- **Chat as a full page** ("New chat", ⌘J): a centred composer with a few suggestions and recent chats; and a small floating AI button at the bottom-right of a page that opens the same chat beside the page, already knowing the page.
- **Search and ask in one box** (⌘K).
- In databases: AI autofill of a property.
- The 80% long tail ("do anything else") runs through these same entries with tools that change the workspace; the summary of what changed is computed from a diff and verified, and a false "done" is contradicted on screen. Keep all of that from ALT_GUIDE §4, only the *presentation* changes.
For other kinds of apps translate the same idea: AI appears at the object you are working on, the result appears in the document as a reviewable draft, and one keystroke accepts or discards it.

## Rule 5. Every cloud storage feature becomes local storage
List every feature of the original that depends on its cloud and map it, in a "Cloud → local" table in FEATURES.md:
- account / sign-in → a local profile (name, avatar initial), no sign-in anywhere;
- cloud document list / workspace / sync → a local library stored on this computer (IndexedDB), with real file open/save where the original has files;
- "Saved to cloud" status → "Saved on this device";
- share / publish / send → export or copy, labelled as such;
- version history, trash, favourites, recents, templates → the same features kept locally;
- collaboration (comments by others, presence, permissions), share links and publish-to-web → removed from the interface entirely, never shown disabled.
Nothing may claim or imply that data leaves the computer, except the text explicitly sent to Claude when the person asks.

## Deliverables for a benchmark app
- The app, rebuilt from sources (shipped file == fresh build), zero open P0/P1 by `apps/TEST_STANDARD.md` and the checks in `apps/ALT_REGRESSION.md`.
- FEATURES.md with: screen parity table (Rule 2), Cloud → local table (Rule 5), AI entry points and how each maps to the original's (Rule 4), BUILT/AI/NO table.
- Side-by-side screenshots, original vs ours, for: launch screen, main working screen, the AI flow (prompt → working → review → accepted), in English and in Chinese, saved under your scratch folder in `compare/`. The reference captures contain the owner's private file names and thumbnails: use them for layout only and never copy them into the repo, the app, samples or tests.
- A short report: what changed for each of the five rules, tests run, anything not tested.

## After every build (maintainer steps, owner 2026-11-30)
Run on the built file, in this order, before publishing: `python3 data/i18n/apply.py <id>`, `python3 data/icons/apply_dock_icons.py <id>` (the app's own icon from `data/icons/<id>.svg` becomes the Dock icon), `python3 data/apply_install_prompt.py <id>` (opened in Claude Desktop: not installed yet => a dialog invites the person to install it; already installed => a dialog tells them to open the installed app). An app without the install dialog or with a placeholder Dock icon is not ready to publish. Build scripts must not strip these blocks; "shipped == fresh build" is checked after these three steps.
