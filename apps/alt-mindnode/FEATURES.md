# MindNode AI Alt: feature map

Target: **MindNode for Mac** (MindNode Next, current releases, plus MindNode Classic files).
Sources: mindnode.com/features, the MindNode user guide (Create your first mind map, Outlining, Tasks, Themes, Mind Map & Canvas Styling, Stickers/Emojis/Photos, Notes, Connections, Folding, Import & Export, Backup, Print, MCP), the Mac keyboard-shortcut article, six public `.mindnode` documents made by MindNode and the open-source `mindnode-mcp` reader. MindNode itself was not downloaded.

Decision key: **BUILT** = hand-built UI in the same place, with the same name and shortcut. **AI** = reachable by asking Claude (Cmd/Ctrl+K or the Claude tab); the tool operations are named. **NO** = not possible in an artifact, or not built, with the reason.

Usage rank: **D** daily, **W** weekly, **R** rarely.

This app is deliberately *not* the Xmind-style app in `apps/mind-map/`: no topic boxes by default, no sheets, no right-click "Insert" menus, no Xmind shortcut set (Xmind uses Tab/Enter with boxed topics, a format painter, a floating-topic tool). Here nodes are text sitting on tapered, curved branch lines; every main branch has its own colour; the "+" node well beside a node is the primary way to create; the Outline sidebar is on the left and the Inspector on the right, as in MindNode.

## Layout map (MindNode for Mac main window → this app)

| Region | MindNode | MindNode AI Alt |
|---|---|---|
| Top bar, left | traffic lights, sidebar toggle, View switch (Mind Map / Outline), document title | same order: sidebar toggle, Mind Map / Outline segmented switch (Cmd+1 / Cmd+2), editable document title, save state |
| Top bar, right | Undo/Redo, Task, Notes, Media (sticker / emoji / photo), Tags, Connection, Focus, Quick Entry, Export, Share, Inspector toggle | Undo, Redo, Task, Notes, Media, Tags, Connection, Fold, Focus Mode, Quick Entry, Export, More (…), **Ask Claude**, Inspector toggle |
| Left | Outline sidebar (or the document browser) | Outline sidebar editing the same document live; second tab "Documents" (local library, search, new, Bring MindNode data) |
| Centre | infinite canvas, main node in the centre, node well "+" on hover/selection | same; zoom controls bottom-right (Zoom to Fit, −, %, +) |
| Right | Inspector sidebar: Style (node, branch, text), Theme, Layout (mind map layout, branch type, spacing), Canvas | Inspector tabs: Style, Theme, Layout, Tags, Claude |
| Default view on launch | last document, mind map view | last document, mind map view; first launch opens a sample map plus the "Bring your MindNode data" step |

## Feature list

### Creating and editing nodes
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| New child node (Tab) | D | BUILT | Tab; main node children alternate sides by balance |
| New sibling (Return), sibling above (Option+Return) | D | BUILT | Return on a main node adds a child, as in MindNode |
| New main node (Shift+Return, double-click canvas) | W | BUILT | |
| New parent node (Option+Tab) | R | BUILT | |
| Node well "+": click to add a child, drag to place it | D | BUILT | drop preview while dragging; Option-click the well folds |
| Edit title: type on a selected node, double-click, Cmd+Return | D | BUILT | typing (including Chinese IME) on a selected node replaces its text; Option+Return = line break |
| Delete node + children (Backspace), keep children (Option+Backspace) | D | BUILT | |
| Duplicate (Cmd+D), Duplicate single node (Shift+Option+Cmd+D) | W | BUILT | |
| Cut / Copy / Paste nodes (Cmd+X/C/V), Copy selected nodes (Shift+Option+Cmd+C), Paste preserving style | W | BUILT | pasting multi-line indented text builds a branch |
| Copy / Paste style (Option+Cmd+C / V) | R | BUILT | |
| Drag a node onto another to re-parent | D | BUILT | insertion line + ghost preview; undo is one step |
| Drag away to detach into a new main node; Detach (Shift+Cmd+D) | W | BUILT | |
| Option-drag to place a node freely, Reset Position (Option+Cmd+R) | W | BUILT | |
| Reorder: Cmd+Arrow moves above/below/left/right | W | BUILT | |
| Sort children alphabetically / by task (Ctrl+Option+Cmd+A / T) | R | BUILT | Windows: Ctrl+Alt+Shift+A / T |
| Balance children (Option+Cmd+B) | R | BUILT | |
| Text styling: bold, italic, strikethrough, size, text colour | W | BUILT | Inspector › Style; Cmd+B / Cmd+I on selected nodes |
| Change node size to fit content (Option+Cmd+*) | R | NO | nodes always size to content here |
| Multiple selection: Shift/Cmd-click, band select, Cmd+A, Shift+Cmd+A, Option+Cmd+A children, Cmd+R main node, Ctrl+Option+N/P next/previous main | W | BUILT | |
| Arrow-key navigation, Shift+Arrow extends | D | BUILT | |

### Content on nodes
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Notes popover (Shift+Cmd+K), note indicator | W | BUILT | |
| Links: add/edit (Cmd+K, paste a URL in the command bar), open (Option+Cmd+K) | W | BUILT | http(s) and mailto only |
| Link to another node or document (deep links) | R | NO | not built; MindNode's links use its own URL scheme that has no meaning outside MindNode |
| Stickers (250+ designed, tinted to branch colour) | W | BUILT | 32 original line-drawn stickers, tinted to the branch colour; searchable menu |
| Emojis | W | BUILT | emoji picker in the Media menu |
| Photos / images on nodes, Quick Look (Space) | W | BUILT | file picker, paste or drop an image; images are kept inside the document |
| Resize image | R | BUILT | image size in Inspector › Style |
| Image Playground, Remove Background | R | NO | Apple Intelligence only |
| LaTeX equations | R | NO | not built in this version; equation source stays as plain text |
| Visual Tags: create, colour, apply, Tag Highlight Mode | W | BUILT | Tags toolbar menu + Inspector › Tags (highlight, rename, colour, delete) |
| Tasks: add/remove (Shift+Cmd+T), complete (Ctrl+Cmd+T), click the circle | D | BUILT | Windows complete: Ctrl+Alt+T |
| Parent task progress indicator; click it to complete all | D | BUILT | |
| Cross-connections: Cmd+L, Shift-drag, label, arrows, bend by dragging the waypoint, reset (Option+Cmd+L), show start/end node | W | BUILT | |

### Structure and views
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Folding: Option+., Option+Cmd+. (with siblings), Ctrl+Option+. (one level), Unfold All, fold badge with count | D | BUILT | Windows one level: Alt+Shift+. |
| Outline view (Cmd+2) and Outline sidebar, always in sync | D | BUILT | text-editor feel: Return splits, Backspace merges, Tab/Shift+Tab, drag rows, arrows fold/unfold, Cmd+Return selection mode, checkboxes |
| Outline options: content indicators, inline notes/tags, only open tasks | W | BUILT | Inspector › Layout |
| Focus Mode (Shift+Cmd+F) | W | BUILT | dims everything except the selected branches |
| Find, Find & Replace, Find Next/Previous, Use Selection for Find (Cmd+E), Jump to Selection (Cmd+J) | W | BUILT | |
| Zoom in/out/actual size/fit, Center selection (Shift+Cmd+8), pinch and Cmd-scroll | D | BUILT | |
| Quick Entry: type an indented outline, get a map | W | BUILT | toolbar button; global Option+Shift+M when installed and the person allows shortcuts |
| Multiple main nodes on one canvas | W | BUILT | |

### Style, themes and layout
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Organic tapered branches, each main branch its own colour | D | BUILT | |
| Branch type rounded / angular; branch thickness | W | BUILT | Inspector › Layout |
| Layout: horizontal (both/left/right), vertical, compact | W | BUILT | per main node |
| Radial layout | R | NO | not built in this version |
| Spacing narrow / default / wide | R | BUILT | |
| Smart layout that avoids overlaps between mind maps | D | BUILT | toggle in Inspector › Layout |
| Node shapes (line, rounded, pill, none) | W | BUILT | subset; circle, square, cloud, hexagon, octagon, embedded are **NO** (not built) |
| Branch colour, fill, border per node, inherit to children | W | BUILT | |
| Themes, dynamic light/dark, Set as Default Theme, canvas colour | W | BUILT | 8 original themes, each with light and dark palettes |
| Personal themes (create a theme from a document), theme gallery download | R | NO | not built; no gallery access from an artifact |

### Documents, import and export
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Document library, new (Cmd+N), duplicate, rename, delete, search | D | BUILT | local, in this browser profile |
| Folders in the library | R | NO | not built; flat list with search |
| Open `.mindnode` (MindNode Classic package / single file / Take Out Data zip) | W | BUILT | drop the zip or the package contents, file picker, folder picker |
| Save as `.mindnode` | W | BUILT | downloaded as `<name>.mindnode.zip` (a browser can't write a package folder); double-click to unzip |
| Import OPML, FreeMind .mm, Markdown, TextBundle, plain text, TaskPaper, CSV, Xmind, iThoughts | W | BUILT | |
| Export OPML, FreeMind, Markdown, plain text, TaskPaper, CSV, PNG (with or without background), SVG, PDF, JSON backup | W | BUILT | |
| Rich Text / Word import-export | R | NO | not built (plain text and Markdown cover the content) |
| Print (Cmd+P) | R | NO | `window.print()` is blocked in artifacts; export PDF instead |
| iCloud sync, Live Collaboration | W | NO | no server; documents stay on this computer |
| Apple Reminders sync, Things / OmniFocus export, Apple Shortcuts, MCP server | R | NO | OS integrations an artifact can't reach; TaskPaper export covers task managers |
| iPhone, iPad, Watch, Vision Pro apps | R | NO | Mac/desktop window only (works in a browser at phone width) |

### AI (MindNode's own AI is on-device "AI Brainstorming", "Generate Text & Summarize")
| Feature | Rank | Decision | Tool operations |
|---|---|---|---|
| Brainstorm / expand a node | W | BUILT | node context menu, Claude tab; one undo step |
| New mind map from a sentence, an article or a text file | W | BUILT | `sample.json` → new document |
| Summarize a branch (add as note) | W | BUILT | |
| Mind map → article (save as Markdown, or back into a map) | R | BUILT | |
| Mind map → task list | R | AI | `update {task}` + `add {task:"todo"}` |
| Reorganize, merge duplicates | R | AI | `move`, `add`, `delete {keepChildren}`, `update {text}` |
| Translate the whole map | R | AI | `update {text, note}` + `tag {rename}` + `doc {title}` |
| Restyle: "make Marketing purple, main node bold with a rocket" | R | AI | `update {color, fill, textColor, shape, bold, italic, size, emoji, sticker}` |
| Bulk tasks: "mark everything under Design done" | R | AI | `update {task}` on a parent sets its leaves |
| Bulk tagging: "tag all budget items Urgent" | R | AI | `update {addTags/removeTags}`, `tag {color, rename, delete}` |
| Sorting by any rule | R | AI | `sort {by: alpha/task/length/reverse}` |
| Connections in words: "connect Survey to Blog post" | R | AI | `connect`, `disconnect` |
| Layout and theme in words | R | AI | `layout {layout, direction, branches, spacing, thickness}`, `doc {theme, appearance, canvas}` |
| Fold/unfold by rule, select matching nodes | R | AI | `update {folded}`, `select`, `find_nodes` |

Every Claude request is one undo step, the change summary is computed in code by diffing the document before and after (Claude's own claims are never shown as the summary), and "Undo this change" in the chat reverts it.

## Counts

- BUILT: 54 rows
- AI: 10 rows
- NO: 12 rows (plus the six node shapes noted inside the shapes row)

## The five things a long-time MindNode user will still miss

1. iCloud sync and the iPhone/iPad apps (documents live on this computer only).
2. Radial layout and the fancier node shapes (cloud, hexagon, octagon, circle).
3. LaTeX equations, and links between nodes and documents.
4. Apple Reminders sync and Shortcuts automation.
5. MindNode's 250+ designed stickers and personal/gallery themes (we ship 32 original stickers and 8 themes).
