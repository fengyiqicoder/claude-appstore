# Xmind AI Alt: feature map against Xmind (desktop, 2024-2026)

Target: the current Xmind desktop app (Mac and Windows). Sources: the official user guide at xmind.com/user-guide (99 pages), its shortcut reference image and menu screenshots, and the open .xmind JSON schema. Xmind was not downloaded or installed. Mobbin has no Xmind entry.

Usage rank: **D** = daily, **W** = weekly, **R** = rarely.
Decision: **BUILT** = hand-built UI in the same place and with the same name and shortcut as Xmind. **AI** = done by Ask Claude (Cmd/Ctrl+K or the Ask Claude button) through the `apply_operations` tool; the operation names are given. **NO** = not possible in an artifact (reason given).

Ask Claude tools: `apply_operations` (typed batch: `add_topic`, `add_floating_topic`, `update_topic`, `update_topics`, `set_where`, `rename_topics`, `move_topic`, `move_topics`, `sort_children`, `delete_topic`, `delete_topics`, `add_relationship`, `delete_relationships`, `add_boundary`, `add_summary`, `set_map`, `select`), `read_map`, `find_topics`. One request = one undo step. The change summary is computed by diffing the map before and after, never taken from Claude's words; the chat bubble has Revert.

## Layout map

| Region | Xmind | Here |
|---|---|---|
| Top left | Traffic lights, Home button, file title (rename), "Edited" state | Home button, File / Edit / Insert / Tools / View / Help menus (the web page has no system menu bar, so Xmind's macOS menus sit here, same items and order), file title (rename), Saved state, Undo / Redo |
| Top centre | Topic · Subtopic · Relationship · Summary · Boundary · Marker · Insert ▾ | Same seven buttons, same order, icon over label |
| Top right | ZEN · Pitch · Format (newer builds add Share, Gantt, Xmind Agent) | ZEN · Pitch · Format · Ask Claude (Ask Claude takes the place of Xmind's AI button) |
| Right | Format panel with tabs Style · Pitch · Map | Same panel and tabs; Ask Claude and the marker/sticker panel open in the same column |
| Centre | Canvas | Canvas (dot grid, pan, pinch / Cmd+scroll zoom) |
| Bottom left | Sheet tabs with ▾ menu (Rename, Duplicate, Delete, Save Sheet As…) and + | Same |
| Bottom right | Topics: selected / total, zoom − 100% + , Outliner / Mindmap switch | Same, plus Fit Map |
| Launch | Window with Recents · Templates · (Library) · Create with AI, Open Local File, ☑ Show on Startup | Same window (Recents · Templates · Create with AI), Open Local File, Show on Startup, plus a skippable "Bring your Xmind files" step |

Two deliberate differences, both stated in Help › Keyboard Shortcuts: Cmd/Ctrl+K opens Ask Claude and command search (the spec for every app), so Insert › Link › Webpage moves from Cmd+K to **Shift+Cmd+K**; and the menus live in the window instead of the system menu bar.

## Features

### Topics and editing
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Subtopic (Tab) | D | BUILT | toolbar, Insert menu, Tab |
| Topic After (Enter) / Topic Before (Shift+Enter) | D | BUILT | |
| Parent Topic (Cmd/Ctrl+Enter) | W | BUILT | |
| Edit text: Space, F2, double-click, start typing on a selected topic | D | BUILT | selected topic keeps focus on a hidden textarea so Chinese IME lands in it |
| New line inside a topic (Shift+Enter while editing) | W | BUILT | |
| Delete / Delete Single Topic (Cmd/Ctrl+Backspace keeps children) | D | BUILT | |
| Cut / Copy / Paste / Duplicate (Cmd+D) | D | BUILT | paste outline text, images, files |
| Arrow-key navigation, Cmd+A, Cmd/Ctrl+click, Shift+drag box select | D | BUILT | |
| Move up / down (Alt+↑/↓) | W | BUILT | |
| Drag a topic to reparent / reorder, drop indicator; drag to empty space = floating | D | BUILT | |
| Floating topic (double-click canvas) | W | BUILT | |
| Callout | R | BUILT | Insert › Callout (Alt+Enter; Xmind has no default key) |
| Fold / unfold (Cmd+/), fold all sub-branches (Alt+Cmd+/) | D | BUILT | |
| Go to Central Topic (Cmd+R) | W | BUILT | |
| Clear text | R | AI | `update_topics` title "" |
| Indent / Outdent (Edit menu) | W | BUILT | |
| Smart guideline, branch free positioning | R | NO | free positioning of attached topics not modelled; floating topics move freely |
| Undo / Redo (Cmd+Z / Shift+Cmd+Z) | D | BUILT | toolbar buttons too |

### Structure and look
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Structures: Mind Map, Logic Chart (right/left), Brace Map, Org Chart (down/up), Tree Chart, Tree Table, Matrix (row/column), Timeline (horizontal/vertical), Fishbone (right/left) | W | BUILT | Map tab › Skeleton |
| Structure per branch (mixed structures) | W | BUILT | Style tab › Structure |
| Color Theme (12 themes) | W | BUILT | Map tab |
| Background color, Colored Branch, Branch line style, Compact Map, Auto Balance Map | W | BUILT | Map tab |
| Custom themes, Global font, CJK font, Justify topic alignment | R | AI / NO | colours and background via `set_map`; custom fonts NO (only system and Google fonts can load, Xmind's fonts are proprietary) |
| Topic shape, fill, border/branch colour, text colour, size, B / I / S | D | BUILT | Style tab; `update_topics` for bulk |
| Quick Style: Very Important · Important · Cross Out · Default | W | BUILT | |
| Copy / Paste / Reset Style (Alt+Cmd+C / V / 0) | W | BUILT | |
| Numbering (1., a., A., i., I., 1.1) | W | BUILT | Style tab |
| Branch line pattern / end arrow / width per branch | R | AI | colour per branch via `update_topics`; dash patterns NO in the model |
| Topic length (fixed width) | R | NO | wraps automatically |

### Enriching a topic
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Marker (priority 1-7 with Cmd/Ctrl+1…7, task progress, flags, stars, people, arrows, symbols, months, weekdays) | D | BUILT | original drawings, Xmind marker ids kept in .xmind |
| Sticker | W | BUILT | emoji stickers; Xmind's 500 illustrations are artwork we can't copy (NO for those) |
| Note (Shift+Cmd+N) | D | BUILT | |
| Label (Shift+Cmd+L) | W | BUILT | |
| Link › Webpage (Shift+Cmd+K here) / Link › Topic | W | BUILT | |
| Link › Local File / Folder, Attachment | R | NO | a web page can't open local paths; attachments in .xmind files are kept and saved back |
| To-Do checkbox | W | BUILT | Insert › To-Do |
| Task (dates, assignee, progress), Gantt chart | R | AI / NO | dates and assignee as labels via `update_topics`; Gantt view NO (not built) |
| Local Image (Shift+Cmd+I), paste/drop image | W | BUILT | |
| Equation (LaTeX) | R | BUILT | Insert › Equation, MathJax renders it onto the topic as an image; the LaTeX source stays editable here, Xmind sees an image |
| Audio note | R | NO | voice dictation into notes only where the browser supports it |
| Relationship (Shift+Cmd+R) with label | W | BUILT | |
| Boundary (Shift+Cmd+B) | W | BUILT | |
| Summary | W | BUILT | Cmd+] |
| Zone (group floating topics) | R | BUILT | Tools menu |

### Views and navigation
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Outliner (status bar switch, Enter / Tab / Shift+Tab) | W | BUILT | |
| ZEN Mode (Alt+Cmd+F) | W | BUILT | |
| Pitch Mode (Alt+Cmd+P): slides from the map, Space/→/←, Shift+→ skip branch, Shift+← parent, A animation, Esc/Q exit | W | BUILT | Pitch tab: delivery, topic as a slide, theme, aspect ratio, animation |
| Presenter view, Pitch video | R | NO | no second window / video recording |
| Zoom in / out / Actual Size (Cmd+= / − / 0), Fit Map | D | BUILT | |
| Show Branch Only (Cmd+;) | W | BUILT | |
| Find & Replace (Cmd+F) | W | BUILT | |
| Topic filtering by marker / label | R | AI | `find_topics`, `select` |
| Topic count (selected / total, words, characters) | W | BUILT | click the count |
| Sheets: add, rename, duplicate, delete, New Sheet From Topic, Save Sheet As | W | BUILT | dragging tabs to reorder is not built |
| Navigation panel (topic tree, notes, markers & labels) | R | AI | outliner covers the tree; "list all notes" via Ask Claude answer |
| Map Shot (Shift+Cmd+P) | R | BUILT | PNG of the map |

### Files
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Open .xmind (drag, file picker, paste) and Save back (Cmd+S) | D | BUILT | unknown fields kept, clean round trip. Finder "Open with" is NO: the artifact runtime has no file-association hook |
| Save As (Shift+Cmd+S) | W | BUILT | |
| Recents, templates on launch, Show on Startup | D | BUILT | |
| Import: Markdown, OPML, Word (.docx), FreeMind .mm, TextBundle-style text | W | BUILT | |
| Import: MindManager, EdrawMind, Lighten | R | NO | closed formats |
| Export: PNG, SVG, PDF, Markdown, Word, Excel, OPML, TextBundle, FreeMind, text | W | BUILT | |
| Export: PowerPoint (Pitch), JPEG | R | NO | PDF and PNG instead |
| Version history (File Cache) | R | BUILT | File › Version History |
| Print (Cmd+P) | R | BUILT | saves a PDF (window.print is blocked) |
| Set password, merge Xmind files | R | NO / AI | password encryption NO; merge: open both, copy branches |
| Share links, Xmind Gallery, collaboration, comments, team spaces, SSO, cloud sync, account | R | NO | no server or accounts in an artifact |
| Quick Entry, Web Clipper, MCP server, ChatGPT plugin | R | NO | system-level integrations |

### Xmind AI equivalents
| Xmind AI feature | Rank | Decision | Notes |
|---|---|---|---|
| Create with AI (from idea, text, file) | W | BUILT | Home › Create with AI, File menu |
| Grow Ideas, AI Work Breakdown, Brainstorm | W | BUILT | Ask Claude panel buttons and right-click |
| Explain / Quick Explain (add to note) | W | BUILT | |
| Summarize branch (add to note / as subtopic) | W | BUILT | |
| Map → article, to-do list, executive summary, slide outline | W | BUILT | |
| Reorganize, Map Refine, Translate | W | BUILT | Ask Claude chips, executed with `move_topics`, `rename_topics`, `add_topic` |
| Xmind Agent (do anything on the map in plain words) | W | AI | full `apply_operations` set |
| Image to Mind Map, Draw to Map, Record to Map, Make Image, Remove Background, Pitch Video | R | NO | no image input or generation wired in this version |

### Long-tail examples done by Ask Claude (tested with a stubbed `sample`)
"make every main topic blue" (`set_where`), "move X under Y" (`move_topic`), "rename …" (`rename_topics`), "sort these alphabetically" (`sort_children`), "delete this but keep its children" (`delete_topic` keep_children), "link A and B, box this group and add a summary" (`add_relationship`, `add_boundary`, `add_summary`), "switch to a timeline with the ocean theme" (`set_map`), "add a floating topic for every topic containing …" (`add_floating_topic`, `set_where` text_contains), "tag all risks with a red flag" (`update_topics` add_markers), "write me an article from this map" (text answer, Save .md).

## Counts

| | BUILT | AI | NO |
|---|---|---|---|
| Rows above (split rows such as "AI / NO" counted by their first decision) | 58 | 7 | 11 |

The five things a long-time Xmind user would still miss most: Gantt chart / Task view; the illustration library and custom marker packs; Presenter View and PowerPoint export from Pitch; share links and real-time collaboration; local file / folder links and audio notes.
