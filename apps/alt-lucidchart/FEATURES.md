# Lucidchart AI Alt: feature map

Target: Lucidchart (the diagramming editor), single-user use. Lucidchart is not in the local Mobbin library. Sources: Lucid Help Center "Welcome to Lucidchart" (editor layout: header, File/Edit/Select/View/Insert/Arrange/Share/Help menus, shape libraries Standard/Flowchart/Containers/Shapes, right panel, page tabs, zoom), Lucid Community hotkey lists (F1 list as posted by users: V/Esc select, T text, Cmd+D duplicate, Cmd+G / Shift+Cmd+G, Opt+Cmd+] / [ front/back, Cmd+] / [ forward/backward, Cmd+F find, F3 next, Cmd+K link, Opt+Cmd+C/V style, Shift+Cmd+> / < font size, Cmd+arrows align, Shift+Cmd+D download, Shift+Cmd+S copy, F2 edit text, Space/right-drag pan), and the Lucid blog/community tips (Alt-drag duplicate, Shift straight lines, line jumps in the line style menu). No login, no Lucid files downloaded. Where the brief named a shortcut Lucid's public list doesn't show (R, L, Cmd+L, Cmd+Shift+] / [), it is built as the brief says, alongside Lucid's own.

Decision key: **BUILT** = hand-built UI in the same place as Lucidchart. **AI** = reachable by asking Claude (Cmd/Ctrl+K, the Ask Claude button, or command search); the operations are named. **NO** = not possible or not sensible for a single-user artifact, with the reason.

Ask Claude tools: `read_diagram {scope: selection|page|ids|all_pages}` and `apply_ops {ops:[…]}` with these typed operations: `create_shape`, `connect`, `update` (text, type, x, y, dx, dy, w, h, rotation, fill, line, textColor, fontSize, bold, italic, underline, align, valign, font, corner, lineWidth, dashed, opacity, shadow, locked, label, route, startArrow, endArrow, sections, rows, cells, lanes, data, link, container, layer), `delete`, `layout`, `align`, `distribute`, `group`, `ungroup`, `order`, `duplicate`, `add_lane`, `remove_lane`, `move_to_lane`, `graph` (whole flowchart / swimlane process, laid out), `erd`, `class_diagram`, `sequence`, `tree` (org chart / mind map), `mermaid`, `theme`, `find_replace`, `add_page`, `rename_page`, `goto_page`, `page`, `select`, `zoom`. Every request is one undo step; the "Changed on the diagram" list is computed by comparing the document before and after.

## Lucidchart's layout map (and where each part is here)

| Region | Lucidchart | Lucidchart AI Alt |
|---|---|---|
| Launch | Documents home: + New, Recent, Templates, folders, search, Import | Same: `#home` with + New (blank / template / describe it / import), Recent list with thumbnails and ⋯ (open, rename, copy, delete with undo), Templates (10 originals), search, Import, "Bring your Lucidchart diagrams" |
| Header | Logo (to documents), document title, File Edit Select View Insert Arrange Share Help, save status, Present, Share | Home button, title (click to rename), the same eight menus in the same order, "All changes saved", undo/redo, Present, Ask Claude, Export |
| Under header | Properties bar that follows the selection | Same: nothing selected = Select / Text / Line / Rectangle tools, Theme, Grid, Auto layout; shape or line = font, size, B I U, text color, alignment, fill, line color, width, style, line shape, start/end arrows, swap ends, corner rounding, shadow, lock, front/back, ⋯ More |
| Left | Shape library with search, collapsible libraries, "+ Shapes" to add libraries | Same: search, 14 libraries (Standard, Flowchart, Shapes, Containers, UML class / sequence / activity, ERD, BPMN basics, Org chart, Network basics, Mind map, Wireframe basics, Tables), "+ Shapes" picks which show, Image |
| Center | Canvas with page(s), grid, rulers optional | Same: page tiles that grow with the diagram (auto tile), grid, snap, rulers optional, line jumps |
| Right | Dock: shape options, page settings, layers, comments, data, AI | Format, Page settings, Layers, Outline, Shape data, Ask Claude (icon rail on the far right, panel beside it) |
| Bottom | Page tabs + Add page, layers, zoom − % + | Shape library toggle, + Add page, page tabs (double-click to rename, right-click menu), zoom to content, −, %, + |

## Features

Usage: D = daily, W = weekly, R = rarely.

### Documents
| Feature | Use | Decision |
|---|---|---|
| Documents home, recent list, search | D | BUILT |
| New blank document | D | BUILT |
| New from template | W | BUILT (10 original templates: flowchart, swimlane, org chart, ERD, UML class, sequence, network, mind map, wireframe, blank) |
| Rename, make a copy (Shift+Cmd+S), delete (with undo) | W | BUILT |
| Folders, sharing, team spaces, document status, revision history browser | W | NO: single user, no server. Undo history (200 steps) per session only |
| Autosave | D | BUILT (IndexedDB; two windows of the same document merge by item and time) |
| Generate a diagram from a prompt (Lucid AI) | W | BUILT: home "+ New → Describe it and Claude draws it", Ask Claude `graph` / `erd` / `class_diagram` / `sequence` / `tree` |

### Canvas and view
| Feature | Use | Decision |
|---|---|---|
| Pan (Space+drag, right-drag, wheel), zoom (Cmd +/−/0, pinch, Cmd+wheel) | D | BUILT |
| Zoom to content (Shift+Cmd+H), zoom to selection, zoom menu | D | BUILT |
| Page size (Letter, Legal, Tabloid, A4, A3, slide, custom), orientation, background | W | BUILT (Page settings) |
| Auto tile (page grows by whole pages) | W | BUILT |
| Grid, snap to grid, grid size | W | BUILT |
| Alignment guides while moving | D | BUILT |
| Rulers | R | BUILT (View → Rulers) |
| Minimap / navigation mode | R | NO: not built; Outline panel and zoom to content instead |
| Presentation mode | R | BUILT in part: pages as slides (←/→/Esc). Presentation Builder slides from frames NO |
| WebGL toggle, guides, margins | R | NO: not needed |

### Shapes
| Feature | Use | Decision |
|---|---|---|
| Drag a shape from the library, or click it to drop it in view | D | BUILT |
| Search shapes | W | BUILT |
| Standard, Flowchart (all ANSI shapes), basic shapes, block arrows | D | BUILT (vectors drawn from standard notation) |
| Containers (titled), swimlanes horizontal and vertical, pools; contents move with them | W | BUILT (drop into a container to put it inside; lane dividers draggable; add/remove/rename lanes in Format) |
| UML class (compartments), interface, package, note; sequence lifeline, actor, activation, fragment; activity nodes | W | BUILT |
| ERD entity with rows (key, name, type) and a connection point per row | W | BUILT |
| BPMN task, sub-process, events, gateways, data object, pool | R | BUILT (basics) |
| Org chart person card, team | W | BUILT |
| Network basics (server, desktop, laptop, phone, internet, firewall, router, switch, database, user) | R | BUILT |
| Mind map central topic, topic, subtopic | R | BUILT |
| Wireframe basics (browser, phone, button, field, checkbox, radio, dropdown, image, toggle, heading) | R | BUILT |
| Tables (cells, header row, add/remove rows and columns, Tab to next cell) | W | BUILT |
| Images (upload, paste, drag in) | W | BUILT |
| Change shape type | W | BUILT (⋯ More → Change shape) and AI: `update {type}` |
| Hundreds of other Lucid libraries (AWS, Azure, GCP, Cisco, iOS, Salesforce...) | R | NO: their artwork is Lucid's/vendors'. AI can approximate with generic network shapes |
| Custom shape libraries, import shape images | R | NO: not built |

### Lines
| Feature | Use | Decision |
|---|---|---|
| Hover shows connection points; drag from a point or the shape edge to draw a line | D | BUILT |
| Lines stay attached when shapes move (to a point, or to the shape and pick the best side) | D | BUILT |
| Release on empty canvas → quick shape picker → new connected shape | D | BUILT |
| Elbow (default), straight, curved lines; draggable bend segments; straight-line waypoints (drag the mid dot to add, double-click to remove) | D | BUILT |
| Arrowheads at each end incl. UML (open, hollow triangle, diamonds) and ERD crow's feet | D | BUILT (14 kinds) |
| Text on lines (double-click), label position | D | BUILT |
| Line jumps | R | BUILT (per line in the line shape menu, or for the whole page) |
| Line style, width, colour | D | BUILT |
| Swap ends | R | BUILT |
| Line tool (L), Shift for straight lines | W | BUILT |
| Add custom connection points | R | NO: fixed points per shape type (ERD rows included) |

### Text
| Feature | Use | Decision |
|---|---|---|
| Type on a selected shape to replace its text, double-click / F2 / Enter to edit | D | BUILT (IME composition goes straight into the shape) |
| Text wraps and the shape grows to fit | D | BUILT |
| Font, size, bold, italic, underline, colour, horizontal and vertical alignment | D | BUILT (one style per shape) |
| Rich text inside one shape (bold one word, bullets, mixed sizes) | W | NO: not built; one style per shape |
| Copy / paste text style (Opt+Cmd+C / V) | W | BUILT (also for lines and fill) |
| Hyperlinks on shapes (Cmd+K while editing, Cmd-click to open) | R | BUILT |
| Spell check | R | NO: browser spell check only in text boxes |
| Find and replace (Cmd+F, F3), across all pages | W | BUILT |

### Arrange
| Feature | Use | Decision |
|---|---|---|
| Select, Shift/Cmd multi-select, marquee | D | BUILT |
| Select menu: all, all shapes, all lines, all text, containers, same type, same fill, same line colour, inside container, invert | W | BUILT |
| Move, resize, rotate (Shift = constrain / 15°), arrow nudge (Shift = grid step) | D | BUILT |
| Duplicate (Cmd+D), Alt-drag duplicate, copy/cut/paste | D | BUILT |
| Group / ungroup | W | BUILT |
| Lock / unlock | W | BUILT |
| Bring to front / forward / backward / send to back | W | BUILT |
| Align (6), distribute, match size | W | BUILT (Arrange menu, right-click, Cmd+arrows) |
| Auto layout (tidy top-down, left-right, bottom-up, right-left) | W | BUILT (dagre layout in the page; back edges loop round the side) |
| Tab: add the next connected shape | W | BUILT |

### Pages, layers, data
| Feature | Use | Decision |
|---|---|---|
| Multiple pages: add, rename, duplicate, delete (undo), reorder | W | BUILT |
| Layers: add, rename, show/hide, lock, reorder, move selection to a layer | R | BUILT |
| Outline of a page | R | BUILT |
| Shape data (custom fields per shape) | R | BUILT (Shape data panel; comes in from Visio Shape Data and draw.io object data; goes out in CSV, Visio and draw.io) |
| Data linking to Google Sheets / Excel / databases, conditional formatting rules, data graphics | R | NO: no cloud connections. AI: `update {fill}` by rule ("colour every shape whose Status is Done green") using `read_diagram` data |
| Themes / document styles | W | BUILT (7 themes, quick styles) |
| Master pages, page tab colours | R | NO: not built |

### Files
| Feature | Use | Decision |
|---|---|---|
| Import Visio (.vsdx) | W | BUILT: pages, shapes with position/size/rotation/flip, text, fill/line/text styles, master geometry (MoveTo, LineTo, ArcTo, EllipticalArcTo, Rel* rows, Ellipse, PolylineTo), groups, connectors with their glue (dynamic and to connection points), shape data, hyperlinks, layers, embedded PNG/JPEG images; background pages skipped; unknown geometry → rectangle with text |
| Import draw.io (.drawio / .xml, compressed or not), draw.io SVG | W | BUILT: pages, layers, vertices, edges with waypoints and glue, edge labels, groups, swimlane containers, object data |
| Import Lucidchart CSV of shape data | R | BUILT (shapes, lines, pages, containers, custom fields; laid out automatically since the CSV has no positions) |
| Import SVG | R | BUILT: rect/ellipse/circle/line/polyline/polygon/path/text/image become editable shapes; complex SVG or "Use as one picture" → one image |
| Import CSV / Mermaid / outline text → diagram | W | BUILT (Insert → Diagram from text; paste) |
| Export PNG, SVG, PDF (all pages) | W | BUILT |
| Export Visio .vsdx | W | BUILT (see report for how far it was verified) |
| Export draw.io | R | BUILT |
| Export Mermaid, CSV of shape data, JSON backup | R | BUILT |
| Import Gliffy, OmniGraffle, old .vsd | R | NO: Gliffy/OmniGraffle not built; binary .vsd can't be parsed (message says to save as .vsdx) |
| Publish, embed, share links, Confluence/Jira/Google/Slack/Teams integrations | W | NO: no server, no accounts |

### Collaboration
| Feature | Use | Decision |
|---|---|---|
| Real-time co-editing, cursors, comments by others, @mentions, reactions, version history across users | D | NO: single user, no server |

### AI (Lucid AI equivalents)
| Feature | Use | Decision |
|---|---|---|
| Generate a diagram from a description | W | BUILT preset + AI: `graph`, `sequence`, `erd`, `class_diagram`, `tree` |
| Diagram from pasted text, code or SQL schema | W | AI: same ops (preset "Make a diagram from my text, code or SQL…") |
| Explain / summarise a diagram | W | AI: `read_diagram`, answer in chat ("Add as a note" puts it on the page) |
| Clean up layout | W | AI: `layout`; BUILT: Auto layout |
| Restyle / theme | W | AI: `theme`, `update`; BUILT: themes |
| Add labels to lines | R | AI: `update {label}` |
| Find missing branches in a flowchart | R | AI: `read_diagram` + `create_shape` + `connect` |
| Convert list → flowchart, flowchart → swimlanes by actor | R | AI: `graph {lanes}` + `delete` |
| Bulk edits ("make every decision yellow", "rename X to Y everywhere") | W | AI: `update`, `find_replace` |
| Command search that falls through to "Ask Claude to: …" | W | BUILT (same box as the chat) |

## Counts

BUILT 78 (5 in part) · AI 10 (named above, plus most BUILT items are also reachable through `apply_ops`) · NO 21

## What a long-time Lucidchart user would still miss

1. Real-time collaboration, comments by others, sharing and publishing.
2. Rich text inside one shape (mixed bold/size/bullets in one block).
3. The big vendor shape libraries (AWS, Azure, GCP, Cisco, UI kits) and Lucid's own templates.
4. Live data linking (Sheets/Excel) with conditional formatting and data graphics.
5. Presentation Builder, master pages, revision history.
