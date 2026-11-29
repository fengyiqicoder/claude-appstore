# Notion AI Alt: feature map

Target: Notion (web/desktop), single user. Sources: Mobbin `web/0032_notion-web-*` (602 screens, 146 named flows; flow names below are quoted from it), Notion's public help pages for keyboard shortcuts, Markdown shortcuts and the "Export all workspace content" format. Migration tier **C** (export package).

Legend: rank **D** daily, **W** weekly, **R** rarely. Decision **BUILT** = hand-built UI in the same place and with the same name/shortcut, **AI** = reachable through Ask Claude (tool operations named), **NO** = not possible or out of scope (reason given).

Ask Claude tools: `search`, `read_page`, `read_database`, `apply` (typed op batch: `create_page`, `set_page`, `trash_page`, `restore_page`, `duplicate_page`, `append`, `insert`, `set_content`, `update_block`, `update_blocks`, `delete_blocks`, `move_blocks`, `sort_blocks`, `replace_text`, `create_database`, `add_property`, `update_property`, `delete_property`, `add_rows`, `update_rows`, `delete_rows`, `add_view`, `update_view`, `delete_view`). One request = one undo step; the summary under the answer is computed from the ops that returned ok.

## Layout map (current Notion desktop app → this app)

Checked against the owner's screenshot of the current Notion desktop app (layout only) and Mobbin web screens.

| Region | Notion desktop | Here |
|---|---|---|
| Very top | Tab bar: back / forward, page tabs with ×, "+" new tab | Same tab bar (up to 12 tabs, remembered across launches; middle-click closes). In the installed window it is the drag strip, 86px left gap for the traffic lights when the sidebar is closed |
| Sidebar top row | Sidebar toggle, inbox, new page (compose) | Sidebar toggle (⌘\\), new page (compose). Inbox: NO |
| Sidebar search | "Search or ask ⌘K" box | Same box, opens the one ⌘K palette |
| Sidebar nav | Home pill + AI chat bubble + calendar; New page, New chat, Library | Home pill + Ask Claude bubble (side panel); New page; New chat (Claude as a full page, ⌘J); Library (all pages, newest first, filter All / Pages / Databases). Calendar: NO |
| Sidebar sections | Upcoming events, Shared, Private tree | Favorites (when any), Private tree with ▸, hover "…" and "+", drag to reorder/nest, "Add new". Upcoming events and Shared: NO (no calendar account, no other people), so they are not shown as dead links |
| Sidebar bottom | Customize sidebar, workspace/user switcher ▾, help ?, apps | Templates, Import, Trash, Settings, then workspace switcher ▾ (rename, settings, backup, restore, import) and ? (keyboard shortcuts) |
| Page top bar | Breadcrumb, "🔒 Private ▾" chip, Share, copy link, ☆, … | Breadcrumb, "🔒 Private ▾" chip (says the page lives on this computer; export/backup), "Edited …", Share (export copies), ☆, "…" page menu (font, copy contents, duplicate, move to, trash, small text, full width, lock, Ask Claude, translate, undo/redo, import, export, version history, word count). Copy link: NO |
| Center | Icon, cover, title, block editor or database | Same |
| Database toolbar | View tabs (e.g. "View all"), filter, sort, automations ⚡, AI autofill ✦, search, view settings, blue New ▾ | View tabs + "+", filter, sort, AI autofill ✦ (pick a property, Claude fills it), search, view settings, blue New ▾ (new page, add rows with Claude, import CSV). Automations: NO |
| Floating | Round AI button bottom right | Ask Claude button bottom right |
| ⌘K | One palette: search pages and commands, ask AI | Same: pages, then actions, then "Ask Claude: …" (first when nothing matches), then "New page: …" |
| ⌘J | Notion AI chat | Ask Claude side panel (New chat in the sidebar opens it full page) |

Default view on launch: the tabs open last time (Home on first launch, with the "Bring your Notion data" step).

## The formula: top ~20% hand-built, the other ~80% through Ask Claude

User value = (new experience − old experience) − switching cost. How the feature list splits:

- How to read the counts below: the rows list Notion features one per line, and most of what Notion ships is many small rarely-used variations (formulas, bulk edits, filter groups, block colors on many blocks, reorganizing, renaming, sorting) that are not separate rows. By usage, the hand-built part is every **daily** row (23 of 23 BUILT) and the common **weekly** rows (37 of 43 BUILT; the 6 NO are collaboration features); the rarely used rows are split between BUILT (19, mostly cheap settings and import/export), AI (6 plus the open-ended long tail) and NO (21).
- **Hand-built (the daily and common weekly ~20%)**: page tree, new page, search/⌘K, block editor with "/" and Markdown shortcuts, inline formatting, drag/block menu, to-dos/toggles/lists/headings, @-mentions, sub-pages, favorites, trash, icons/covers, tabs, databases (table/board/list/calendar/gallery, properties, filter/sort/group, open as page), templates, undo/redo, import/export. These have real UI where Notion puts it, with Notion's names and shortcuts.
- **Ask Claude (the long tail, ~80% of the feature list by count)**: anything that is a bulk or rare edit is done by Claude through the `apply` ops, as one undo step with a verified change list. Proven by `tests/t4-ai.mjs` (13 requests, every one checks the workspace changed, then all are undone):

| Long-tail request (Notion feature it replaces) | Ops used | Test |
|---|---|---|
| Recolor every heading (text color on many blocks) | `read_page`, `update_blocks` | t4 #1 |
| Check off all to-dos (bulk block edit) | `update_blocks` | t4 #2 |
| Find & replace across the workspace | `replace_text` | t4 #3 |
| Rename a page, set icon, move a page (sidebar edits by description) | `search`, `set_page` | t4 #4 |
| Add a select property and bulk-set it by filter ("Adding a select property", bulk edit) | `read_database`, `add_property`, `update_rows` | t4 #5 |
| Add a board view grouped by status ("Switching layouts") | `add_view` | t4 #6 |
| Delete rows matching a filter ("Archiving bulk pages") | `delete_rows` | t4 #7 |
| Turn a list into a database with dates/checkboxes ("Creating a database") | `create_database`, `append` | t4 #8 |
| Q&A over the workspace with links to source pages (search / ask mode) | `search`, `create_page` with `page:` links | t4 #9 |
| Sort a list (no Notion UI) | `append`, `sort_blocks` | t4 #10 |
| A failing op is reported as failed, never claimed | `trash_page` | t4 #11 |
| Create, trash, restore, favorite, full width in one request | `create_page`, `trash_page`, `restore_page`, `set_page` | t4 #12 |
| Filter and sort a view ("Filtering a database", "Sorting a database") | `update_view` | t4 #13 |
| Same, when tools are unavailable (JSON fallback) | `set_page` | t4 fallback |

- **Common AI generation (where Notion puts its AI)**: space on an empty line / ⌘J in a block → write, continue, summarize, brainstorm, outline, action items; selection → improve, fix grammar, shorter, longer, tone, summarize, explain, translate, continue (replace / insert below / discard, undoable); page menu → Translate (new page); database ✦ → AI autofill of a property; New chat / ⌘K → draft a page or database from a description, ask about the workspace. Tested in `tests/t7-aigen.mjs`.

## Sidebar and navigation

| Feature | Rank | Decision |
|---|---|---|
| Page tree with nested pages, expand/collapse | D | BUILT |
| "+" on a tree row adds a page inside | D | BUILT |
| "…" row menu: favorite, duplicate, rename, move to, export, trash | W | BUILT ("copy link", "open in new tab": NO, one window) |
| Drag a page in the tree to reorder / nest | W | BUILT |
| Favorites section ("Favoriting a page") | W | BUILT |
| Collapse sidebar ⌘\\ | W | BUILT |
| Home with recently visited cards | D | BUILT |
| Back / forward ⌘[ ⌘] | W | BUILT |
| Search or ask ⌘K / ⌘P ("Searching Notion") | D | BUILT, one palette; falls through to "Ask Claude: …" |
| Tabs (desktop app tab bar) | D | BUILT |
| Library (all pages) | W | BUILT |
| Search filters (by creator, teamspace, date) | R | AI (`search` + `read_page`) |
| Teamspaces, Shared section ("Creating a teamspace") | W | NO: single user, no server |
| Inbox / notifications ("Inbox", "Editing notification settings") | W | NO: no other people |
| Multiple workspaces / accounts ("Adding a workspace", "Switching workspaces", "Adding an account", "Logging out") | R | NO: one local workspace |

## Pages

| Feature | Rank | Decision |
|---|---|---|
| Create page ("Creating a page", ⌘N / Ctrl+Alt+N) | D | BUILT |
| Title, emoji icon ("Adding an icon", "Adding an emoji") | D | BUILT (emoji picker with random/remove) |
| Cover ("Adding a cover", "Uploading a cover") | W | BUILT: colors, gradients, own upload, remove. Notion's gallery images: NO (not copied) |
| Generate cover with AI | R | NO: no image generation in the runtime |
| Sub-pages ("Adding a sub-page") | D | BUILT (/page, + in tree, @ "New page …") |
| Favorite ☆ | W | BUILT |
| Duplicate page ("Duplicating a page", ⌘D) | W | BUILT |
| Move page to (⌘⇧P) | W | BUILT |
| Trash and restore ("Archiving a page", "Deleting a page", "Trash") | W | BUILT (Trash dialog with search, restore, delete permanently, empty) |
| Lock page | R | BUILT |
| Page font Default / Serif / Mono, small text, full width ("Customizing a page") | R | BUILT |
| Version history / restore ("Version history", "Restoring a version") | R | BUILT (local snapshots about every 10 minutes per page) |
| Word count in page menu | R | BUILT |
| Copy link to page | W | NO: pages have no web address; @-mention or "Link to page" instead |
| Translate a page ("Translating a page") | R | BUILT via Claude (page menu → Translate → new page) |
| Page analytics ("Updates and analytics") | R | NO: no other viewers |
| Turn into wiki / verification ("Turning a page into Wiki", "Adding a verification") | R | NO: team feature |
| Present mode | R | NO: out of scope for this version (full width + hide sidebar is the closest) |
| Publish to web, site styling ("Publishing a page", "Customizing site styling", "Share a site", "View site") | R | NO: no hosting from an artifact |
| Share / invite / guests ("Inviting a user to a page", "Inviting a guest") | W | NO: single user |

## Block editor

| Feature | Rank | Decision |
|---|---|---|
| Text, H1–H3, bulleted, numbered, to-do, toggle, quote, callout | D | BUILT |
| "/" command menu with filter | D | BUILT |
| Markdown shortcuts while typing (#, -, *, 1., [], >, ", ---, ```) | D | BUILT |
| **bold**, *italic*, ~~strike~~, `code` typed inline | D | BUILT |
| Inline formatting toolbar on selection (bold, italic, underline, strike, code, link, color, turn into, Ask Claude) ("Formatting a text") | D | BUILT |
| ⌘B ⌘I ⌘U ⌘⇧S ⌘E ⌘K | D | BUILT |
| Text color / background color | W | BUILT |
| Links (paste URL on selection, link popover, remove link) | W | BUILT |
| @-mention page / date / new page ("Adding a mention tag") | W | BUILT |
| Drag handle ⋮⋮ and "+" on hover ("Moving a block") | D | BUILT |
| Block menu ⌘/: turn into, duplicate, delete, color, move, Ask Claude ("Changing a text block type", "Duplicating a block") | D | BUILT |
| ⌘⌥0–8 turn into | W | BUILT |
| Multi-block selection (Esc, shift-click, drag, ⌘A ⌘A) then delete/move/turn into/color | W | BUILT |
| Tab / Shift-Tab nesting | D | BUILT |
| ⌘⇧↑/↓ move block, ⌘D duplicate block, ⌘Enter check to-do / open toggle | W | BUILT |
| Divider | W | BUILT |
| Code block with language ("Adding a code") | W | BUILT |
| Simple table (rows/columns, header row, insert/delete) | W | BUILT |
| Image upload, paste and drop ("Uploading an image", "Adding an image") with caption | W | BUILT |
| Image crop, alt text ("Cropping an image", "Adding an alt text") | R | NO (crop) / BUILT as caption only |
| Page block, link to page | W | BUILT |
| Columns (2 and 3) | W | BUILT (from "/" menu; no drag-to-create columns) |
| Copy / cut / paste blocks, paste Markdown and HTML | D | BUILT |
| Undo / redo with Notion-like granularity | D | BUILT |
| File attachment block ("Adding a file") | R | BUILT for imported files (download); upload of arbitrary files: AI/NO |
| Web bookmark, video/audio embed ("Adding a web bookmark", "Embedding a video", "Uploading an audio") | R | NO: external embeds are blocked by the runtime CSP; links remain as links |
| Buttons with actions ("Creating a button", "Adding an action") | R | AI (Claude runs the same ops on request) |
| Tabs block ("Adding a tabs block") | R | NO |
| Synced blocks, equations, table of contents, breadcrumb block | R | AI for table of contents (`insert` of a link list); others NO |
| Comments, discussions, reactions, suggestions ("Commenting on a block", "Suggesting an edit", "Accepting a suggestion", "Discussions") | W | NO: collaboration features; Claude edits are reviewed through undo instead |

## Databases

| Feature | Rank | Decision |
|---|---|---|
| Create database, inline or full page ("Creating a database") | W | BUILT (/table view etc., New database) |
| Table view with resizable columns | D | BUILT |
| Board view grouped by select/status, drag cards | W | BUILT |
| List, Gallery, Calendar views ("Switching layouts") | W | BUILT |
| Add / rename / duplicate / delete / reorder views ("Reordering views") | W | BUILT |
| Property types: title, text, number, select, multi-select, status, date (range, time), checkbox, URL, email, phone, person (text), relation (text), created / last edited time | D | BUILT |
| Formula, rollup, files & media, created by, unique ID ("Adding a formula property") | R | AI (`update_rows` fills computed values once); live formulas: NO |
| Edit options and colors ("Adding options", "Renaming a status") | W | BUILT |
| Filter (simple and multiple), sort, search ("Filtering a database", "Sorting a database", "Searching a database") | W | BUILT |
| Advanced nested AND/OR filter groups ("Filtering a database (advanced)") | R | AI (`update_view` with filters; groups flattened to AND) |
| Group rows | W | BUILT (board; table/list group by in view settings) |
| Property visibility ("Editing property visibility") | W | BUILT |
| Open row as page / side peek | D | BUILT |
| Archive or delete rows in bulk ("Archiving bulk pages") | R | BUILT (row menu) + AI (`delete_rows` with where) |
| Database templates | R | NO (page templates exist instead) |
| AI autofill of a property ("Creating an AI autofill") | W | BUILT: column menu → "Fill with Claude" |
| Automations ("Creating an automation") | R | NO: nothing runs in the background |
| Dashboard views, charts ("Creating a view (dashboard)") | R | NO |
| Import CSV as database ("Importing a CSV file") | R | BUILT |
| Export view as CSV | R | BUILT |

## Notion AI

| Feature | Rank | Decision |
|---|---|---|
| AI chat panel ("Chatting with AI", "Chat", "Notion AI") | D | BUILT: Ask Claude right panel, ⌘J, sidebar item, floating button |
| Space on an empty line → write with AI ("Adding a text block with AI") | W | BUILT |
| Selection AI menu: improve, fix grammar, shorter, longer, tone, summarize, explain, translate, continue | W | BUILT (insert / replace / discard; undoable) |
| Q&A over the workspace with links to source pages ("Turning on ask mode") | W | BUILT (`search`, `read_page`, answers link pages) |
| Draft a page or database from a description | W | BUILT (`create_page`, `create_database`) |
| Copy / save a response ("Copying a response", "Saving a response") | R | BUILT (copy; "save" = ask Claude to put it on a page) |
| Mention a page in the AI chat | R | AI (Claude searches by title) |
| Personalization, instructions, skills ("Editing AI personalization", "Adding custom instructions", "Adding a skill") | R | NO: not persisted per user in this version |
| Voice input ("Recording voice input") | R | NO in this version |
| Feedback thumbs ("Giving feedback") | R | NO |
| AI meeting notes, transcription ("Creating an AI meeting note", "Transcribing a meeting") | W | NO: no audio capture |
| AI agents, connectors, triggers ("Creating an AI agent", "Connecting an AI connector", "Setting up a trigger") | R | NO (see report: `mcp` capability) |
| Slides with AI ("Creating a slide with AI") | R | NO |
| Long tail (bulk edits, reorganize, rename, sort lists, recolor, convert lists to databases, add views, fill properties, move pages) | — | AI (see op list above) |

## Settings, import, export

| Feature | Rank | Decision |
|---|---|---|
| Dark mode ("Switching to dark mode") ⌘⇧L | R | BUILT (Light / Dark / System) |
| Language ("Changing language") | R | BUILT (English / 中文) |
| Start week on Monday | R | BUILT |
| Keyboard shortcuts sheet ("Keyboard Shortcut") | R | BUILT |
| Templates gallery ("Template detail") | W | BUILT (6 original templates) |
| Import Notion export zip (Markdown & CSV, and HTML) | R | BUILT (one step, summary with counts, one undo step) |
| Import Markdown / CSV / HTML files | R | BUILT |
| Import PDF ("Importing a PDF file") | R | NO |
| Export page as Markdown / HTML / PDF ("Export a page") | R | BUILT |
| Export workspace as Markdown & CSV zip | R | BUILT (same folder/file shape as Notion's) |
| Backup / restore whole workspace | R | BUILT |
| Profile, members, groups, billing, trials ("Editing profile", "Creating a group", "Starting a free trial", "Canceling a free trial") | R | NO: no accounts |
| Connected apps / integrations / API ("Connecting an app", "Connecting to Notion Calendar") | R | NO |
| Sync across devices | — | NO: local storage only (backup zip to move) |
| Notion Mail, Calendar, Library, Agents marketplace, Consultants | R | NO: separate products |

## Counts

Rows above (114 features): **BUILT 79**, **AI 7** (plus the whole long tail through the op list), **NO 28**. Several BUILT rows note a missing sub-feature.
