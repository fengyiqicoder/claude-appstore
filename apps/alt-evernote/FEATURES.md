# Evernote AI Alt: feature map

Target: Evernote (desktop and web, v10 layout). Researched 2026-11-28 from the local Mobbin library
`web/0382_evernote-web-*` (397 screens, 94 flows; all flow names read, 21 screens viewed: Home, Notes three-pane view,
editor with toolbar, Insert menu, note "…" menu, sort/view menu, filter menu, Notebooks table, Tags, Tasks, task
dialog, reminder dialog, note history) and `ios/0135_evernote-ios-*` (flow names). File format checked against the
published DTDs `evernote-export4.dtd` and `enml2.dtd`; keyboard shortcuts checked against third-party copies of
Evernote's shortcut list (the help-center page refuses automated reads).

Decision key: **BUILT** = hand-built UI in the same place, with the same name and shortcut as Evernote.
**AI** = done by asking Claude (⌘K with nothing selected, the Ask Claude button, or the AI ▾ menu); the tool
operations that make it possible are named. **NO** = not possible in an artifact, with what replaces it.

Ask Claude tools: `search_notes` (Evernote search syntax), `read_note` (content as numbered blocks in Markdown),
`list_library` (notebooks, stacks, tags, shortcuts, saved searches), `apply_operations` with typed ops:
notes `create_note`, `update_note`, `move_notes`, `copy_notes`, `trash_notes`, `restore_notes`, `tag_notes`,
`merge_notes`, `set_reminder`, `add_shortcut`, `remove_shortcut`; notebooks `create_notebook`, `rename_notebook`,
`delete_notebook`, `set_stack`; tags `create_tag`, `rename_tag`, `merge_tags`, `delete_tag`, `nest_tag`;
content `replace_text`, `insert_blocks`, `replace_blocks`, `delete_blocks`, `set_checked`, `set_content`;
tasks `add_task`, `update_task`; `save_search`. Every request is one undo step; the summary is computed from a
before/after diff of the library and re-checked against storage before it is reported.

## Layout map

| Region | Evernote | This app |
|---|---|---|
| Left sidebar, top | Account row (avatar, name, bell), Search box, green "+ Note" with "…" (more create options), Task, Event | Account row (menu: settings, import, backup, shortcuts), Search, "+ New" (Note, Task, Notebook, Note from template, Note from a description), Task button |
| Left sidebar, list | Home, Shortcuts (with items), Recent notes, Notes, Tasks, Files, Calendar, Templates, Notebooks, Tags, Shared with me, Spaces, Trash (under More) | Home, Shortcuts (items, drop target), Recent notes, Notes, Tasks, Files, Templates, Notebooks (stacks and notebooks, drop targets), Tags (drop target), Trash. Calendar, Shared with me, Spaces: not built |
| Middle | List header: title + count, Notes / Reminders tabs, filter button (Tags, Located in, Created, Updated), options button (Sort by Title / Date updated / Date created, View as Cards / Snippets / Side list / Top list, Show in preview: Images, Body text, Tags, Reminders; Show in groups); filter chips under the header | Same header, tabs, filter menu, options menu, chips, four views (Top list is a table above the editor) |
| Right, top | Collapse (<<), expand (↗), breadcrumb Notebook › Title, Share, copy link, "…" | Collapse, expand, breadcrumb (notebook opens Move), Ask Claude button (where Share sits), "…" |
| Right, toolbar | Insert ▾, task, event, undo, redo, AI ▾, text style (Aa ▾), font (Sans Serif ▾), size (15 ▾), color ▾, B, I, More ▾ (underline, strikethrough, highlight, bullets, numbered, checklist, link, alignment, indent, outdent, code block, divider, clear formatting) | Same order; the More items show inline when the window is wide and fold into More ▾ when narrow |
| Right, body | "Edited <date>", title, note body | Same, plus the note's task group above the body |
| Right, footer | Reminder bell, add tag, tag chips | Same |
| "…" menu | Open in Lite editor, Share, Copy link, Move, Copy to, Duplicate, Edit tags, Save as Template, Add to Shortcuts, Pin to Notebook, Pin to Home, Remove note thumbnail, Collapsible sections, Find in note, Note info, Note history, Print, Move to Trash | Copy internal link, Move, Copy to, Duplicate, Edit tags, Save as template, Add to Shortcuts, Pin to Home, Find in note, Note info, Note history, Export (.enex, HTML, Markdown, PDF), Print (PDF), Move to Trash |
| Home | "Your Home", customize (pencil), widgets: Inspiration, Notes (recent cards), Scratch pad, Recently captured, Pinned note, Tasks, Shortcuts, Tags | Same widgets (own wording, no illustrations); customize shows/hides each |

## Features

Usage: D = daily, W = weekly, R = rarely.

### Notes and the editor
| Feature | Use | Decision | Notes |
|---|---|---|---|
| New note | D | BUILT | ⌘N / Ctrl+N, "+ New", list header, Home card |
| Title and body editing, autosave | D | BUILT | Saves to IndexedDB as you type |
| Undo / redo | D | BUILT | ⌘Z, ⇧⌘Z / Ctrl+Y and toolbar; own history per note so block commands undo in one step |
| Text styles: large, medium, small header, normal text | D | BUILT | Aa ▾ menu, Insert ▾, Markdown shortcuts (`# `, `## `, `### `) |
| Font family and size | W | BUILT | Sans Serif / Serif / Slab / Monospace / Handwritten, 8–72 |
| Text color | W | BUILT | Palette + clear |
| Bold, italic, underline, strikethrough | D | BUILT | ⌘B, ⌘I, ⌘U, Ctrl⌘K / Ctrl+T |
| Highlight | W | BUILT | Ctrl⌘H / Ctrl+Shift+H, five colours |
| Bullet, numbered lists | D | BUILT | ⇧⌘U / Ctrl+Shift+B, ⇧⌘O; `- `, `1. ` |
| Checklist | D | BUILT | ⇧⌘C / Ctrl+Shift+C, `[] `; click box to check |
| Link (add, edit, remove) | D | BUILT | ⌘K with text selected, ⇧⌘K removes |
| Alignment, indent, outdent | W | BUILT | Tab / ⇧Tab in lists |
| Code block | W | BUILT | Insert ▾, More ▾, ```` ``` ```` |
| Divider | W | BUILT | ⇧⌘H / Ctrl+Shift+-, `---` |
| Quote | R | BUILT | Insert ▾ |
| Clear formatting | W | BUILT | ⇧⌘F / Ctrl+Space |
| Tables: insert, add/remove rows and columns, cell colour, delete table | W | BUILT | Insert ▾ → Table; table menu on the cell |
| Images: paste, drop, pick, resize, download | D | BUILT | Stored in IndexedDB; drag the corner or Small / Medium / Full |
| File attachments as chips, download | W | BUILT | Any type; PDF shows as a chip with download |
| Note links: copy internal link, paste to link, Insert → Link to note, New linked note | W | BUILT | Ctrl⌥⌘C / Ctrl+Alt+L |
| Find in note (and replace) | W | BUILT | ⌘F / Ctrl+F |
| Table of contents | R | AI | `insert_blocks` |
| Collapsible sections | R | NO | Not built; headings stay visible |
| Sketch, handwriting | R | NO | Needs a drawing canvas not in scope; drop an image instead |
| Audio recording and transcription | R | NO | Microphone isn't available to the page; attach an audio file instead |
| Encrypted text (en-crypt) | R | BUILT | Kept as a locked chip and exported unchanged; decrypting AES sections with the passphrase is built (Web Crypto), RC2 is not |
| Lite editor, note in new window | R | NO | One window; expand (↗) gives the same focus |
| Paste a web page (instead of the web clipper) | W | BUILT | Keeps headings, lists, tables, links and pasted images; remote images become links because the page can't load other sites |

### Organize
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Notebooks: create, rename, delete, open | W | BUILT | ⇧⌘N / Ctrl+Shift+N; Notebooks view and sidebar |
| Stacks | W | BUILT | Drag a notebook onto another to stack, "Move to stack…" |
| Move note, copy to notebook, duplicate | W | BUILT | Ctrl⌘M / Ctrl+Shift+M; drag note onto a notebook |
| Tags: add from footer, tag view, rename, delete, nest | W | BUILT | ⌃⌘T and ⇧⌘T in the editor; drag tag onto tag to nest; drag notes onto a tag |
| Merge tags | R | BUILT | Tag menu "Merge into…"; AI `merge_tags` |
| Shortcuts (notes, notebooks, tags, searches) | D | BUILT | "Add to Shortcuts", drag to Shortcuts, ⌘1–9 / Ctrl+1–9 |
| Pin to Home | W | BUILT | Pinned note widget |
| Multi-select notes: move, tag, shortcut, merge, export, delete | W | BUILT | ⌘/Shift click, ⌘A in the list |
| Merge notes | R | BUILT | Multi-select → Merge; AI `merge_notes` |
| Reminders: add, date presets, mark done, Reminders tab | W | BUILT | Desktop notification in the installed app (permission asked on click), in-page alert otherwise |
| Tasks: create (title, due date, priority, flag), complete, Tasks view, open note | W | BUILT | Tasks live in a note's task group; Tasks view with Today / Upcoming / Flagged / Completed |
| Task assignment, repeat, task reminders | R | NO | Assignment needs accounts; repeat and task reminders not built (note reminders cover it) |
| Templates: gallery, use, save note as template | W | BUILT | Ten original templates + your own |
| Generate template from a description | R | AI | "Describe it" in the gallery, `create_note` |
| Note history: versions, restore, export a version | R | BUILT | Local versions, saved every 10 minutes of editing and on leaving a changed note, 30 per note |
| Trash: restore, delete forever, empty | W | BUILT | |
| Note info: created, updated, source URL, author, location, size, words | R | BUILT | ⇧⌘I / Ctrl+Shift+I |
| Files view (all attachments) | R | BUILT | Sidebar Files |
| Calendar, events, connect Google/Outlook calendar | W | NO | Calendar accounts need a server; reminders and task due dates remain |
| Spaces, shared notebooks, Shared with me, publish, invite | R | NO | No accounts or server: everything stays on this computer. Export a note as HTML/PDF to send it |
| Sync between devices | D | NO | No server. Full backup (.zip) moves the library to another computer |
| Web clipper extension | W | NO | Browser extensions can't be installed from a page. Paste a web page into a note instead |
| Email notes into Evernote | R | NO | Needs a mail server. Paste or drop the email (.eml/.html/.txt) |
| Document scanning with the camera | R | NO | Camera scanning is a phone feature; drop photos or PDFs |
| Home customization (show/hide widgets) | R | BUILT | Pencil button; background images not built |
| Scratch pad | W | BUILT | Home widget, "Make it a note" |
| Recent notes in sidebar | D | BUILT | |
| Dark mode, settings | R | BUILT | Theme, language, default notebook, default font, list preview options |

### Search
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Search box with suggestions | D | BUILT | ⌥⌘F / Ctrl+Alt+F; notes, notebooks, tags and saved searches as you type |
| Quick switcher (Go to) | D | BUILT | ⌘J / Ctrl+Q: notes, notebooks, tags, searches and every built command; anything else becomes "Ask Claude to: …" |
| Search syntax: words, "quoted phrase", -word, notebook:, tag:, -tag:, intitle:, created:/updated: (day-7, 20260101), todo:true/false/*, resource:image/*, source:, sourceurl:, reminderOrder:*, any:, wildcards | W | BUILT | Same operators as Evernote |
| Saved searches | R | BUILT | "Save search" in the result header; shows in Shortcuts / switcher |
| Filter menu (Tags, Located in, Created, Updated) and chips | W | BUILT | |
| Sort (Title, Date updated, Date created), views, preview options, show in groups | W | BUILT | |
| Search text in images and PDFs (OCR) | W | NO | Recognition data in the ENEX file is kept and searched; new images are not OCR'd |
| Search with AI (answer from your notes) | W | AI | Ask Claude panel; `search_notes`, `read_note`; answers link to the source notes |

### AI (Evernote AI)
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Summarize note | W | AI | AI ▾ → Summarize; inserts a summary at the top, revertable |
| Clean up / rewrite / shorten / change tone | W | AI | AI ▾; `set_content` |
| Translate note | R | AI | AI ▾ → Translate to… |
| Continue writing | R | AI | AI ▾; `insert_blocks` |
| Suggest tags, suggest title | W | AI | AI ▾; chips to accept |
| Transcript → meeting notes | R | AI | AI ▾ "Turn into meeting notes" |
| Note from a description / template description | R | AI | "+ New" → From a description; `create_note` |
| Answer questions across notes with links | W | AI | Ask Claude panel |
| Move every note about X into a notebook and tag them | R | AI | `search_notes`, `create_notebook`, `move_notes`, `tag_notes` |
| Turn a meeting note into a checklist of action items | R | AI | `read_note`, `insert_blocks` |
| Find duplicates and merge them | R | AI | `search_notes`, `read_note`, `merge_notes` |
| Retag (merge "todo" and "to-do") | R | AI | `merge_tags` |
| Sort / clean up tags, file untagged notes, set reminders in bulk | R | AI | `tag_notes`, `nest_tag`, `set_reminder` |

### Import and export
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Import .enex (one or several files; file name = notebook) | R | BUILT | Streamed in slices; progress bar; summary with counts. Notebooks, titles, formatting, checklists (both `en-todo` and v10 lists), tables, images, attachments, encrypted text, tags, created/updated, source URL, author, location, reminders, tasks |
| Import .html / .md / .txt files | R | BUILT | Drop on the list; one note per file |
| Export notebook / selected notes as .enex | R | BUILT | ENML with `en-media` hashes, resources base64, tasks, reminders; re-imports here and in Evernote |
| Export note as HTML, Markdown, PDF | R | BUILT | HTML embeds images; Markdown lists attachments; PDF is a page image (keeps Chinese) |
| Print | R | BUILT | Print = PDF download (printing is blocked in artifacts) |
| Full backup and restore (.zip) | R | BUILT | Every note, notebook, tag, attachment, version, setting |

## Keyboard shortcuts (Mac / Windows)

New note ⌘N / Ctrl+N · New notebook ⇧⌘N / Ctrl+Shift+N · Go to ⌘J / Ctrl+Q · Search ⌥⌘F / Ctrl+Alt+F ·
Find in note ⌘F / Ctrl+F · Shortcuts 1–9 ⌘1–9 / Ctrl+1–9 · All notes ⌥⌘1 / Ctrl+Alt+1 · Notebooks ⌥⌘2 /
Ctrl+Alt+2 · Tags ⌥⌘3 / Ctrl+Alt+3 · Checkbox ⇧⌘C / Ctrl+Shift+C · Link ⌘K / Ctrl+K (opens Ask Claude when no
text is selected) · Remove link ⇧⌘K · Copy internal link ⌃⌥⌘C / Ctrl+Alt+L · Highlight ⌃⌘H / Ctrl+Shift+H ·
Strikethrough ⌃⌘K / Ctrl+T · Bullets ⇧⌘U / Ctrl+Shift+B · Numbers ⇧⌘O / Ctrl+Shift+O · Divider ⇧⌘H /
Ctrl+Shift+- · Clear formatting ⇧⌘F / Ctrl+Space · Move note ⌃⌘M / Ctrl+Shift+M · Note info ⇧⌘I / Ctrl+Shift+I ·
Tag ⌃⌘T or ⇧⌘T / Ctrl+Alt+T · Shortcut list ⌘/ / Ctrl+/ · Ask Claude ⌘K (no selection) or ⇧⌘J.

## Ask Claude requests tested (stubbed `sample` returning tool calls; library checked after each)

1. Move every note that mentions tax into a new notebook "2026 taxes" and tag them (`search_notes`, `create_notebook`, `move_notes`, `tag_notes`), then Revert from the chat.
2. Turn this meeting note into a checklist of action items at the top (`read_note`, `insert_blocks`); ⌘Z in the editor undoes it.
3. Find duplicates and merge them (`search_notes`, `merge_notes`).
4. Retag: merge "todo" and "to-do" (`list_library`, `merge_tags`).
5. A question answered with a link to the source note (no change made).
6. Packing list in a new notebook with tags, a table and a reminder (`create_note`).
7. Reminders on every Kyoto note (`set_reminder`).
8. "Acme Corp is now Acme Inc" across notes (`replace_text`).
9. Rename a notebook and stack two notebooks (`rename_notebook`, `set_stack`).
10. Check off two checklist items and add a flagged task (`set_checked`, `add_task`).
11. Nest city tags under a new tag (`create_tag`, `nest_tag`).
12. A failing op next to a working one: the failure is reported, the rest applied.
13. Rewrite a note keeping its attachments, add a shortcut and a saved search (`set_content`, `add_shortcut`, `save_search`).
14. The no-tools JSON plan path, and garbled JSON.
Plus failure handling: not granted, rate limited, refused, prompt too large, session expired, network error, 10-second answer stopped with Stop, Enter while busy (no second send), truncated rewrite (note untouched), Claude unavailable (`claude.use` null), and poisoned output (markup in titles, tags, notebook names and Markdown stays text).
