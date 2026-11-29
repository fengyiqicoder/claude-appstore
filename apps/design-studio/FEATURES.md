# Canva AI Alt: feature map

Target: the Canva editor (web / desktop). Source: local Mobbin library `web/0247_canva-web` (964 screens, 268 named flows) and `ios/0647_canva-ios`, read 2026-11-28. Screens studied closely: Home (13, 614-616), Create a design and Custom size (14, 608-610), editor with Design / Elements / Text / Uploads panels (322-324, 341-342, 367-368, 401-403), shapes (524-530), text toolbar (115), colour panel (329-330), crop (334-336), context menu with Layer submenu (66-67), Download panel (311-317), Resize (119-127), Ask Canva (40-42).

Migration tier: **New data only**. Canva designs cannot be exported in an editable form, so nothing is imported. Starting fresh is made fast instead: size presets, 14 original starter templates, "describe it and Claude drafts it", and the person's own photos and logos by upload, drag or paste.

Decisions: **BUILT** = hand-built UI in the same place and with the same name and shortcut as Canva. **AI** = done by asking Claude (Cmd/Ctrl+K), which applies typed operations to the design. **NO** = not possible inside an artifact.

## Layout map: Canva → this app

| Region | Canva | Canva AI Alt |
|---|---|---|
| Home, left | Create, Home, Projects, Templates, Brand, Apps | Create, Home, Projects, Templates, Open file |
| Home, centre | "What will you design today?", search, design-type circles, Recent designs, Templates for you | Same heading, a "describe your idea" box (Claude drafts), design-type circles + Custom size, Recent designs, Start from a template |
| Create a design dialog | Categories on the left (For you, Presentations, Social media, Print…, Custom size), presets on the right | Same: For you, Social media, Presentations, Print, Screens & web, Custom size (px / in / mm / cm, 40-8000 px) |
| Editor top bar, left | Home, File, Resize, Editing, Undo, Redo, save cloud | Home, File, Resize, Undo, Redo, save state |
| Editor top bar, right | Title, avatars, Analytics, Comments, Present, Share | Title, Ask Claude, Present, Download, Share |
| Left object rail | Canva AI, Templates(Design), Elements, Text, Brand, Uploads, Tools(Draw), Projects, Apps | Design, Elements, Text, Brand, Uploads, Draw, Projects |
| Object panel | Search + content of the chosen tab | Same; the Position panel (Arrange / Layers) also opens here, as in Canva |
| Above the canvas | Contextual toolbar for the selection: font, size − / +, colour, B I U S, aA, alignment, list, spacing, Effects, Animate, Position, transparency, copy style, lock | Same order: font, size − / +, colour, B I U S, aA, alignment, spacing, Magic Write, Flip, Group, Effects, Position, Transparency, Copy style, Lock. Shapes: fill, border style, corner rounding. Lines: colour, style, ends. Images: Replace, Crop, Adjust, corner rounding, Flip. Nothing selected: Background colour |
| On the selection | Floating bar: Ask Canva, lock, duplicate, delete, more (…) | Floating bar: Ask Claude, lock, duplicate, delete, more (…) |
| Right-click | Copy, Copy style, Paste, Duplicate, Delete, Layer ›, Align to page ›, Comment, Lock, Link, Alternative text, Magic Write | Copy, Copy style, Paste style, Paste, Duplicate, Delete, layer order, Show layers, Align, Group / Ungroup, Lock, Magic Write, Ask Claude |
| Canvas | Page centred, rotate handle below, 8 handles, pink snap guides | Same |
| Bottom | Page thumbnails strip with +, then Notes, Timer, zoom slider, %, Pages n/m, grid view, full screen, help | Page thumbnails strip with +, then Notes, zoom slider, %, Pages n/m, grid view, full screen, help (shortcuts) |
| Right | Ask Canva / comments panel | Ask Claude panel |

Shortcuts kept from Canva: T text, R rectangle, L line, C circle, D draw, / command search, ⌘K assistant, ⌘Z / ⇧⌘Z, ⌘C / ⌘X / ⌘V, ⌘D, ⌥-drag duplicate, ⌘A, ⌘G / ⇧⌘G, ⌥⇧L lock, ⌘] / ⌘[ / ⌥⌘] / ⌥⌘[ layer order, ⌥1 layers, arrows 1 px, ⇧arrows 10 px, ⇧-drag constrain, ⌘B / ⌘I / ⌘U, ⇧⌘K uppercase, ⇧⌘L / C / R text alignment, ⇧⌘> / < font size, ⌥⌘C / ⌥⌘V copy and paste style, ⌘↵ add page, ⌘F find and replace, ⌘+ / ⌘− / ⌘0 / ⌥⌘0 zoom, Space-drag pan, ↵ edit text, Esc deselect, Tab next element, Delete.

## Features

Rank: D = daily, W = weekly, R = rarely.

### Home and files
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Create a design from a size preset | D | BUILT | 25 presets: social, presentation, print, screens |
| Custom size (px, in, mm, cm) | W | BUILT | 40-8000 px, same error text as Canva |
| Recent designs, open, rename, make a copy, trash | D | BUILT | Trash has Undo; stored on this computer |
| Start from a template | D | BUILT | 14 original templates that adapt to the page size |
| Search designs, folders, starred, shared with you | W | NO | No account or server; Projects lists local designs |
| Design from a description | W | BUILT | Home box and Design panel; result is editable elements |
| Autosave, save state in the top bar | D | BUILT | IndexedDB, merges by page when two windows edit the same design |
| Save / open a design file | W | BUILT | `.json` with the design and its images (this app's own format) |
| Import Canva designs, PSD, PDF, PPTX | R | NO | Canva has no editable export; binary parsers are out of scope |
| Version history | R | AI* | Undo history for the session (120 steps); no stored versions |

### Editing basics
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Select, multi-select (Shift), marquee, select all, Tab | D | BUILT | |
| Move, resize (8 handles), rotate, with snapping guides | D | BUILT | Snaps to page edges / centre and other elements; Shift constrains |
| Nudge with arrows | D | BUILT | |
| Undo / redo | D | BUILT | Buttons and shortcuts |
| Copy, cut, paste, duplicate, Alt-drag duplicate | D | BUILT | Paste also takes images and plain text from other apps |
| Delete | D | BUILT | |
| Group / ungroup, double-click into a group | D | BUILT | One level, like Canva |
| Lock / unlock | W | BUILT | |
| Layer order, Layers panel with drag reorder | D | BUILT | |
| Align to page / to each other, space evenly | D | BUILT | Position panel and right-click |
| Exact X / Y / W / H / rotation | W | BUILT | Position › Advanced |
| Transparency | D | BUILT | |
| Copy style / paste style | W | BUILT | |
| Flip horizontal / vertical | W | BUILT | |
| Shadow (Effects) | W | BUILT | Offset, blur, strength, colour, any element |
| Zoom, fit, pan | D | BUILT | Slider, menu, ⌘-wheel, Space-drag |
| Rulers and manual guides, margins, bleed | R | AI | `add` thin line elements as guides; no ruler UI |
| Find and replace text | W | BUILT | |
| Command search | W | BUILT | `/`; anything not found becomes "Ask Claude to: …" |

### Text
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Add a text box, heading, subheading, body | D | BUILT | T shortcut |
| Edit text in place | D | BUILT | Double-click or ↵; Chinese IME safe |
| Font family (Google Fonts), search fonts | D | BUILT | 43 families incl. 4 Chinese |
| Size, colour, bold, italic, underline, strikethrough, uppercase | D | BUILT | |
| Alignment left / centre / right | D | BUILT | |
| Letter and line spacing | W | BUILT | |
| Font combinations | W | BUILT | 6 original two-line sets |
| Different styles inside one text box | W | NO* | One style per box; split into two boxes (Claude can do it: `update` + `add`) |
| Bulleted / numbered lists | W | AI | `update` text with "• " / "1. " prefixes |
| Justify, vertical text, text on a curve | R | AI | Curve: `add` one rotated text per letter; justify not available |
| Text effects (outline, neon, glitch, background) | W | AI | Shadow is built; outline / background: `add` shapes behind, `duplicate` + offset |
| Upload your own font | R | NO | Only Google Fonts load under the artifact's network rules |
| Hyperlinks | R | NO | A static image / PDF export has no links here |
| Magic Write (rewrite, shorten, expand, tone, fix, translate, custom, new text) | W | BUILT | Text panel, toolbar and right-click; one undo step |
| Translate the whole design | W | AI | `update` text per element, all pages |

### Elements
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Lines (solid, dashed, arrow), line ends, weight | D | BUILT | Endpoint handles, Shift snaps the angle |
| Shapes | D | BUILT | 22 vector shapes: rectangle, rounded, circle, triangle, star, arrow, heart, speech bubble… |
| Fill colour, gradients, border style, corner rounding | D | BUILT | |
| Icons | D | BUILT | 49 original vector glyphs, searchable in English and Chinese |
| Frames (photo placeholders) | W | BUILT | Square, circle, rounded; drop or double-click to fill |
| Draw (pen, marker, highlighter) | W | BUILT | Each stroke is an editable vector element |
| Stock photos, graphics, stickers, videos, audio libraries | D | NO | No stock library can be shipped or fetched; use Uploads, or ask Claude to draw a vector |
| Custom illustrations and logos | W | AI | `add` path elements (vector path data drawn by Claude) |
| Charts | W | AI | `add` shapes + text (bar, column, simple line, progress) |
| Tables | W | AI | `add` rect cells + text, `group` |
| Grids, collages, mockups | W | AI | `add` image frames laid out in a grid |
| QR codes | R | NO | Needs a real encoder; Claude says so and offers a labelled placeholder |
| Eraser for drawings | R | AI | `delete` the stroke; partial erasing is not available |

### Images and uploads
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Upload images (button, drag onto the page, paste) | D | BUILT | PNG, JPG, GIF, WebP, SVG; kept on this computer; re-encoded for safety |
| Place, replace, drop into a frame | D | BUILT | |
| Crop (free and fixed ratios) | D | BUILT | Dialog with handles; side handles on the canvas re-crop without distortion |
| Adjust: brightness, contrast, saturation, blur, greyscale | W | BUILT | |
| Corner rounding, circle crop | W | BUILT | |
| Flip | W | BUILT | |
| Background Remover, Magic Eraser, Magic Edit, upscale | W | NO | Needs an image model; Claude here returns text only |
| Generate images with AI | W | NO* | No image model; Claude can draw a flat vector illustration instead (`add` path) |
| Video and audio editing, animation, transitions | W | NO | Out of scope for a static design editor |

### Pages
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Add, duplicate, delete, reorder (drag or menu), rename | D | BUILT | Thumbnail strip, right-click menu, ⌘↵ |
| Page background colour / gradient | D | BUILT | |
| Notes | W | BUILT | Per page |
| Grid view | W | BUILT | |
| Present full screen | W | BUILT | Arrow keys, click to advance |
| Hide page, lock page, page animations, timer, presenter view, recording | R | NO | Presentation extras are not built |
| Generate speaker notes | R | AI | `set_page` notes |
| Page numbers | W | AI | `add` text on each page |

### Design, brand, styles
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Templates panel inside the editor | D | BUILT | Applies to the current page, undoable |
| Styles: colour palettes and font sets | W | BUILT | 12 palettes, 10 font sets, this page or all pages |
| Brand Kit: colours, fonts, logos | W | BUILT | Shared by every design; "Apply brand to this design" |
| Document colours and brand colours in every colour picker | D | BUILT | |
| Restyle from a description | W | BUILT | Styles tab; Claude picks palette and fonts, code applies them |
| Export brand tokens | R | BUILT | JSON with CSS variables (kept from the earlier app) |
| Brand templates, brand controls, approvals | R | NO | Team features |

### Resize, share, download
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Resize to another format, or copy & resize | W | BUILT | Scales everything to fit; optional re-layout by Claude |
| Download PNG (size ×, transparent), JPG (quality), PDF, SVG | D | BUILT | Page selection; several pages as .zip (PDF is one file) |
| Copy page as image | W | BUILT | Where the clipboard allows it |
| Export HTML | R | BUILT | Kept from the earlier app |
| PDF Print (CMYK, crop marks, bleed), PPTX, MP4, GIF | R | NO | PDF is RGB with pages as images |
| Share link, collaborate live, comments, publish as website, schedule to social, print shop | W | NO | No server |

### AI
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Ask Claude: change the design in plain words | D | BUILT | ⌘K, top bar, floating bar, right-click; right-hand panel |
| Critique with one-click fixes | W | BUILT | Score, strengths, issues; Fix and Fix all are undoable |
| Design from a description | W | BUILT | |
| Magic Write | W | BUILT | |
| Resize + re-layout | W | BUILT | |
| Restyle / recolour | W | BUILT | |
| "Make it look more polished", "tidy the layout" | W | AI | `update`, `align`, `distribute` |
| "Make every heading blue", bulk edits by rule | W | AI | `update` with `where` |
| Add a chart / table / timeline / calendar / price list | W | AI | `add`, `group` |
| Draw an icon or illustration that is not in the library | W | AI | `add` path (Elements search falls through to this) |
| Make variants of a page, build a multi-page deck from an outline | W | AI | `duplicate_page`, `add_page`, `set_page` |
| Rename layers, clean up, delete by type | R | AI | `update` name, `delete` with `where` |

\* partly covered, see notes.

## How Ask Claude works

Two page functions are offered to Claude through `sample` tools:

- `get_design({page})`: size, brand kit, selection, and the element tree of one page or all pages.
- `apply_ops({ops})`: a batch of typed operations: `add`, `update` (by ids or by a `where` rule), `delete`, `duplicate`, `order`, `group`, `ungroup`, `align`, `distribute`, `add_page`, `delete_page`, `duplicate_page`, `move_page`, `set_page`, `resize_design`, `replace_text`, `recolor`, `fonts`, `set_brand`, `select`, `goto_page`.

Every value Claude sends goes through the same sanitiser as imported files (ids, colours, numbers, fonts, path data). Each operation is checked against the document after it runs and returns `ok` or an error; the chat shows only the changes that were verified ("Changed on the page"), lists what failed ("Not done"), and says "No changes were made" when Claude answered without changing anything. One request is one undo step and can be reverted from the chat. Where a view cannot run tools, the same operations come back as one JSON answer and are applied the same way.

## Counts

BUILT 66 · AI 19 · NO 14 (of 99 listed features).

## What a long-time Canva user will still miss

1. The stock library: photos, graphics, stickers, video and audio. Here you bring your own images, use the 49 icons and 22 shapes, or ask Claude to draw a vector.
2. Image AI: Background Remover, Magic Eraser / Edit and image generation.
3. Sharing: links, live collaboration, comments, publishing and scheduling.
4. Animation, video and audio.
5. Mixed styles inside one text box, uploaded fonts and text effects beyond shadow.

Also different: cropping happens in a dialog rather than directly on the canvas, and designs made in Canva itself cannot be brought over.
