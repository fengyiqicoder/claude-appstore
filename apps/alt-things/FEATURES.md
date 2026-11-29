# Things AI Alt — feature map

Target: Things 3 for Mac (Cultured Code). Sources: the owner's own Things 3 window (layout, sidebar, menus, observed 2026-11-28),
Mobbin `ios/0381_things-3-ios` (35 flows: creating a to-do, deadline, repeating, headings, moving, tags filter, Quick Find, Today/This Evening,
Upcoming, Anytime, Someday, Logbook, import), Cultured Code support: Keyboard Shortcuts (2785159), Things URL Scheme (2803573), Repeating To-Dos (2803564),
and the public open-source reader `thingsapi/things.py` for the database schema.

Decision: **BUILT** = hand-built UI, same place/name/shortcut as Things. **AI** = done by Ask Claude (⌘J) through the `query_items` / `apply_operations`
tools (operation names in brackets). **NO** = not possible in an artifact (reason, and what replaces it).

## Layout map of Things 3 for Mac (main window)

| Region | Things 3 | Things AI Alt |
|---|---|---|
| Top | No toolbar. Traffic lights top-left, "new window" icon top-right | Same: empty drag strip; top-right holds Ask Claude (sparkle) and the "…" menu (browser tab only: File/Edit/View/Items/Window) |
| Left | Sidebar: Inbox · Today, Upcoming, Anytime, Someday · Logbook, Trash · projects without area · Areas, each followed by its projects with progress pies. Bottom: "+ New List", settings icon | Same order, same colours of icons (drawn fresh), grey pill selection, counts for Inbox and Today (red when overdue/deadline) |
| Centre | Big title with coloured icon; project: pie + title + "…" + notes; headings in accent colour with hairline and "…"; "Show N more"/"Show N logged items"; to-dos open in place as cards | Same |
| Bottom | Centred icon bar: New To-Do (Magic Plus), New Heading (projects), When, Move, Quick Find | Same, plus disabled state when nothing is selected |
| Right | — | Ask Claude panel (closed by default) |
| Menus | Things, File, Edit, View ▸ Go To, Items, Window, Help | Installed app: native menu bar with the same menus. Browser tab: "…" menu with the same tree |

## Features

| Area | Feature | Use | Decision |
|---|---|---|---|
| Create | New To-Do ⌘N, Space (below selection), Magic Plus button click | daily | BUILT |
| Create | Magic Plus drag into a position in the list (or onto a heading) | weekly | BUILT |
| Create | Paste lines to make to-dos (⌘V with nothing being edited) | weekly | BUILT |
| Create | New Project ⌥⌘N, New Area, New Heading ⇧⌘N, New Heading with Selection ⌥⇧⌘N | weekly | BUILT |
| Create | New Repeating To-Do (File menu) | weekly | BUILT |
| Create | Quick Entry ⌃Space (global) | daily | BUILT: inside the window ⌃Space (and ⌃⇧Space); system-wide ⌃⇧Space in the installed app, because the desktop API needs two modifier keys. It brings the app window forward with the Quick Entry panel; there is no separate floating window |
| Create | Quick Entry with Autofill (grabs the front app's link) | rarely | NO (cannot read other apps) |
| Create | Create to-dos from Mail / Share extension / Siri | rarely | NO (no system integration); paste text and AI "Turn notes into to-dos" replace it |
| To-do card | Title, Notes, Checklist, Tags, When, Deadline in an in-place card (Return / double-click), ⌘Return or Esc closes | daily | BUILT |
| To-do card | Checklist: Return adds next, Backspace on empty deletes, paste multi-line splits into items, ⇧⌘C new checklist, drag to reorder, convert notes to checklist | daily | BUILT |
| Notes | Markdown: bold, italic, strikethrough, highlight, headings, lists, numbered lists, task lists, links, code, code block, quotes; shortcuts ⌘B ⌘I ⌥⌘U ⇧⌘U ⌃⌘1/2 ⇧⌘L ⌥⌘L ⌃⌘L ⇧⌘K ⇧⌘J ⌥⇧⌘J ⌘' ⌘] ⌘[ | weekly | BUILT (rendered when not editing; raw while editing) |
| Dates | When popover: typing ("tom", "next fri", "in 3 days", "evening", "dec 24", "明天", "下周五", "3天后", "今晚"), Today, This Evening, calendar, Someday, Add Reminder, Clear | daily | BUILT |
| Dates | ⌘S When, ⌘T Today, ⌘E This Evening, ⌘R Anytime, ⌘O Someday, ⌃] ⌃[ ±1 day, ⌃⇧] ⌃⇧[ ±1 week | daily | BUILT |
| Dates | Deadline ⇧⌘D, ⌃. ⌃, ±1 day, ⌃⇧. ⌃⇧, ±1 week; "N days left", red "N days ago"/today; deadline items enter Today | weekly | BUILT |
| Dates | Reminders at a time | weekly | BUILT (installed app: notifications permission; browser tab: in-page banner while open) |
| Complete | Check animation, ⌘K Complete, ⌥⌘K Cancel (or ⌥-click checkbox), Undo | daily | BUILT |
| Complete | Move completed items to Logbook: immediately / daily / manually, Log Completed ⇧⌘Y | daily | BUILT |
| Lists | Inbox, Today (+ This Evening section, deadline and overdue), Upcoming (day blocks for 7 days, then by month; templates of repeats), Anytime (grouped by project/area, "Show N more"), Someday, Logbook (grouped by date), Trash (Empty Trash) | daily | BUILT |
| Lists | Tomorrow, Deadlines, Repeating, All Projects, Logged Projects (via Quick Find / View ▸ Go To) | weekly | BUILT |
| Projects | Project page: pie, title, "…" menu, notes, When/Deadline line, headings, Show N logged items, Complete Project (asks about open to-dos), Cancel, Delete, Duplicate, Move to area | weekly | BUILT |
| Projects | Headings: drag to reorder, collapse, "…" menu (Archive, Convert to Project, Delete, rename) | weekly | BUILT |
| Projects | Show/hide later items ⇧⌘E | rarely | BUILT |
| Areas | Area page (projects then loose to-dos), rename, tags on areas, delete, drag projects between areas, sidebar collapse | weekly | BUILT |
| Repeating | After completion / on a schedule (daily, weekly on chosen weekdays, monthly on a day / last day, yearly), every N, deadlines with "days earlier", Pause/Resume/Stop, Create Next Copy, Repeating list ⇧⌘R | weekly | BUILT |
| Repeating | Repeating projects | rarely | AI (create the project again with `create_project`); not a template |
| Tags | Tags popover ⇧⌘T, nested tags, tag filter bar at top of lists (⌘-click several), ⌃Esc clears, Window ▸ Tags manager ⌃⌘T (rename, nest, shortcut, delete), tag shortcuts (⌃+key toggles) | weekly | BUILT |
| Select | Click, ⌘-click, ⇧-click, ↑↓, ⇧↑↓, ⌥↑↓ first/last, ⌥⇧↑↓, ⌘A | daily | BUILT |
| Move | ⇧⌘M Move popover, ⌘↑ ⌘↓ ⌥⌘↑ ⌥⌘↓, drag to reorder / into heading / onto sidebar list, project, area, Trash, Logbook / onto an Upcoming day | daily | BUILT |
| Move | Copy/paste to-dos ⌘C ⌘V, Move Here ⌥⌘V, Duplicate ⌘D | weekly | BUILT |
| Navigate | Quick Find (type anywhere or ⌘F): lists, projects, areas, tags, headings, to-dos, "Continue Search"; ⌘1–6 go to lists; ⌘L Show in parent list; ⌘← back; ⌘/ sidebar | daily | BUILT |
| Navigate | New Things Window ⌃⌘N, open list in new window | rarely | NO (single window artifact). Two tabs of the app stay in sync instead |
| Settings | Move completed items to Logbook, theme, group Today by project/area, Quick Entry shortcut, reminders, menu bar count, language | rarely | BUILT |
| Sync | Things Cloud | weekly | NO (no server). Replaced by Backup / Restore and the add-json export |
| Devices | iPhone, iPad, Apple Watch, Vision | daily | NO. Export JSON → things:///json brings data back into real Things |
| System | Siri, Shortcuts app actions, Calendar events in Today/Upcoming | weekly | NO (no system access). Calendar banner is not shown; Ask Claude covers "plan my day" |
| System | Widgets, Services menu, Share sheet, Spotlight | rarely | NO |
| System | Menu bar extra | rarely | BUILT (installed app, optional: Today's count) |
| Import | Import from Reminders / Todoist / other apps | rarely | BUILT (Things database main.sqlite, Things JSON, plain text, Todoist CSV, Reminders-style lists) |
| Export | (Things has none) | — | BUILT: Things JSON (things:///json format), CSV, Markdown, full backup |
| Print | Page Setup / Print | rarely | BUILT in the installed app (window print); browser tab: export Markdown |
| AI | Turn pasted notes / email into to-dos with When and Deadline | weekly | AI (generation with review) |
| AI | Break a to-do into a checklist | weekly | AI (`update_items` add_checklist) |
| AI | Plan my Today from Anytime | daily | AI (`update_items` when=today/evening) |
| AI | Write a project from a goal, with headings | weekly | AI (`create_project`, `create_heading`, `create_todo`) |
| AI | Weekly review of the Logbook | weekly | AI (`query_items` list=logbook, text answer) |
| AI | Long tail: bulk reschedule, retag, split project by headings, rename, merge projects, "everything with a deadline this week: today" | weekly | AI (`update_items`, `move_items`, `create_heading`, `convert_heading`, `complete_items`, `trash_items`, `create_tag`, `rename_tag`, `set_repeat`) |
| Misc | Find in text ⇧⌘F, Find & Replace in text | rarely | NO (browser find); Ask Claude does replace across to-dos (`update_items` with title/notes) |
| Misc | Cancel (vs complete) items, Logged Projects, Restore from Trash, Put Back | rarely | BUILT |
| Misc | Things URL scheme (things:///add, json, show) | rarely | NO as a URL handler (a web page can't register it); its JSON format is imported and exported |

Counts: BUILT 33 · AI 7 (+ the long tail through the same two tools) · NO 9.

## Shortcut note
Things uses ⌘K for **Complete**. Ask Claude therefore uses **⌘J** (Ctrl+J on Windows) and a visible sparkle button at the top right.
