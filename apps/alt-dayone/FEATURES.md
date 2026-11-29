# Day One AI Alt — feature map

Sources (read 2026-11-28): dayoneapp.com guides "Keyboard shortcuts – macOS and iOS", "Exporting entries", "Importing Data from Plain Text", "Go Deeper" (Labs), "Markdown Guide"; the public Day One JSON parsers kwo/dayone2md (`schema.go`, `photos.go`) and marcdonald/obsidian-day-one-importer, whose test data is a real Day One export (`Dev Journal.json` + `photos/`, `videos/`, `audios/` named by md5). Day One is not in the local Mobbin library; Mobbin's Apple Journal (ios 0458), Stoic (0027), 5 Minute Journal (0579) and ABY Journal (0309) were used for interaction ideas only (insights, places list, recently deleted).

Rank: **D** daily, **W** weekly, **R** rarely. Decision: **BUILT** (hand-built UI, same place/name/shortcut), **AI** (Ask Claude does it through the page tools `search_entries`, `read_entries`, `apply_operations`; the op names are listed), **NO** (not possible here, with what replaces it).

## Layout map (Day One for Mac → this app)

| Region | Day One for Mac | Here |
|---|---|---|
| Left sidebar | Journals list (colour, entry count), All Entries, journal "…" menu, "+" new journal; sidebar toggle ⌘J | Same: All Entries, journals with colour and count, "+" new journal, journal menu (Edit, Journal info, Export, Delete). Below: On This Day, Starred, Tags (with counts), Trash. Bottom: Bring your Day One data, Settings |
| Toolbar over the list | View switcher Timeline / Media (Photos) / Map / Calendar (⌘1–⌘4), search, "+" new entry with templates menu | Same order and shortcuts. Map shows a list of places (no map tiles offline) |
| Middle column | Entry list with month headers, date block per day, first line as title, snippet, time, location, weather, photo thumbnail | Same; grouping by day / month / year in the list menu. Daily prompt card and On This Day banner at the top |
| Right | Entry editor: date/time at top (click to change), metadata bar (journal, location, weather, tags, star), formatting toolbar ("Aa"), body with inline photos/video/audio/PDF | Same. "Ask Claude" button at the right end of the editor's top bar opens the Claude panel docked on the right |
| Menus | File (New Entry, Import, Export), Edit, Format (headings, lists, checklist, quote, code, highlight), View, Journal | Quick Access (⌘K) lists every command; entry "…" menu; journal menu |

Default view on launch: All Entries, Timeline, the newest entry open.

## Features

### Writing
| Feature | Rank | Decision |
|---|---|---|
| New entry ⌘N (current journal, now, local time zone); "+" button; empty entries discarded when you leave them | D | BUILT |
| New Entry in Window ⌘⇧N | R | BUILT as new entry in focus mode (sidebar and list hidden; ⌃⌘F toggles it) |
| Rich text: Title/H1–H6, body, bold ⌘B, italic ⌘I, underline ⌘U, strikethrough ⌘⇧X, highlight, inline code, code block, quote, bulleted/numbered list, checklist ⌘⇧T, link ⌘⇧K, horizontal rule | D | BUILT (toolbar + shortcuts) |
| Markdown while typing (`# `…`###### `, `- `, `* `, `1. `, `[] `/`- [ ] `, `> `, ```` ``` ````, `---`, `**b**`, `*i*`, `~~s~~`, `==h==`, `` `c` ``) and `--` → em dash | D | BUILT |
| Paste rich text (sanitized), Paste as Plain Text ⇧⌘V, paste/drop images | D | BUILT |
| Photos inline: drop, paste, picker; re-encoded through a canvas (max 2560 px), EXIF capture date kept; gallery of photos in the entry | D | BUILT |
| Video, audio and PDF attachments inline (players / PDF card with Save copy) | W | BUILT |
| Record audio in the app; Day One server transcription | W | NO — no microphone in the artifact runtime and no Day One servers. Replacement: attach an audio file; paste a transcript and Claude turns it into an entry (AI) |
| Drawing / sketch | R | NO — not built; attach an image instead |
| Find in entry ⌘F | W | BUILT (highlights matches, ↩ next) |
| Word count, character count | W | BUILT (metadata bar) |
| Entry templates: gallery of 10 original templates, "+" menu, save an entry as a template, edit/delete templates, template sets journal and tags | W | BUILT |
| Daily prompts (prompt card, shuffle, answer as an entry) | W | BUILT (original list of 60 prompts, English and Chinese) |
| Go Deeper: reflection prompts from what you wrote | W | AI generation (editor "Go Deeper" button; inserts a prompt into the entry, native undo) |
| Improve, shorten, continue, translate selected text | R | AI generation (review then replace, ⌘Z undoes) |
| Title suggestion / entry summary | R | AI generation |

### Entry metadata
| Feature | Rank | Decision |
|---|---|---|
| Date and time editing, all-day entries, time zone of the entry (entries keep the zone they were written in) | W | BUILT |
| Journals: move entry to another journal | W | BUILT |
| Tags: add/remove (⌘T), autocomplete, tag list with counts, rename/delete tag | W | BUILT |
| Starred | W | BUILT |
| Pinned entries | R | BUILT (pinned on top of the journal) |
| Location (automatic GPS + reverse geocoding) | D | NO automatic — no location or network. Replacement: type a place by hand (name, city, country); imported coordinates are kept and exported back |
| Weather (automatic from a service) | D | NO automatic — no network. Imported weather is kept, shown and exported back; otherwise left empty (optional manual temperature/conditions) |
| Activity, steps, music, device info | R | NO automatic; imported values kept for export |
| Edit history (versions) | R | NO — not built; ⌘Z inside the entry and app-level Undo |

### Browsing
| Feature | Rank | Decision |
|---|---|---|
| Timeline / list ⌘1 with date headers, grouping by day/month/year, thumbnails | D | BUILT |
| Media (Photos) view ⌘2: all photos/videos/audio/PDFs by month | W | BUILT |
| Map view ⌘3 | W | NO map tiles (no network). Replacement: Places list grouped by country and place with counts, click to filter |
| Calendar view ⌘4: month grid with dots in journal colours, counts, click a day | W | BUILT |
| On This Day (same date in past years; Feb 29 entries shown on Feb 28 in non-leap years) | W | BUILT (sidebar item + banner) |
| Search all ⌘⇧F with filters: journal, tag, starred, date range, has photos/media, place | W | BUILT |
| Quick Access ⌘K: jump to journal/entry/command | W | BUILT, plus fall-through "Ask Claude to: …" |
| Back / forward ⌘[ ⌘] between opened entries; ↑/↓ in the list; ←/→ between panes | D | BUILT |
| Starred / tag filters in the sidebar | W | BUILT |
| Trash (recently deleted, restore, empty) | R | BUILT |
| Journal info: entries, days, words, media, current and longest streak, entries per month | W | BUILT |
| Group entries by meaning ("all entries from my trip in March → new journal Japan 2026") | R | AI: `search_entries{from,to,text}` → `create_journal`, `update_entries{set.journal}` |
| Tag by meaning ("tag every entry that mentions running with #fitness") | R | AI: `search_entries{text}`, `read_entries` → `update_entries{add_tags}` |
| Star by meaning ("star the entries where I wrote about my dad") | R | AI: `search_entries`, `read_entries` → `update_entries{set.starred}` |
| Fix dates in bulk ("entries written after midnight belong to the previous day") | R | AI: `search_entries{time_from,time_to}` → `update_entries{shift_days:-1}` or `{set.date,set.time}` |
| Fill or fix locations in bulk ("entries mentioning Kyoto: set location Kyoto, Japan") | R | AI: `update_entries{set.location}` |
| Merge / rename / clean tags by meaning | R | AI: `rename_tag`, `delete_tag`, `update_entries{add_tags,remove_tags}` |
| Edit text in bulk ("replace 'Mom' with 'Mum' everywhere", "add a heading to every workout entry") | R | AI: `replace_text`, `append_text`, `set_text` |
| Trash or restore entries by description | R | AI: `trash_entries`, `restore_entries` (undoable, entries stay in Trash) |
| Make a template from a description | R | AI: `create_template` |

### Journals
| Feature | Rank | Decision |
|---|---|---|
| Create, rename, colour, reorder (drag), delete journal (entries go to Trash) | W | BUILT |
| Journal lock (passcode/Touch ID) ⌘⇧L | R | NO — the page can't hold a real lock; the shortcut says so |
| End-to-end encryption, sync between devices, account | — | NO — local-only app; data stays in this browser's storage. Replacement: backup zip + Day One JSON export |
| Shared journals, comments, reactions | — | NO — single user, no server |
| Instagram/Google/Apple Health auto-imports | — | NO — no access to other services |
| Book printing | — | NO — no print service. Replacement: export the journal as PDF |

### AI generation (Claude, only when you ask)
| Feature | Rank | Decision |
|---|---|---|
| Reflection prompts from recent entries | W | AI generation (Ask Claude panel + editor Go Deeper) |
| Week / month / year in review with links to the entries it used; save as an entry | W | AI generation |
| Mood and topic trends over time (chart per month, top topics) | R | AI generation (`sample.json`, chunked by month) |
| Turn a voice-memo transcript or pasted notes into an entry (title, formatting, tags), review first | W | AI generation → `create_entry` |
| Ask about your past ("when did I last see Anna?") with links to source entries | W | AI (`search_entries`, `read_entries`; answer cites `[[entry:ID]]` links rendered as buttons) |

### Data and desktop
| Feature | Rank | Decision |
|---|---|---|
| Import Day One JSON export (.zip): journals, dates, time zones, rich text (from `richText`, else Markdown `text`), tags, starred, pinned, all-day, location, weather, photos/videos/audio/PDFs by md5 | R | BUILT (one drop, summary with counts) |
| Import Day One plain-text export, and plain text/Markdown files (one entry per file; date from front matter or file name) | R | BUILT |
| Export entry / journal / all: Day One JSON zip, Markdown (zip with media), PDF | R | BUILT (PDF pages are rendered images: text not selectable) |
| Backup and restore (own zip with media) | R | BUILT |
| Journaling reminders (daily time, prompt in the notification) | W | BUILT (fires while the app is open; notifications in the installed app) |
| Menu bar entry ⌃⇧D (customizable) | W | BUILT (installed app: menu bar item + global shortcut; permissions asked from a click in Settings) |
| Themes light/dark/auto, font size, first weekday, 12/24 h | R | BUILT |
| Day One Gold / subscription, account, web app | — | NO — not needed |

## Ask Claude: tool operations

`search_entries{text?, journal?, tag?, starred?, from?, to?, time_from?, time_to?, has_media?, place?, in_trash?, limit?, offset?}`, `read_entries{ids[]}` and `apply_operations{operations[]}` with: `create_journal`, `update_journal`, `delete_journal`, `create_entry`, `update_entries` (ids; set journal/starred/pinned/date/time/time_zone/all_day/location/weather; add_tags, remove_tags, shift_days, shift_minutes), `append_text`, `replace_text`, `set_text`, `trash_entries`, `restore_entries`, `rename_tag`, `delete_tag`, `create_template`. Every request is one undo step; the summary shown is computed from the real before/after difference, never from Claude's words.

## Shortcuts (checked against Day One's page)

⌘N, ⌘⇧N, ⌘1–⌘4, ⌘B, ⌘I, ⌘U, ⌘⇧X, ⌘⇧K (link), ⌘⇧T (checklist), ⌘E / ⌘↩ (edit mode: in/out of the editor), ⌘F, ⌘⇧F, ⌘J, ⌘T (tags), ⌘, , ⌘⇧L (says lock isn't available), ⌃⌘F (focus), ⌘K (Quick Access), ⌘[ / ⌘], ←/→ panes, ↑/↓ items, ⌘Z / ⇧⌘Z, ⇧⌘V, ⌘⌫ (move entry to Trash), ⌃⇧D (menu bar entry, installed app). On Windows every ⌘ is Ctrl (⌃⌘F is Ctrl+Alt+F).

**⌘K decision:** ALT_GUIDE asks for ⌘K to open the assistant, but ⌘K is Day One's own Quick Access, so ⌘K stays Quick Access (a long-time user expects it) and anything typed that isn't a command, journal or entry falls through to "Ask Claude to: …". The Claude panel itself opens with ⌥⌘K (Ctrl+Alt+K) and the always-visible "Ask Claude" button.

## Counts

Feature rows in the tables above: BUILT 34 · AI 17 (10 done through the journal tools, 7 generation features) · NO 13 (each NO row says what replaces it). Several BUILT rows bundle many Day One features (for example the rich-text row covers 15 formats).
