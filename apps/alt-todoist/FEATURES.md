# Todoist AI Alt — feature map

Sources: Mobbin `web/0137_todoist-web` (344 screens, 97 flows) and `ios/0557_todoist-ios` (326 screens, 104 flows); Todoist help pages "Use keyboard shortcuts in Todoist", "Format a CSV file to import into Todoist", "Import or export a project as a CSV file", "Download or restore backups" (read 2026-11-28).

Rank: **D** daily, **W** weekly, **R** rarely. Decision: **BUILT** (hand-built UI, same place/name/shortcut), **AI** (Ask Claude does it through `query_tasks` + `apply_operations`; the op names are listed), **NO** (not possible here, with the reason).

## Layout map (Todoist web / desktop → this app)

| Region | Todoist | Here |
|---|---|---|
| Left sidebar, top | Avatar/name menu, bell, sidebar toggle | Name menu (productivity, settings, import, backup, shortcuts, command menu, install), sidebar toggle (M). No notifications bell (single user). |
| Left sidebar, nav | Add task, Search, Inbox, Today, Upcoming, Filters & Labels, Completed (More) | Same order and names, counts on Inbox and Today |
| Left sidebar, lists | Favorites, My Projects (nested, colours, counts, ••• menu), Team workspaces | Favorites (projects, filters, labels), My Projects nested with colour `#`, counts and ••• menu. No team workspaces. |
| Left sidebar, bottom | Add team / Help & resources | "Bring your Todoist data", "Help & shortcuts" |
| Top bar (right) | Display (view options), comments, ••• | Display, **Ask Claude**, ••• (project/filter/label menu) |
| Centre | View title, overdue block with Reschedule, sections, task rows, "+ Add task", "Add section" | Same |
| Task row | Round checkbox in priority colour, name, description line, date chip (colour by day), recurring icon, sub-task count, comments, labels, project at right; hover: edit, date, comment, ••• | Same |
| Task view | Modal: left title/description/sub-tasks/comments; right Project, Date, Deadline, Priority, Labels, Reminders, Location | Same minus Location; adds "Break into sub-tasks" (Claude) |
| Right panel | none (AI lives in Quick Add "Task assist"/filter assist) | Ask Claude panel docks on the right |

Default view on launch: Today (Home view setting: Today / Inbox / Upcoming).

## Features

### Capture
| Feature | Rank | Decision |
|---|---|---|
| Quick Add (Q, sidebar button, Cmd/Ctrl+N in app) | D | BUILT |
| Natural-language dates while typing, highlighted (tomorrow 3pm, next Monday, Jan 5, in 3 days, 每周一, 明天下午3点…) | D | BUILT (parser in code, English + Chinese) |
| Recurring dates in words (every weekday, every 2 weeks, every last day, every! 3 days, every jan 5, starting/until) | D | BUILT |
| #project, /section, @label (and %label), p1–p4, !reminder, {deadline}, "for 45 min" duration tokens | D | BUILT |
| Autocomplete for # / @, create new project/section/label from Quick Add | W | BUILT |
| Inline add (A bottom, Shift+A top), Enter keeps adding, Shift+Enter add below | D | BUILT |
| Paste several lines → several tasks | W | BUILT |
| Ramble (voice dictation) | R | NO — no microphone/speech capability in the artifact runtime |
| Email tasks to a project (forwarding address) | R | NO — needs a mail server |
| Attachments, voice notes, emoji reactions on comments | R | NO — no file storage; attachment links in imported comments are kept as text links |
| Turn notes/an email into tasks | W | AI (generation: `create_task`) |

### Organise
| Feature | Rank | Decision |
|---|---|---|
| Inbox, projects, sub-projects (nesting), colours, favourites | D | BUILT |
| Sections: add, rename, reorder (menu + drag), collapse, move to project, duplicate, delete keep/with tasks | W | BUILT |
| Sub-tasks: add, indent/outdent (Ctrl+] / Ctrl+[ and drag left/right), collapse (Shift+E), up to 5 levels | D | BUILT |
| Drag to reorder, to another section/project (sidebar), to a day (Upcoming week strip, calendar, board column) | D | BUILT |
| Multi-select (X, Cmd/Ctrl+click, Shift+click, Cmd/Ctrl+A) and bulk date/move/labels/priority/complete/duplicate/delete | W | BUILT |
| Labels: create, rename, colour, favourite, delete; label view | W | BUILT |
| Priorities P1–P4 (1–4 keys, Y menu) | D | BUILT |
| Deadlines | W | BUILT |
| Duration | R | BUILT (from Quick Add / import; shown on row) |
| Duplicate task / project | R | BUILT |
| Move whole groups by meaning ("everything about the launch into a new project with sections by week") | R | AI: `create_project`, `create_section`, `update_tasks{set.project,set.section}` |
| Bulk relabel by meaning ("label every task that mentions a person") | R | AI: `create_label`, `update_tasks{add_labels}` |
| Archive project | R | NO (not built) — delete or move to a "Archive" project instead; Claude can do the move |
| Folders / team workspaces, sharing, assigning, others' comments, collaborators | — | NO — single-user app, no accounts or sync |
| Project templates gallery (Todoist's templates) | R | NO (not copied); "Draft a project from a description" (AI: `create_project`, `create_section`, `create_task`) instead |
| Location reminders | R | NO — no location capability |

### Plan
| Feature | Rank | Decision |
|---|---|---|
| Today with Overdue block and Reschedule | D | BUILT |
| Upcoming: week strip, day groups, previous/next week (Shift+←/→), month picker, drag to a day | D | BUILT |
| Recurring tasks reschedule on completion; "Complete forever" (Shift+click) | D | BUILT (month-end, Feb 29, DST-safe date math) |
| Date picker: Today, Tomorrow, This weekend, Next week, No date, calendar, time, Repeat menu, typed dates | D | BUILT |
| Postpone / reschedule many | W | BUILT (bulk date, overdue Reschedule) and AI: `update_tasks{set.due}` / `{shift_days}` |
| "Push all overdue tasks to next Monday except p1" | R | AI: `query_tasks{filter:"overdue & !p1"}` → `update_tasks{ids,set.due}` |
| Plan my day / plan my week | W | AI (generation with review: `update_tasks{set.due}`) |
| Suggest priorities and dates | R | AI (generation with review) |
| Reminders: relative and absolute, auto-reminder for timed tasks; notifications in installed app | W | BUILT (fires while the app is open) |
| Google Calendar sync / calendar events | R | NO — no access to other services |

### View
| Feature | Rank | Decision |
|---|---|---|
| Display: list / board / calendar layout per view | W | BUILT |
| Group by date, date added, deadline, priority, label, project | W | BUILT |
| Sort by name, date, date added, deadline, priority, project; direction | W | BUILT (D/P/N keys) |
| Filter in Display (date, priority, label), show completed tasks | W | BUILT |
| Saved filters with Todoist query syntax: today, overdue, no date, N days, p1–p4, #Project, ##Project, /Section, @label, search:, due before/after:, created before:, recurring, subtask, no labels, & \| ! ( ), commas = several lists, wildcards | W | BUILT |
| Filter assist (describe → query) | R | AI (generation: query, validated in code) |
| Search (/, F) and Quick Find / command menu (Cmd/Ctrl+K) listing commands, projects, labels, filters, tasks | D | BUILT, with fall-through "Ask Claude to: …" |
| Completed view (activity), mark as not completed, undo toast | W | BUILT |
| Task view with prev/next (K/J), go to project (Shift+G) | D | BUILT |
| Insights / activity log for teams | R | NO (team feature) |
| Print (Cmd+P) | R | NO — `window.print()` is not allowed in the runtime |
| Zoom shortcuts | R | NO — handled by the host window |

### Productivity
| Feature | Rank | Decision |
|---|---|---|
| Daily and weekly goals, streaks, days off, last-7-days chart | W | BUILT |
| Karma, karma levels, leaderboards | — | NO (by decision) |
| Weekly review | W | AI (generated text in the panel) |

### Settings, data, desktop
| Feature | Rank | Decision |
|---|---|---|
| Theme (system/light/dark), language, time format, date order, week start, home view, smart date toggle, sidebar counts | R | BUILT |
| Backup download / restore (own JSON, whole data incl. completed) | R | BUILT |
| Import Todoist backup .zip and project CSV; export project CSV and all projects as zip | R | BUILT |
| Keyboard shortcuts sheet (?) | R | BUILT |
| Menu bar item with today's count and list; global Quick Add shortcut; Dock badge; reminder notifications | W | BUILT (installed app; permissions asked from a click in Settings → Desktop app) |
| Sync between devices, integrations, account, 2FA, billing | — | NO — local-only app |
| Todoist connector through `mcp` | — | NO (described only): the runtime reference in this repo (`apps/_ref`) has no `mcp` contract, so a page cannot be tested against a Todoist connector here. The CSV/zip route is the supported migration. |

## Ask Claude: tool operations

`query_tasks{filter?, project?, text?, include_completed?, limit?, offset?}` and `apply_operations{operations[]}` with: `create_project`, `update_project`, `delete_project`, `create_section`, `update_section`, `delete_section`, `create_label`, `rename_label`, `delete_label`, `create_filter`, `update_filter`, `delete_filter`, `create_task`, `update_tasks` (ids or filter; set content/description/priority/due/deadline/project/section/parent/labels/duration; add_labels, remove_labels, shift_days), `complete_tasks`, `uncomplete_tasks`, `delete_tasks`, `add_note`. Every request is one undo step; the summary shown is computed from the real before/after difference, never from Claude's words.

## Counts

Rows in the tables above: BUILT 36 · AI 9 (plus 1 row that is both BUILT and AI) · NO 14. Many BUILT rows bundle several Todoist features (for example the filter-syntax row covers 15 operators).

## Shortcuts checked against Todoist's page

Q, A, Shift+A, / or F, Cmd/Ctrl+K, G then I/T/U/P/V/L/H, H, M (sidebar — in Todoist M toggles the sidebar; **V** is "Move to…"), E, Shift+E, Cmd/Ctrl+E, Alt+click edit, Enter (open), T, Shift+T, 1–4, Y, C, L, V, ., X, Cmd/Ctrl+click, Shift+click, Cmd/Ctrl+A, Cmd+Delete / Shift+Delete, Ctrl+] / Ctrl+[, Shift+V, S, W, D/P/N, Shift+G, J/K and arrows, Cmd/Ctrl+↑/↓ (and Ctrl+Home/End on Windows), Shift+←/→ in Upcoming, Cmd/Ctrl+Z, Cmd/Ctrl+Enter save, Cmd/Ctrl+↑/↓ to edit the task above/below, O then S/P/T/H/U, Alt/Option+P new project, Shift+Cmd/Ctrl+P/L/F new project/label/filter, Cmd/Ctrl+, settings, and in the installed app Cmd/Ctrl+N and Cmd/Ctrl+1–4. Global Quick Add is Alt+Shift+Space by default (Todoist uses Option+Space / Ctrl+Space; installed web apps need two modifiers).
