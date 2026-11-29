# Fantastical AI Alt — features of the original and what this app does

Target: **Fantastical for Mac** (Flexibits), the calendar with natural-language entry. Not in the local Mobbin library; researched from flexibits.com help pages (keyboard shortcuts, calendar views, adding events and tasks, tips) on 2026-11-28. Generic calendar interaction patterns (week grid, drag to create, all-day lane) follow Apple Calendar / Google Calendar / Cron conventions.

Decision key: **BUILT** = hand-built UI in the same place, with the same words and shortcuts. **AI** = done by Ask Claude through tools that really change the calendar (tool operations named). **NO** = impossible in an artifact (reason given) and what replaces it.

Rank: D = daily, W = weekly, R = rarely.

## Layout map of the original's main window (and this app)

| Region | Fantastical for Mac | This app |
|---|---|---|
| Top-left | traffic lights, sidebar toggle | same (80 px left padding when installed, sidebar toggle) |
| Sidebar, top | natural-language field "New event or task" with live parse preview | same, with Event/Task switch (⌘K), live preview card showing title, date/time, repeat, location, invitees, alerts, calendar |
| Sidebar, middle | mini month calendar (current view range highlighted, dots for busy days) | same, with optional week numbers |
| Sidebar, bottom | DayTicker / upcoming list: scrolling days with events and tasks, overdue tasks first | same ("Upcoming"), switches to search results while searching and to a task list with ⌘R |
| Sidebar footer | calendar sets, add, settings | calendar sets + calendars popover, import, settings |
| Main toolbar | view switcher Day / Week / Month / Year, ◀ Today ▶, search | same order; Ask Claude button and "…" menu at the right |
| Main area | the calendar view | Day / Week (time grid + all-day lane + second time zone column), Month, Year |
| Details | popover next to the event (⌘E / double-click) | same; edits are a draft saved on close, "only this event / all future events" asked for repeating ones |
| Right panel | (none) | Ask Claude, docked right, ⌘⇧K or the toolbar button |

Default view on launch: Week (the person's last view is remembered).

## Features

### Entering events and tasks (natural language)
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Type a sentence, live preview of title/date/time/location/calendar | D | BUILT | Parser in code, English + Chinese; ↩ adds, esc clears |
| Times "1pm", "at 7", "noon", ranges "9-10", "5-6pm", "11-1pm", "10pm-1am", "from 2 to 4pm" | D | BUILT | bare 1–7 read as PM, as the original |
| Dates "tomorrow", "Friday", "next Tuesday", "Dec 3", "3/12", "in 3 days", "end of month", "this weekend" | D | BUILT | 3/4 order follows Settings → General |
| Date ranges "from August 9-18", "Dec 3 - Dec 5", "from 1/21 to 2/23" | W | BUILT | all-day span |
| Durations "for 45 minutes", "for 2 hours" | W | BUILT | default duration in Settings |
| Location "at Cafe Rio" | D | BUILT | the last "at X" left after dates/times |
| Calendar "/work", "/w" (prefix match) | D | BUILT | |
| Alerts "alert 15 min", "alert 1 day", "remind me 2 hours before", "no alert" | W | BUILT | |
| Repeats "every other Tuesday", "every weekday", "Tuesdays and Thursdays", "every 2nd Friday", "on the 2nd Friday of every month", "every month on the last day", "every year on 5/16", "… until 2/5", "… 10 times" | W | BUILT | becomes a real RRULE |
| Tasks: start with "task", "todo", "reminder", "remind me to"; priority "!!!"; "due Friday" | D | BUILT | ⌘K switches event/task while typing, as in the original |
| Exact title in quotes `"Prepare for Wacky Wednesday" on Tuesday` | R | BUILT | |
| Time zones "3pm EST", "Flight 593 on Monday 3pm EST to 6pm PST" | R | BUILT | end read in its own zone |
| Invitees "with Sam" (kept in title, added as invitee text) | W | BUILT | invitations are not sent (see NO) |
| URL in the sentence | R | BUILT | |
| Chinese phrases: 明天下午3点开会一小时, 每周一早上9点站会, 后天晚上7点 吃饭 在海底捞, 任务 交报告 12月1日, 提前1天提醒, 每月15号 | — | BUILT | |
| Anything the parser can't express ("the Friday after my dentist") | R | AI | ⌘↩ in the entry field sends it to Ask Claude → `create_event` |

### Views and navigation
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Day, Week, Month, Year views; segmented switcher | D | BUILT | ⌘1 … ⌘4 |
| Quarter view | R | NO → Month + Year | not built; Month and Year cover it |
| Today, previous/next | D | BUILT | ⌘T, ← →, ⇧← ⇧→ day, ⇧↑ ⇧↓ week |
| Mini calendar, click a day, double-click to open the day | D | BUILT | |
| DayTicker / upcoming list | D | BUILT | loads more days as you scroll (up to 2 years) |
| Now line, weekend shading, today highlight | D | BUILT | |
| Week numbers | R | BUILT | Settings → General |
| Hour height / zoom | R | BUILT | Settings → General |
| Light / dark appearance | W | BUILT | follows the system or forced |

### Editing events
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Drag in the grid to create | D | BUILT | 15-minute snapping, ⇧ for 1-minute |
| Double-click empty time / day to create | D | BUILT | |
| Drag to move (across days, into all-day lane and back) | D | BUILT | ⌥-drag duplicates |
| Drag the bottom / top edge to resize | D | BUILT | |
| Month view: drag between days | W | BUILT | keeps the time of day |
| Details popover: title, location, all-day, starts/ends, time zone, repeat, alerts, calendar, invitees, URL, notes | D | BUILT | ⌘E / ⌘I / ↩ / double-click |
| Repeat presets and custom rule ("every 2nd Friday until Jun 30") | W | BUILT | |
| "Only this event / All future events" for repeating events (change and delete) | W | BUILT | first occurrence → "all events" |
| Delete ⌫, Duplicate ⌘D, Copy/Paste ⌘C/⌘V | W | BUILT | |
| ⌃⌘←/→ move a day, ⌃⌘↑/↓ move 15 min, ⌃⇧↑/↓ move the end 15 min | W | BUILT | Ctrl+Alt on Windows |
| Undo / redo of every edit | D | BUILT | ⌘Z / ⇧⌘Z, toast Undo button |
| Tentative / free (availability) | R | AI | `update_events` set `tentative` / `free` |
| Event colors other than the calendar's | R | NO | colors are per calendar, as in iCloud |
| Bulk edits ("move all Thursday afternoon meetings to Friday") | W | AI | `query_events` + `update_events` (`shift_days`, `shift_minutes`, `move_to_date`, `set.start/end`) |
| Rename/retime a whole series from any occurrence | W | AI + BUILT | `update_events` scope `all` |
| Cancel occurrences on holidays | R | AI | `delete_events` scope `this` (Claude supplies holiday dates; the app has no holiday calendar) |

### Tasks
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Tasks with due date/time, checkbox, in list and in views | D | BUILT | all-day lane or at their time |
| Task list (⌘R): overdue, today, upcoming, no date, completed | W | BUILT | |
| Task details: title, due, priority, calendar, notes | W | BUILT | |
| Repeating tasks | R | BUILT (imported/typed) | completing moves it to the next date and keeps a done copy |
| Bulk task changes | R | AI | `update_tasks`, `complete_tasks`, `delete_tasks`, `create_task` |
| Todoist / Things / Google Tasks accounts | R | NO | needs their servers; tasks come in as VTODO in .ics |

### Calendars and calendar sets
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Calendars with color, show/hide | W | BUILT | calendars popover from the sidebar footer |
| New / rename / recolor / delete calendar | R | BUILT + AI | `create_calendar`, `update_calendar`, `delete_calendar` (with `move_to`) |
| Calendar sets, ⌃1 … ⌃9 to switch | W | BUILT | Alt+1… on Windows; set 1 = All Calendars |
| Create sets by description | R | AI | `create_set` |
| Default calendar for events / tasks | R | BUILT | Settings |

### Search
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Search events and tasks (title, location, notes, invitees, calendar) | W | BUILT | ⌘F; results in the sidebar list; ⌘↓ / ↩ jumps to the first |
| Questions about the calendar ("when did I last see Ana?") | R | AI | `query_events` with `text` |

### Time zones
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Time zone support: events keep their own zone, DST-correct | W | BUILT | IANA zones via Intl; floating events follow the display zone |
| Show the calendar in another zone (time zone override) | R | BUILT | Settings → Time Zones |
| Second time zone column in day/week view | R | BUILT | Settings → Time Zones |
| Per-event time zone in details | R | BUILT | |

### Alerts, menu bar, quick entry (installed app)
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Alerts before events / at task time | D | BUILT | system notifications when installed (`notifications`), in-window banner otherwise |
| Menu bar item with upcoming events | D | BUILT | `menu-bar` permission; menu shows the next events and tasks |
| Mini Window from the menu bar | D | BUILT (approximation) | the app window shrinks to a 340×640 panel at the top-right showing entry field, mini month and upcoming list; a native popover under the menu bar icon isn't available to artifacts |
| Global shortcut to open quick entry (⌃⌥Space) | W | BUILT | `shortcuts`; ⌥⇧Space on Windows (Ctrl+Alt chords aren't allowed there); changeable |
| Dock badge, "Keep Mini Window in front" (⌃⌘A) | R | NO | always-on-top needs a frameless window; not worth the `overlay` permission |
| Print ⌘P | R | BUILT (installed only) | `desktop.window.print()`; browsers can't print from an artifact |

### Data in and out
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Import .ics (Apple Calendar export), Google export .zip, Outlook .ics | — | BUILT | VEVENT with TZID / UTC / floating / VALUE=DATE, DURATION, RRULE (+EXDATE, RDATE, RECURRENCE-ID overrides, cancelled instances), VALARM, ATTENDEE/ORGANIZER as text, URL, STATUS, TRANSP; VTODO; X-WR-CALNAME, X-APPLE-CALENDAR-COLOR; Windows zone names; unknown VTIMEZONE → its standard offset |
| Re-importing the same file | — | BUILT | matched by UID in that calendar: updates, no duplicates |
| Export | — | BUILT | one .ics per calendar inside a .zip (the downloads allowlist has no .ics); CSV with Google's import columns + calendar/repeat/time zone/type |
| Own backup / restore (.json) | — | BUILT | |
| Paste .ics text or an email | — | BUILT / AI | pasted VCALENDAR imports; a pasted message goes to "turn an email into an event" |
| Subscribe to a calendar by URL (holidays, sports, Interesting Calendars) | W | NO | the artifact can't fetch other hosts (CSP); import the .ics file instead |
| iCloud / Google / Exchange account sync | D | NO | needs OAuth and their servers. The `mcp` capability can call claude.ai connectors, but no Google Calendar connector schema was available to build against, and guessing tool names is not allowed; see the report |
| Apple .icbu archive | R | NO | proprietary bundle; export .ics per calendar |

### Things that need other people or the network
| Feature | Rank | Decision | What replaces it |
|---|---|---|---|
| Sending invitations, RSVP, accept/decline | W | NO | invitees kept as text and exported in ATTENDEE |
| Openings (booking links) and Proposals (vote on times) | W | NO / AI | "Find a time" proposes slots from your free time (AI), you send them yourself |
| Interesting Calendars (sports, TV, holidays) | R | NO | import an .ics; Claude can create holiday events on request (`create_event`) |
| Weather forecast in the calendar | W | NO | needs a weather service |
| Conference-call detection / join button | W | BUILT (partial) | an https link in URL/notes shows an "Open link" button; no provider detection |
| Travel time, maps | R | NO | needs a maps service |
| Focus filters, widgets, Siri, Apple Watch | R | NO | not available to artifacts |
| Scheduling AI in the original ("Fantastical AI"/Openings assist) | — | AI | see Generation below |

### Common AI generation (Ask Claude panel → Generate)
| Feature | Tool operations |
|---|---|
| Plan my week from a pasted to-do list into free slots (review list, clashes flagged) | free slots computed in code → `create_event` |
| Turn a pasted email / invite / message into an event (time zones converted) | `create_event` (with `time_zone`, `alerts`, `attendees`, `url`) |
| Agenda summary for the selected day | read-only (events and tasks of the day) |
| Find a time that fits constraints ("afternoons, not Friday") | free slots in code → Claude picks → picks that don't fit are dropped → `create_event` on click |
| Hours by calendar / title / weekday | `time_totals` (exact, computed by the app) |
| Free time | `find_free_time` |

### AI rows tested with a stubbed `sample` (test/ai.mjs)
1. Move all Thursday-afternoon meetings to Friday, same time — `query_events` → `update_events shift_days:1`.
2. Block 2 hours of focus time each weekday morning next week where free — `find_free_time` → `create_event` ×4 (Thursday had no free 2 hours).
3. Hours of meetings last month by calendar — `time_totals` (checked against an independent sum).
4. Cancel the standup on public holidays — `delete_events` scope `this` → 2 EXDATEs.
5. Rename a repeating series — `update_events` scope `all`.
6. Move weekly review to 3pm from next week on — `update_events` scope `future` (series split).
7. New Travel calendar and move the flight into it — `create_calendar` + `update_events set.calendar:"$c"` (ref).
8. 15-minute alert on everything tomorrow — `update_events` scope `this` (other days untouched).
9. Delete an event — `delete_events`.
10. Add a task — `create_task`.
11. Retime the whole standup series from a later occurrence — `update_events` scope `all` (EXDATEs follow).
12. Bad ids / unknown op — errors shown, no change claimed.
13. Two tool calls, three events — one change card, one Undo removes all three.

## Counts

BUILT 58 · AI 15 (9 feature rows plus the 6 generation features) · NO 13. Rows marked "BUILT + AI" or "NO / AI" are counted under their first word.

## Shortcuts: Cmd+K

Fantastical uses ⌘K to switch event/task while typing in the entry field. That stays. Everywhere else ⌘K opens the command menu (built commands, then "Ask Claude to: …"), and ⌘⇧K opens the Ask Claude panel directly; there is also an "Ask Claude" button in the toolbar. ⌘↩ in the entry field sends the sentence to Claude.
