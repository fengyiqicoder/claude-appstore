# Sketch AI Alt: feature map

Target: the Sketch Mac app (vector / UI design). Sources, read 2026-11-28: local Mobbin `web/0192_sketch-web` (318 screens, 89 named flows; the web app is a viewer/inspector, screens 92–107 Inspect/Export, 140–159 canvas and pages), sketch.com/docs/shortcuts/mac (full Mac shortcut list), and the open Sketch file format (`@sketch-hq/sketch-file-format` 6.5.0 JSON schemas: document, meta, user, page, all layer classes and enums).

Migration tier: **B (files)**. `.sketch` files open by drag, File › Open (⌘O) or paste, and save back as `.sketch` (⌘S). The document model inside the app *is* the Sketch JSON, so anything the app does not understand stays in the file untouched.

Decisions: **BUILT** = hand-built UI in the same place, with Sketch's name and shortcut. **AI** = done by asking Claude (⌘K), which applies typed operations to the document (operation names in the notes). **NO** = not possible in an artifact (reason given).

Rank: D = daily, W = weekly, R = rarely.

## Layout map: Sketch Mac window → this app

| Region | Sketch | Sketch AI Alt |
|---|---|---|
| Menu bar | Sketch, File, Edit, Insert, Layer, Text, Arrange, Share, Plugins, View, Window, Help | In-window menu row: File, Edit, Insert, Layer, Text, Arrange, View, Claude, Help (with shortcut labels); document name centred, save state beside it |
| Toolbar (left → right) | Insert ▾, Data, Create Symbol, Forward, Backward, Group, Ungroup, Edit, Rotate, Mask, Scale, Flatten, Union, Subtract, Intersect, Difference, Zoom, View, Preview, Cloud, Export | Insert ▾, Create Symbol, Forward, Backward, Group, Ungroup, Edit, Rotate, Mask, Scale, Flatten, Union, Subtract, Intersect, Difference, Zoom (− % +), Preview, Export, **Ask Claude**. Data and Cloud omitted. Narrow windows move the rightmost tools into "More" |
| Left sidebar | Pages list (top), Layer List (nested, disclosure triangles, type icons, eye/lock on hover), filter at the bottom | Same: Pages with +, Layer List (drag to reorder / re-parent, double-click to rename, eye and lock on hover, mask marker, symbol icons in purple), Filter field at the bottom |
| Canvas | Grey canvas, artboards with their names above the top-left corner, red smart guides, ⌥-hover measurements, rulers, pixel grid at high zoom | Same |
| Right Inspector | Alignment row; X/Y/W/H, lock ratio, rotate, flip; Radius; Resizing; Appearance (opacity, blending, layer style); Style: Fills, Borders, Shadows, Inner Shadows, Blur (each with + and checkboxes); Text section for text; Overrides for symbol instances; Prototyping; Make Exportable at the bottom | Same order. Nothing selected: page info, Layer Styles, Text Styles, Symbols, Export… Artboard tool (A): preset sizes list |
| Right of the Inspector | — (Sketch's assistant/help lives in menus) | Ask Claude panel (⌘K), docked; doubles as the command search |
| Launch | Documents window (new, open, recent) | Welcome window: New Document, Open…, "Bring your Sketch files", Recent Documents |

Shortcuts kept from Sketch (verified on sketch.com/docs/shortcuts/mac; on Windows/Linux ⌘ → Ctrl and ⌃ → Alt): A artboard, R rectangle, O oval, U rounded rectangle, L line, V vector, P pencil, T text, ⇧⌘K image, C / Y insert symbol, Space-drag pan, Z zoom tool, ⌘G / ⇧⌘G, ⌘D, ⌘R rename, ⌘] / ⌘[ and ⌥⌘] / ⌥⌘[ (also ⌥⌘↑/↓), ⇧⌘H hide, ⇧⌘L lock, ⌘↩ edit, ↩ edit points / edit text / enter group, Esc up one level, ⇥ / ⇧⇥ next / previous layer, ⌘-click deep select, ⌥-drag duplicate, ⇧ constrain, ⌥ from centre, arrows nudge (⇧ = 10), ⌘-arrows resize (⇧ = 10), 0–9 opacity (two quick digits = exact %), F / B (and ⇧F / ⇧B) toggle fill / border, ⇧H / ⇧V flip, ⌃⌘R rotate, ⌃⌘M mask, ⌥⌘U / S / I / X booleans, ⌘Y create symbol, ⇧⌘Y detach, ⌥⌘C / ⌥⌘V copy / paste style, ⌘B / ⌘I / ⌘U, ⌥⌘+ / ⌥⌘− font size, ⇧⌘{ / | / } text alignment, ⌃⌘←/→/↑/↓/H/V align, ⇧⌘F resize to fit, ⌘E / ⇧⌘E export, ⌘P preview, ⌘1 fit, ⌘2 selection, ⌘3 centre, ⌘0 100%, ⌘+ / ⌘−, ⌃X / ⌃P pixel grid, ⌃R rulers, ⇧⌘N new page, PgUp / PgDn page, ⌘Z / ⇧⌘Z, ⌘C / ⌘X / ⌘V, ⇧⌘V paste over, ⌘A, ⌥⌘F find layer, ⌘S, ⌘O, ⌘N, ⌘K (Sketch's Command Bar → here Ask Claude + command search). Vector editing: 1 straight, 2 mirrored, 3 disconnected (independent), 4 asymmetric (mirror angle), double-click point toggles straight / mirrored, ⌘-drag handle breaks the mirror, ⇥ next point, Delete removes, click a segment adds a point.

## Features

### Documents and files
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| New document, open, recent documents | D | BUILT | Welcome window; IndexedDB keeps every document on this computer |
| Open .sketch (picker, drag onto the window, paste a file) | D | BUILT | JSZip; pages, artboards, symbols, foreign (library) symbols, shared styles, images, previews, unknown files kept |
| Save as .sketch (⌘S) | D | BUILT | Original JSON objects are written back; unknown layers/keys and files survive. If the viewer refuses the `.sketch` extension it saves `Name.sketch.zip` and says to remove `.zip` |
| Autosave, "Edited" state | D | BUILT | 0.7 s after each change; two windows on one document merge per page by id and time |
| "Open with" from Finder, versions browser, Sketch Cloud workspaces, share links, collaboration, comments | W | NO | No file association or server for an artifact |
| Document settings (colour profile, etc.) | R | NO* | Values are kept in the file, not editable |
| Rename document | W | BUILT | Title in the menu row |
| Remove / duplicate documents | W | BUILT | Welcome window ⋯ menu, with Undo |

### Pages
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Pages list, switch, add (⇧⌘N), rename (double-click), duplicate, delete, reorder by drag | D | BUILT | |
| Symbols page | W | BUILT | Created on first Create Symbol |
| Page per-page zoom and scroll | D | BUILT | Remembered per page in this session |

### Selection, moving, transforming
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Click / ⇧-click / marquee select; ⌘-click and ⌘-marquee deep select | D | BUILT | Groups select as a unit; double-click or ↩ enters, Esc leaves |
| Select All (⌘A), Tab / ⇧Tab | D | BUILT | |
| Move by drag, ⇧ axis lock, ⌥-drag duplicate, Space keeps the parent | D | BUILT | Whole-pixel moves; layers follow the artboard they are dropped into |
| Smart guides / snapping to siblings, artboard edges and centres, ruler guides | D | BUILT | Red guides; ⌃ while dragging (Mac) skips snapping |
| ⌥-hover distance measurements | D | BUILT | To the hovered layer or the parent artboard |
| Resize with 8 handles, ⇧ keep ratio, ⌥ from centre, lock ratio | D | BUILT | Rotated layers resize in their own axes; groups resize children by their Resizing constraints |
| Rotate (⌘-drag corner, Rotate tool, field), ⇧ 15° steps | D | BUILT | Sketch's counter-clockwise convention |
| Flip horizontal / vertical | W | BUILT | |
| Nudge (arrows / ⇧), resize (⌘ arrows) | D | BUILT | |
| X / Y / W / H / rotation fields with maths (`+10`, `*2`), ↑/↓ steps, scrub the label | D | BUILT | X/Y relative to the artboard, as in Sketch |
| Scale… (K) with "scale styles" | W | BUILT | |
| Resizing constraints (pin edges, fix width / height) | W | BUILT | Stored as Sketch's `resizingConstraint` bitmask; used for groups and symbol instances |
| Smart Layout / stacks, auto-pin | W | NO* | Stack settings in files are kept; no stack engine. Claude can re-lay a group with `update` x/y |
| Distribute spacing handles, smart distribute | W | AI | `distribute`, `move` |

### Layers
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Layer List: nested tree, type icons, expand / collapse, filter | D | BUILT | |
| Drag to reorder / re-parent in the list | D | BUILT | Keeps the layer where it is on the canvas |
| Rename (⌘R, double-click), hide (⇧⌘H, eye), lock (⇧⌘L, lock) | D | BUILT | Locked layers can't be picked on the canvas, as in Sketch |
| Group / Ungroup | D | BUILT | Group frames hug their children |
| Forward / Backward / Front / Back | D | BUILT | |
| Align (6) and distribute (2) | D | BUILT | Single layer aligns to its artboard / group |
| Copy / Cut / Paste / Paste Over / Duplicate (smart repeat offset) | D | BUILT | Between documents and windows through the clipboard; brings symbol masters and images along |
| Copy / paste style | W | BUILT | |
| Resize to fit content (⇧⌘F) | W | BUILT | Artboards, groups, text |
| Find layer (⌥⌘F) | W | BUILT | Focuses the Layer List filter |
| Select matching layers, select layers by type | R | AI | `select` with `where` |
| Rename many layers / tidy layer names | W | AI | Quick action "Tidy & rename layers" (`update` name, `group`) |

### Artboards
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Artboard tool (A): drag to draw, preset sizes in the Inspector | D | BUILT | 26 presets (Apple, Android, web, social, paper); drawing around loose layers captures them |
| Artboard names above the artboard; click to select, drag to move, double-click to rename | D | BUILT | |
| Background colour, include in export, adjust content on resize | W | BUILT | |
| Artboard clips its content | D | BUILT | |
| Layout grids, column grids | W | NO* | Kept in the file; not drawn |
| Rulers (⌃R) and guides | W | BUILT | Click a ruler to add a guide, drag to move, drag back onto the ruler to remove; stored in the artboard's ruler data |
| Pixel grid at 800%+ (⌃X / ⌃P) | W | BUILT | |

### Shapes and vector editing
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Rectangle, rounded rectangle, oval, line, arrow, triangle, star, polygon | D | BUILT | Written as Sketch's own classes (rectangle, oval, shapePath, triangle, star, polygon) |
| Corner radius (all / independent corners), star/polygon point count | D | BUILT | |
| Vector tool (V): click for corners, drag for curves, click the first point to close | D | BUILT | |
| Pencil (P) | W | BUILT | Simplified to smooth curves |
| Edit points (↩ / double-click): move points and handles, add (click a segment), delete, straight / mirrored / disconnected / asymmetric, per-point corner radius, open / close path | D | BUILT | Frame refits to the curve like Sketch |
| Boolean ops: Union, Subtract, Intersect, Difference | W | BUILT | Non-destructive combined shapes (`shapeGroup`); outline computed with paper.js path booleans, so fills and borders follow the real outline |
| Flatten | W | BUILT | One contour → shapePath; several → combined shape of contours |
| Masks (⌃⌘M), mask chains, break mask chain | W | BUILT | Bottom layer becomes the mask, as in Sketch |
| Line markers (arrow heads, dots, squares) | W | BUILT* | Drawn on open paths; editable only by asking Claude (`update`) |
| Scissors, Rotate Copies, Transform (perspective), Reverse Order | R | AI | `add` path / `duplicate` + rotation; perspective not available |
| Convert text to outlines | R | NO* | Needs font files; Claude can redraw text as `path` |

### Style
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Fills: solid, linear, radial gradient, several fills, opacity, enable checkbox | D | BUILT | Colour popover: saturation/brightness square, hue, alpha, hex, document colours; gradient stop bar (click to add, drag, Delete to remove), flip, rotate 90° |
| Angular gradient | R | BUILT* | Exact in PNG/PDF; approximated as linear in the canvas view and SVG |
| Image (pattern) fills | W | BUILT* | Rendered (fill / fit / stretch / tile approximated); choosing a new image for a fill is not built |
| Noise fills | R | NO* | Kept, not drawn |
| Borders: position inside / centre / outside, thickness, colour / gradient, dashes | D | BUILT | |
| Shadows and inner shadows (x, y, blur, spread, colour), several | D | BUILT | |
| Gaussian blur | W | BUILT | Motion / zoom / background blur kept and selectable, previewed as none / Gaussian |
| Opacity (slider, field, 0–9 keys), blending modes | D | BUILT | |
| Toggle fill (F) / border (B) | D | BUILT | |
| Shared layer styles: apply, create, update, reset, detach, rename, delete | W | BUILT | `sharedStyleID` links and document `layerStyles` |
| Colour variables (swatches) | W | NO* | Kept in the file; colours resolve to their stored values. Document colours appear in every colour popover |
| Tints, colour adjust | R | NO* | Kept, not drawn |

### Text
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Text tool (T): click for auto width, drag for fixed width | D | BUILT | |
| Edit text in place (double-click / ↩), Chinese IME | D | BUILT | Edits keep the existing style runs |
| Font family (system + 48 Google Fonts), weight & italic, size, colour | D | BUILT | Files' PostScript names map to families and weights |
| Mixed styles in one text layer (attributed strings) | D | BUILT | Rendered from the runs; while editing, Bold / Italic / Underline / Inspector changes apply to the selected characters |
| Alignment, vertical alignment, character / line / paragraph spacing | D | BUILT | |
| Auto width / auto height / fixed size | D | BUILT | |
| Underline, strikethrough, uppercase / lowercase | W | BUILT | |
| Shared text styles: create, apply, update, reset | W | BUILT | `layerTextStyles` |
| Text on a path, OpenType features, lists | R | NO* | Kept in the file; Claude can add bullets as text |
| Spell check, find & replace text | W | AI | `replace_text` |

### Symbols
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Create Symbol (⌘Y) with name and "send to Symbols page" | D | BUILT | |
| Instances render from their masters (local and library/foreign masters) | D | BUILT | Nested symbols, symbol swap overrides, size changes laid out by Resizing constraints |
| Text overrides in the Inspector; nested symbol swaps | D | BUILT | |
| Image / style / colour overrides | W | NO* | Kept in the file, not applied |
| Edit master (double-click instance) and "Return to Instance" | D | BUILT | Editing the master updates every instance |
| Detach (⇧⌘Y), Reset overrides, Replace symbol | W | BUILT | |
| Insert symbol (Insert ▾ › Symbols, C / Y) | D | BUILT | |
| Libraries (linking, updates) | W | NO | No access to other files; foreign symbols in a file still render |
| Turn repeated layers into symbol instances | R | AI | Quick action "Make a symbol" (`create_symbol`, `insert_symbol`, `delete`) |

### Images
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Insert image (⇧⌘K, drop, paste) | D | BUILT | Re-encoded through a canvas to PNG before use; stored as `images/<sha1>.png` |
| Crop / replace image, colour adjust, reduce size | W | NO* | Mask with a shape instead; replace = delete + insert |
| Bitmap editing (magic wand, vectorise) | R | NO | Needs pixel tools |

### Prototyping
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Link a layer to an artboard / Back | W | BUILT | Inspector › Prototyping; stored as Sketch flow connections |
| Preview (⌘P): click hotspots, Back, ← / → | W | BUILT | |
| Transitions, overlays, scroll / fixed areas, start points | R | NO* | Values kept; plays without animation |

### Export and code
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Make Exportable: sizes (0.5x–4x, 512w, 512h), suffix, PNG / JPG / WEBP / SVG / PDF | D | BUILT | Stored in the layer's export options |
| Export selection (⌘E), Export… all (⇧⌘E), several files as .zip | D | BUILT | |
| Export artboards to PDF | W | BUILT* | PDF pages are high-resolution images (text not selectable) |
| Slices | W | NO* | Slice layers in files are kept, not exported on their own; use Make Exportable |
| Copy CSS attributes, Copy SVG code | W | BUILT | Context menu, Edit menu, Inspector |
| Export code: CSS / HTML (local), SwiftUI / React (Claude) | W | BUILT | |
| Design tokens export | R | AI | Ask Claude to list colours/text styles; nothing to download |

### View
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Zoom in/out/100%/fit/selection/centre, ⌘-scroll / pinch, Z tool (click, ⌥-click, drag) | D | BUILT | |
| Pan with Space-drag, scroll, middle button | D | BUILT | |
| Show / hide Layer List and Inspector | W | BUILT | Narrow windows show them as drawers |
| Dark appearance | W | BUILT | View › Dark Appearance or the system setting |
| Minimap, presentation mode, layout grid toggle | R | NO | Not built |

### Claude (new)
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Ask Claude: change the document in plain words | D | BUILT | ⌘K or the toolbar; tools `read_document` + `apply_ops`; one undo step per request, "Changed: …" summary computed from a before/after diff, Undo in the chat |
| Command search in the same box | D | BUILT | Typing lists matching commands with shortcuts; anything else becomes "Ask Claude to: …" |
| Design a screen from a description | W | BUILT | New artboard of the chosen size, named layers in groups |
| Variations of an artboard | W | BUILT | `duplicate` + `update` |
| Tidy & rename layers | W | BUILT | |
| Make a symbol from the selection | W | BUILT | |
| Restyle to a palette | W | BUILT | `recolor`, `update` |
| Fill with realistic data (Sketch's "Data") | W | BUILT | `update` text, `set_override` |
| Critique with one-click fixes | W | BUILT | Each Fix / Fix all is an undo step |
| Icons, illustrations, charts, tables, logos | W | AI | `add` path / rect / text, `group` |
| Bulk edits by rule ("every heading 24 pt Inter Bold") | W | AI | `update` with `where` |
| Build a multi-page flow from an outline | R | AI | `add_page`, `add`, `link` |
| Layer / text styles from existing layers | R | AI | `create_layer_style`, `create_text_style`, `apply_style` |

\* partly covered, see notes.

## How Ask Claude works

Two page functions go to Claude through `sample` tools:

- `read_document({page?, ids?})`: pages, symbols (with their overridable texts), shared style names, the selection, and the compact layer tree (id, type, name, frame, fill/border/shadow/radius, text attributes, symbol and overrides, children).
- `apply_ops({ops})`: a batch of typed operations — `add` (layer specs incl. groups, artboards, text, lines, SVG-path vectors, symbol instances; `key` lets later ops refer to new layers as `$key`), `update` (by ids or a `where` rule), `delete`, `duplicate`, `move`, `reorder`, `reparent`, `group`, `ungroup`, `align`, `distribute`, `boolean`, `flatten`, `mask`, `create_symbol`, `detach`, `insert_symbol`, `set_override`, `create_layer_style`, `create_text_style`, `apply_style`, `replace_text`, `recolor`, `add_page`, `rename_page`, `delete_page`, `goto_page`, `export_options`, `select`, `zoom_to`.

Every value is coerced by type (colours, numbers, fonts, ids, path data) before it touches the document. Each operation is atomic (a failed one is rolled back) and is read back from the document before `ok` is reported; the chat shows what changed (from a diff of the document before and after), what failed ("Not done"), or "No changes were made". Where a view can't run tools, the same operations come back as one JSON answer and go through the same code.

## Counts

BUILT 90 · AI 11 · NO 16 (of 117 rows; rows marked * are partly built and counted under their main decision).

## What a long-time Sketch user will still miss

1. Libraries and Sketch Cloud: shared libraries, workspaces, collaboration, comments, version history.
2. Smart Layout / stacks, layout grids, colour variables as live tokens, and image/style overrides on symbols (all kept in the file, not editable).
3. Plugins and the Data menu's data sources (Claude's "Fill with realistic data" stands in).
4. Prototyping beyond simple links: transitions, overlays, fixed areas.
5. Bitmap tools and text on a path / OpenType features; PDF export is image-based.
