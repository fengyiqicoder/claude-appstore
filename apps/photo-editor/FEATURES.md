# Photo Editor (照片编辑器): features

A lightweight photo editor on the original's Photo Editor layout (tool rail · canvas with zoom bar · right panel with the layer list · status bar), one window, with our own menu row (File · Edit · Image · Layer · View · Help) holding the original's other image tools that the owner chose to fold in, and Claude built in. Not a Photoshop-class editor: no selections, masks, curves, healing or blend modes (owner decision, 2026-12-01).

## Counts

Inventory rows accounted for: **2605** (every row of the research inventory: site shell, Photo Editor, the other 98 image pages, 38 neighbour tools). By status: **CODE** 2469 · **OUT OF SCOPE** 111 · **REMOVED** 15 · **LOCAL** 8 · **AI** 2.
"Many users + frequent" (quadrant one) rows: 120; all are CODE (QA r1 corrected this: the ⌘K search rows had been marked out of scope; the command search now exists).
Tool pages repeat shared engines (20 effect pages show the same 21 effects), so one built control accounts for many rows.

Claude features (AI) are listed separately below: they sit behind the controls where a decision exists, and in the always-visible **Ask Claude** button. The inventory column counts AI only where the original control itself is now answered by Claude.

## Layout map (original → Photo Editor)

| region | original Photo Editor | Photo Editor |
|---|---|---|
| header left | tool tile · IMAGES / PHOTO EDITOR · star · RELATED | app tile · file name / PHOTO EDITOR · **menu row File · Edit · Image · Layer · View · Help** (new, owner decision 3) |
| header right | Undo · Redo · Save · Export · LOCAL | Undo · Redo · **Ask Claude** · Save · Export · LOCAL (same order; Ask Claude added) |
| left | site sidebar (546 tools) | removed (one app); the menu row replaces navigation |
| tool rail | Select (V) · Crop (C) │ Adjust · Filters │ Text (T) · Rectangle (R) · Ellipse (O) · Arrow (A) · Line (L) · Brush (B) · Eraser (E) │ Frame & border · Layers · Add image layer | same 14 in the same order and groups, plus Stickers (S) after Line, Blur & redact (X) and Colour picker (I) after Eraser; Filters became Filters & effects |
| canvas | grid background, floating zoom bar − 25 50 100 200 + Fit · % | same, plus a hold-to-compare button; narrow heights fold the rail's last buttons into "More tools" (never a scroll box) |
| right panel | active tool's panel + LAYERS (n) | same; Crop gains Social sizes and numeric box; Filters gains Effects (21); Text gains Meme / Caption bar; Frame gains Screenshot (window/device frames, background, layout, 3D tilt) |
| status bar | `w × h → w × h · size · zoom` · "Runs in this browser · nothing uploaded" | same texts |
| narrow windows | n/a | 1366→1100: labels shrink; ≤920: menu row folds into one Menu button; ≤760: panel becomes a drawer (panel button), title hides at ≤520 |

## Menu row (our own design)

- **File**: Open… ⌘O · Open recent ▸ · New ▸ (New blank image… · New gradient or background… · New placeholder image…) · Try a sample photo · Save project ⌘S · Save project as file… ⌘⇧S · Open project file… · Export… ⌘E · Copy image ⌘⇧C · Export as ▸ (Icons… · Tiles… · Base64 data URL… · ASCII art… · Animation frames (ZIP, edits applied, frames.json timing)) · Several images ▸ (Batch process… · Combine images… · Make an animated GIF…) · Photo info (EXIF)… ⌘I · Close image ⌘⇧W
- **Edit**: Undo · Redo · History… · Copy / Paste / Duplicate / Delete layer · Deselect · Reset all edits · Settings… ⌘,
- **Image**: Crop, rotate & perspective · Rotate · Flip · Resize… ⌘⌥I · Social sizes ▸ (14) · Adjust · Filters & effects · Auto-enhance with Claude… · Remove background… · Background fill… · Watermark… · Frame & border · Colour picker · Palette from image · Gradient…
- **Layer**: Text · Rectangle · Ellipse · Arrow · Line · Stickers · Brush · Blur & redact · Add image layer… · Add gradient layer… · Meme text · Caption bar · Duplicate · Delete · Rename · Bring to front / Move up / Move down / Send to back · Hide · Lock · Layers
- **View**: Zoom in/out · Fit ⌘0 · 100% ⌘1 · 200% ⌘2 · Compare with original (hold \) · Compare ▸ Slider / Side by side / Difference · Colour vision preview ▸ · Theme ▸ · Language ▸
- **Help**: Search commands… ⌘K · Keyboard shortcuts ⌘/ · Ask Claude ⌘⇧Y · Where your files go · About

## Claude (AI) features

Ask Claude: header button or **⌘⇧Y / Ctrl+Shift+Y** (not used by the original, Chrome, Safari, macOS or Windows; the same key as the other apps). Claude receives a reduced JPEG of the current result plus the document state and edits through two tools: `get_document` and `apply_edits` (typed operations: set_adjust, reset_adjust, set_filter, set_effect, crop (ratio / social / rect / anchor), reset_crop, rotate, flip, straighten, perspective, resize, add_text, update_layer, delete_layer, move_layer, add_shape, add_redaction, set_frame, remove_background, set_background_fill, set_watermark, set_caption, set_export). Where tools are unavailable it falls back to a JSON list of the same operations. Every request is one undo step with a change summary and an Undo button; Stop works mid-answer (edits already made stay as one step); failures (not granted, rate limited, offline, refused, truncated, malformed JSON, cancelled) are explained and nothing is applied on malformed output.

| control | where | what Claude does | operations |
|---|---|---|---|
| Auto (Adjust panel), Image > Auto-enhance | Adjust header | suggests the 11 tone/colour values + a filter; **previewed on the canvas** with Apply / Discard / hold to compare | json → DOC.adj / filter |
| Pick a look | Filters header | chooses a filter + light adjustments, same preview | json |
| Suggest (crop) | Crop header | fills the crop box for review; Done applies | json rect + ratio |
| Suggest text | Text panel / text layer | 6 overlay lines; click inserts or replaces | add_text / update_layer |
| Find sensitive areas | Blur & redact | proposes blur/box areas (faces, plates, emails…), added as one step | add_redaction |
| Name these colours | Colour picker palette | names each extracted colour | json |
| Choose for me | Remove background dialog | picks method, key colour, tolerance, softness, says honestly when colour keying will not work | json → bgr |
| Suggest | Watermark dialog | text + placement away from the subject | json |
| Describe for me | Photo info (EXIF) | plain-language summary incl. privacy risks | text |
| Write alt text | Ask Claude quick action | alt text + caption with Copy | text |
| How-to / FAQ of the original | Ask Claude | answers questions about the app | text |
| anything else the controls can do | Ask Claude | "make it warmer and crop to 4:5 for Instagram" | apply_edits |

Not offered (Claude cannot generate pixels, and no dead control is shown): subject cut-out from busy backgrounds, object removal / healing, upscaling with new detail, generative fill. The honest local alternative that exists is **colour-key background removal** (plain, white and green-screen backgrounds), labelled as such.

## The original's defects, fixed (each covered by a test)

| defect in the original | fix | test (file: check) |
|---|---|---|
| PNG→WebP and Batch flattened transparency | WebP export and Batch keep alpha | core1 "WebP keeps alpha (original lost it)"; core4 "batch keeps transparency (defect fix)" |
| Colorize and Gamma defaults exported an unchanged copy; Blur/Emboss defaults barely visible | every effect default visibly changes the picture | core2 "all 21 effects change the picture at their defaults" |
| Screenshot Studio FRAME control overflowed its panel | 3 × 2 grid, no overflow at any width | core3 "frame segmented controls do not overflow"; layout suite (no scroll boxes, every control clickable) |
| Ellipse showed a Corner radius that did nothing | radius only for rectangles | core3 "Ellipse panel has no corner radius control" |
| Eraser showed an unused Brush colour | Eraser panel shows size + note only | core3 "Eraser panel has no unused colour control" |
| Export dialog ignored Esc | Esc closes every dialog and menu | core1 "Esc closes Export dialog" |
| Animated GIF silently lost its animation | notice says it is animated + frame chooser | core1 "animated GIF notice + frame chooser", "GIF frame 3 chosen" |
| HEIC/TIFF/SVG failed with a generic error although advertised | SVG opens (size dialog, scripts never run); HEIC/TIFF get a message naming the format and the fix | core1 "open SVG at 2x…", "open photo.heic shows a clear error", "open photo.tiff…" |
| AVIF export shown disabled in Chrome | AVIF appears only where the browser can encode it | core1 "AVIF offered only when encodable" |
| Undo capped at 100 | 1000 steps, History dialog | core4 "each step is in history (>100…)", "History jump" |
| Exports always stripped EXIF | Export > Keep metadata (default strip); GPS warning and "remove the location, keep the rest" | core1 keep-metadata checks (JPEG/PNG/WebP), GPS bytes wiped |
| Double-click on text added another text layer; text editable only in the side box | double-click focuses the text box; placing text focuses it at once | core3 "double-click on text edits it, no new layer" |
| No context menu, no ⌘C/⌘V for layers, Esc did nothing, paste while editing did nothing | context menu, layer copy/paste, Esc deselects/cancels crop, paste adds an image layer | core1 "paste while editing adds an image layer"; dead-button + keyboard suites |
| Projects only inside the browser | Save (device) + Save project as file / Open project file, lossless | core4 project round trip checks |
| "Works offline" claim, no keep-metadata, no shortcut list | app is local; Help > Keyboard shortcuts | layout suite opens the shortcuts dialog |

## Known limits (honest)

- HEIC and TIFF open only where the browser decodes them (Chrome does not; Safari may open HEIC, untested). AVIF opens in Chrome; AVIF export appears only where the canvas can encode it (not in Chrome today).
- Animated GIF: one frame is edited; export is a still image.
- Colour: the pipeline is 8-bit sRGB; embedded ICC profiles are converted by the browser on decode and exports are sRGB. No 16-bit, CMYK or RAW.
- The 3D tilt of a screenshot frame is shown while the Frame tool is open and in exports; other tools show the frame flat so handles stay exact.
- Pattern and noise background generators of the original are not built (gradients and mesh are).
- Batch applies the open photo's look (adjust, filter, effect, background removal, watermark, frame, rotation) but not its layers or crop; exact-size resize crops from the centre.
- Very large exports: the browser limit is about 268 megapixels per canvas; above that Export says so.
- Memory during a 50 MP export is held in canvases (not counted in the JS heap figure).
- Claude's real answers were not tested (stubbed in tests); quality of suggestions depends on Claude.


## Every control of the original

Grouped by where it lives in the original. Status: CODE (hand-built), AI (Claude behind the same control or in Ask Claude), LOCAL (local equivalent of a cloud/site feature), REMOVED (networked or owner-deleted), OUT OF SCOPE (with reason).


### Shell: Left sidebar (x 0-247, full height)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | the original logo (home link) | many / occasional | CODE | app tile + title in the header |
| 2 | Collapse sidebar | few / occasional | OUT OF SCOPE | site-wide navigation over 546 tools; one app uses its own menu row instead |
| 3 | Search everything ⌘K | many / frequent | CODE | ⌘K / Ctrl+K command search (Help > Search commands…; QA r1) |
| 4 | Home | many / occasional | CODE | start screen (no photo open) |
| 5 | Recent | many / occasional | LOCAL | start screen: Recent projects + Recover unsaved work; File > Open recent |
| 6 | Favorites | few / occasional | OUT OF SCOPE | site-wide navigation over 546 tools; one app uses its own menu row instead |
| 7 | TOOLS: 12 category rows with count and Expand/Collapse chevron | few / occasional | OUT OF SCOPE | site-wide navigation over 546 tools; one app uses its own menu row instead |
| 8 | Images 99 (category row, expanded on image pages, blue when active) | many / occasional | OUT OF SCOPE | site-wide navigation over 546 tools; one app uses its own menu row instead |
| 9 | Images > Photo Editor / Screenshot Studio / Image Compressor (featured children) | many / occasional | OUT OF SCOPE | site-wide navigation over 546 tools; one app uses its own menu row instead |
| 10 | Images > ALL 99 → | many / occasional | OUT OF SCOPE | site-wide navigation over 546 tools; one app uses its own menu row instead |
| 11 | Buy me a coffee | few / occasional | REMOVED | needs the network or the maker's servers (donation link, contact form, feedback links, analytics) |
| 12 | Contact | few / occasional | REMOVED | needs the network or the maker's servers (donation link, contact form, feedback links, analytics) |
| 13 | Privacy | few / occasional | CODE | Help > Where your files go; LOCAL badge |
| 14 | Settings | few / occasional | CODE | Edit > Settings… |

### Shell: Tool header bar (x 248-1440, y 0-55, 56 px high)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Tool icon tile (40x40, Images category blue) | many / occasional | CODE | header: app tile, title, menu row, Undo · Redo · Ask Claude · Save · Export |
| 2 | Breadcrumb "IMAGES" (link to /images/) | few / occasional | OUT OF SCOPE | site navigation between separate tool pages; not needed in one app |
| 3 | Tool title (H1, upper-case, e.g. PHOTO EDITOR) | many / frequent | CODE | header: app tile, title, menu row, Undo · Redo · Ask Claude · Save · Export |
| 4 | Add to favorites (star toggle) | few / occasional | OUT OF SCOPE | site navigation between separate tool pages; not needed in one app |
| 5 | RELATED (Related tools popover) | few / occasional | OUT OF SCOPE | site navigation between separate tool pages; not needed in one app |
| 6 | Tool actions (right): e.g. Undo · Redo · Save · Export / Close · Download / Add · Convert N images | many / frequent | CODE | header: app tile, title, menu row, Undo · Redo · Ask Claude · Save · Export |
| 7 | LOCAL status badge (green, 77x32 at 1347,11) | few / occasional | CODE | LOCAL badge, right end of the header (opens Where your files go) |

### Shell: Tip banner (under header, on some tools only)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Tool tip text + bulb icon (e.g. converters: AVIF/HEIC note; Crop: hint) | many / occasional | CODE | notice bar over the canvas (GIF frames, large image, GPS) with Dismiss |
| 2 | Dismiss tip (×) | many / occasional | CODE | notice bar over the canvas (GIF frames, large image, GPS) with Dismiss |

### Shell: Drop zone (empty state, centred card)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | DROP A PHOTO TO EDIT / DROP IMAGES … (title) + one-line explanation of accepted formats | many / frequent | CODE | start-screen drop card / status bar (same texts) |
| 2 | Choose file(s) | many / frequent | CODE | start-screen drop card / status bar (same texts) |
| 3 | or paste ⌘V | many / occasional | CODE | start-screen drop card / status bar (same texts) |
| 4 | Drag-and-drop a file anywhere on the card | many / frequent | CODE | start-screen drop card / status bar (same texts) |
| 5 | YOUR FILES STAY ON THIS DEVICE (note) | few / occasional | CODE | start-screen drop card / status bar (same texts) |
| 6 | Error card: THIS IMAGE COULD NOT BE OPENED (corrupt or undecodable format; HEIC and some TIFFs named) | many / occasional | CODE | start-screen drop card / status bar (same texts) |

### Shell: Status bar (bottom, y 873-900, 27 px)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Left: state text (e.g. "1600 × 1067 → 1067 × 1067 · 113 KB · 67%", "Open an image to start editing") | many / frequent | CODE | start-screen drop card / status bar (same texts) |
| 2 | Right: "Runs in this browser · nothing uploaded" | few / occasional | CODE | start-screen drop card / status bar (same texts) |

### Shell: Below the tool (scroll; how-to / FAQ block, starts y≈978)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE TOOLS · FREE · NO UPLOAD · NO SIGN-UP (kicker) | few / occasional | OUT OF SCOPE | marketing copy / site links |
| 2 | How to … for free, with no upload (H2 + 3 steps + "Also useful for" + 3 promises incl. "Works offline after th | few / occasional | AI | Ask Claude answers how-to questions; Help > Keyboard shortcuts |
| 3 | FREQUENTLY ASKED QUESTIONS (6+ Q&A) | few / occasional | AI | Ask Claude answers how-to questions; Help > Keyboard shortcuts |
| 4 | Missing a feature or found a bug? Tell me on X (the maker) or by email | few / occasional | REMOVED | needs the network or the maker's servers (donation link, contact form, feedback links, analytics) |
| 5 | RELATED TOOLS (6 chips + All Images tools →) | few / occasional | OUT OF SCOPE | marketing copy / site links |

### Shell: Command palette (⌘K, modal 720 wide at y 100)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Search input | many / frequent | CODE | ⌘K / Ctrl+K command search over every menu command, tool, filter, effect and ratio (Help > Search commands…; QA r1) |
| 2 | Results under TOOLS: icon, name, description, ↵ on the active row | many / frequent | CODE | ⌘K / Ctrl+K command search over every menu command, tool, filter, effect and ratio (Help > Search commands…; QA r1) |
| 3 | Footer hints ↑↓ navigate · ↵ open · "546 TOOLS · RUNS LOCALLY" | few / occasional | CODE | ⌘K / Ctrl+K command search over every menu command, tool, filter, effect and ratio (Help > Search commands…; QA r1) |
| 4 | Esc (close) | many / occasional | CODE | ⌘K / Ctrl+K command search over every menu command, tool, filter, effect and ratio (Help > Search commands…; QA r1) |

### Shell: Home (/) dashboard

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | UNIVERSAL DROP "DROP ANYTHING" with chips IMAGE · PDF · CSV · JSON · ZIP · TEXT · AUDIO · VIDEO · SVG · FONT | many / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |
| 2 | QUICK ACTIONS / RECENT FILES / YOUR TOOLS / MOST USED / BROWSE 546 TOOLS | many / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |

### Shell: Images category page (/images/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Header: 01 / Category, IMAGE TOOLS, "Edit, convert, optimize and transform images locally.", 99 tools, Everyth | few / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |
| 2 | FEATURED cards: Photo Editor · Screenshot Studio · Image Compressor ("4.2MB → 980K"), each Open | many / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |
| 3 | POPULAR list: Image Converter · Image Resizer · PDF to Images · Remove Metadata · Images to PDF | many / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |
| 4 | ALL IMAGES TOOLS: Sort Recommended · Popular · Recently used · A–Z | few / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |
| 5 | Filter chips: All · Works with Image 88 · SVG 5 · PDF 2 | few / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |
| 6 | Tool cards (99): input-type label, NAME, one-line description | many / occasional | OUT OF SCOPE | site-wide launcher; replaced by the menu row |

### Shell: Recent page (/recent/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | FILES n: name, type chip, size, time, → tool, Remove … from recent files | many / occasional | LOCAL | start screen Recent projects / Recover unsaved work, delete buttons |
| 2 | "n B stored for this list" | few / occasional | LOCAL | start screen Recent projects / Recover unsaved work, delete buttons |
| 3 | SAVED PROJECTS n: project name, "Photo Editor · just now", Delete project … | many / occasional | LOCAL | start screen Recent projects / Recover unsaved work, delete buttons |
| 4 | TOOLS YOU USED: tool, time, "opened n×" | few / occasional | OUT OF SCOPE | tool-usage history of the website |
| 5 | Clear history | few / occasional | OUT OF SCOPE | tool-usage history of the website |

### Shell: Settings page (/settings/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | THEME: LIGHT / DARK / SYSTEM | few / occasional | CODE | View > Theme; Edit > Settings… |
| 2 | RECENT FILES switch + Clear | few / occasional | LOCAL | Settings: keep a recovery copy of unsaved edits |
| 3 | KEEP COPIES OF RECENT FILES (up to 25 MB) | few / occasional | LOCAL | Settings: keep a recovery copy of unsaved edits |
| 4 | SIDEBAR: Expanded | few / occasional | OUT OF SCOPE | website preference with no meaning in one app |
| 5 | RECENTLY USED TOOLS: Clear tool history | few / occasional | OUT OF SCOPE | website preference with no meaning in one app |
| 6 | LOCAL DATA + Erase all local data | few / occasional | CODE | Settings: Erase all local data… |
| 7 | SUPPORT the original: Buy me a coffee | few / occasional | REMOVED | needs the network or the maker's servers (donation link, contact form, feedback links, analytics) |

### Shell: Background services

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | umami analytics (script.js + /api/send on every page) | few / occasional | REMOVED | needs the network or the maker's servers (donation link, contact form, feedback links, analytics) |
| 2 | Service worker /sw.js (registered from code, 404 → no offline cache) | few / occasional | OUT OF SCOPE | the installed app is local by design (no offline cache needed) |
| 3 | beforeunload "Leave site?" prompt when the editor has unsaved edits | many / occasional | CODE | leave-page prompt with unsaved edits + automatic recovery copy |
| 4 | IndexedDB "everything-local" v3: favorites, files, kv, pdfBlobs, pdfSessions, projects, recents | many / occasional | LOCAL | IndexedDB: projects, assets, recovery |

### Photo Editor: Start screen (no file; card 830 wide, centred)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | DROP A PHOTO TO EDIT / "JPEG, PNG, WebP, AVIF, GIF, or paste a screenshot" | many / frequent | CODE | same place: Start screen (no file; card 830 wide, centred) |
| 2 | Choose file (727,511, 128x46; accept image/*,.heic,.avif, single file) | many / frequent | CODE | same place: Start screen (no file; card 830 wide, centred) |
| 3 | or paste ⌘V (opens the clipboard image) | many / occasional | CODE | same place: Start screen (no file; card 830 wide, centred) |
| 4 | Status "Open an image to start editing" | many / occasional | CODE | same place: Start screen (no file; card 830 wide, centred) |

### Photo Editor: Header actions (y 11, right side)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Undo (1078,11, 32x32) | many / frequent | CODE | same place: Header actions (y 11, right side) |
| 2 | Redo (1118,11, 32x32) | many / frequent | CODE | same place: Header actions (y 11, right side) |
| 3 | Save (1158,11, 77x32) → label becomes "Saved" | many / occasional | LOCAL | Save keeps the project on this device; File > Save project as file… downloads it |
| 4 | Export (1243,11, 92x32, black primary) | many / frequent | CODE | same place: Header actions (y 11, right side) |

### Photo Editor: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Select & move | many / frequent | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 2 | Crop, rotate & perspective | many / frequent | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 3 | Adjust | many / frequent | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 4 | Filters | many / frequent | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 5 | Text | many / frequent | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 6 | Rectangle | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 7 | Ellipse | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 8 | Arrow | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 9 | Line | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 10 | Brush | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 11 | Eraser | few / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 12 | Frame & border | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 13 | Layers | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 14 | Add image layer | many / occasional | CODE | same place: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules) |
| 15 | Unassigned keys (F, J, I, K, M, W, Esc) do nothing; Esc does not deselect the tool | few / occasional | CODE | Esc now deselects / cancels crop; F = Frame, I = picker, S = stickers, X = redact; full list in Help |

### Photo Editor: Canvas (304,56, 844x816, grid background)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Image canvas (role img, "Use the tool rail to choose a tool; arrow keys nudge the selected layer") | many / frequent | CODE | same place: Canvas (304,56, 844x816, grid background) |
| 2 | Selected layer: dashed blue box with one resize handle (bottom-right) | many / frequent | CODE | same place: Canvas (304,56, 844x816, grid background) |
| 3 | Arrow keys nudge the selected layer; Shift+arrow = larger step | many / occasional | CODE | same place: Canvas (304,56, 844x816, grid background) |
| 4 | ⌘D duplicates the selected layer | many / occasional | CODE | same place: Canvas (304,56, 844x816, grid background) |
| 5 | Delete removes the selected layer | many / frequent | CODE | same place: Canvas (304,56, 844x816, grid background) |
| 6 | ⌘C / ⌘V on a layer: no copy/paste of layers | few / occasional | CODE | copy / paste layers (added) |
| 7 | Right-click: no context menu | few / occasional | CODE | context menu on canvas and layers (added) |
| 8 | Large-image notice: "Large image detected. Preview quality has been reduced… Full resolution (6000 × 4000) wil | few / occasional | CODE | same place: Canvas (304,56, 844x816, grid background) |
| 9 | Crop overlay: handles, rule-of-thirds grid, size chip "1067 × 1067", darkened outside | many / frequent | CODE | same place: Canvas (304,56, 844x816, grid background) |

### Photo Editor: Zoom bar (floating, centred under canvas, y 822)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Zoom out | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 2 | 25% | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 3 | 50% | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 4 | 100% | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 5 | 200% | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 6 | Zoom in | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 7 | Fit to screen | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 8 | Zoom readout (e.g. 60%) | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |
| 9 | ⌘/Ctrl + wheel zoom; Space-drag pan (crop hint) | many / frequent | CODE | same place: Zoom bar (floating, centred under canvas, y 822) |

### Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | LIGHT | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 2 | Exposure | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 3 | Brightness | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 4 | Contrast | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 5 | Highlights | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 6 | Shadows | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 7 | COLOR | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 8 | Saturation | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 9 | Vibrance | many / occasional | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 10 | Temperature | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 11 | Tint | many / occasional | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 12 | DETAIL | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 13 | Sharpness | many / occasional | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 14 | Blur | many / occasional | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 15 | EFFECTS | many / frequent | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 16 | Vignette | many / occasional | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 17 | Grain | many / occasional | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |
| 18 | Note "Double-click a label to reset it. Edits are non-destructive." | few / occasional | CODE | same place: Right panel: Adjust (x 1150-1440; sliders 258 px) |

### Photo Editor: Right panel: Filters (3-column grid of 81x101 thumbnails)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Original | many / frequent | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 2 | Cinematic | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 3 | Warm | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 4 | Cool | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 5 | Vintage | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 6 | Noir | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 7 | Fade | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 8 | Dramatic | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 9 | Mono | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 10 | Sepia | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 11 | Film | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 12 | Matte | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |
| 13 | FILTERS (section header); no strength slider for a filter | many / occasional | CODE | same place: Right panel: Filters (3-column grid of 81x101 thumbnails) |

### Photo Editor: Right panel: Crop, rotate & perspective

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | ASPECT RATIO | many / frequent | CODE | same place: Right panel: Crop, rotate & perspective |
| 2 | Free | many / frequent | CODE | same place: Right panel: Crop, rotate & perspective |
| 3 | Original | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 4 | 1:1 | many / frequent | CODE | same place: Right panel: Crop, rotate & perspective |
| 5 | 4:3 | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 6 | 3:2 | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 7 | 16:9 | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 8 | 4:5 | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 9 | 9:16 | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 10 | ROTATE & FLIP | many / frequent | CODE | same place: Right panel: Crop, rotate & perspective |
| 11 | Rotate left 90° | many / frequent | CODE | same place: Right panel: Crop, rotate & perspective |
| 12 | Rotate right 90° | many / frequent | CODE | same place: Right panel: Crop, rotate & perspective |
| 13 | Flip horizontal | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 14 | Flip vertical | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 15 | Straighten | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 16 | PERSPECTIVE | few / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 17 | Vertical | few / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 18 | Horizontal | few / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 19 | Reset | many / occasional | CODE | same place: Right panel: Crop, rotate & perspective |
| 20 | Done | many / frequent | CODE | same place: Right panel: Crop, rotate & perspective |
| 21 | Hint "Drag the handles to crop. Hold Space to pan." | few / occasional | CODE | same place: Right panel: Crop, rotate & perspective |

### Photo Editor: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Text content (textarea, only when a text layer is selected; no inline on-canvas editing) | many / frequent | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 2 | Font | many / frequent | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 3 | Size (only on a selected text layer) | many / frequent | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 4 | Weight | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 5 | Color | many / frequent | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 6 | Left / Center / Right | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 7 | Italic | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 8 | Shadow | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 9 | Background | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 10 | Outline | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 11 | Opacity | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |
| 12 | Rotation | many / occasional | CODE | same place: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected) |

### Photo Editor: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Fill | many / occasional | CODE | same place: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected) |
| 2 | Stroke | many / occasional | CODE | same place: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected) |
| 3 | Stroke colour | many / occasional | CODE | same place: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected) |
| 4 | Stroke width | many / occasional | CODE | same place: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected) |
| 5 | Corner radius (Rectangle; also shown in NEW SHAPE for Ellipse, where it has no effect) | many / occasional | CODE | same place: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected) |
| 6 | Opacity (selected only) | many / occasional | CODE | same place: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected) |
| 7 | Rotation (selected only) | many / occasional | CODE | same place: Right panel: Rectangle / Ellipse (NEW SHAPE; RECTANGLE / ELLIPSE when selected) |

### Photo Editor: Right panel: Arrow / Line (NEW LINE; ARROW / LINE when selected)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Color | many / occasional | CODE | same place: Right panel: Arrow / Line (NEW LINE; ARROW / LINE when selected) |
| 2 | Width | many / occasional | CODE | same place: Right panel: Arrow / Line (NEW LINE; ARROW / LINE when selected) |
| 3 | Opacity (selected only) | many / occasional | CODE | same place: Right panel: Arrow / Line (NEW LINE; ARROW / LINE when selected) |

### Photo Editor: Right panel: Brush / Eraser (NEW BRUSH STROKE)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Brush color | many / occasional | CODE | same place: Right panel: Brush / Eraser (NEW BRUSH STROKE) |
| 2 | Brush size | many / occasional | CODE | same place: Right panel: Brush / Eraser (NEW BRUSH STROKE) |
| 3 | Eraser note "The eraser removes brush strokes only; your photo is never altered." (Eraser shows the same Brush | many / occasional | CODE | same place: Right panel: Brush / Eraser (NEW BRUSH STROKE) |

### Photo Editor: Right panel: Frame & border

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | FRAME & BORDER | many / occasional | CODE | same place: Right panel: Frame & border |
| 2 | None | many / occasional | CODE | same place: Right panel: Frame & border |
| 3 | Border | many / occasional | CODE | same place: Right panel: Frame & border |
| 4 | Polaroid | many / occasional | CODE | same place: Right panel: Frame & border |
| 5 | Corner radius | many / occasional | CODE | same place: Right panel: Frame & border |

### Photo Editor: Right panel: Layers list (under every tool panel; also the Layers tool)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | LAYERS (n) header | many / frequent | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 2 | Layer row: name button (double-click to rename), top = front | many / frequent | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 3 | Move up | many / occasional | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 4 | Move down | many / occasional | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 5 | Hide / Show | many / occasional | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 6 | Lock / Unlock | few / occasional | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 7 | Duplicate (button under list) | many / occasional | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 8 | Delete | many / frequent | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |
| 9 | Rename (inline "Layer name" box) | few / occasional | CODE | same place: Right panel: Layers list (under every tool panel; also the Layers tool) |

### Photo Editor: Right panel: selected image layer (IMAGE · <FILE NAME>)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Opacity | many / occasional | CODE | same place: Right panel: selected image layer (IMAGE · <FILE NAME>) |
| 2 | Rotation | many / occasional | CODE | same place: Right panel: selected image layer (IMAGE · <FILE NAME>) |

### Photo Editor: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Format: PNG · JPEG · WebP · AVIF | many / frequent | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 2 | AVIF (disabled: "Not supported by this browser" in Chrome) | few / occasional | CODE | AVIF shown only where the browser can encode it (never disabled) |
| 3 | Quality | many / occasional | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 4 | Note "JPEG has no transparency; transparent areas become white." | few / occasional | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 5 | Dimensions: Width · Unlock aspect ratio · Height | many / occasional | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 6 | 25% · 50% · 100% · 200% | many / occasional | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 7 | Note "Rendered at full resolution… Metadata such as EXIF and GPS location is not included in the exported file | few / occasional | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 8 | Size estimate "≈ 73.3 KB" ("Estimating size…") | many / occasional | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 9 | Copy (image to clipboard) | many / occasional | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 10 | Download (file name <name>-edited.<ext>) | many / frequent | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |
| 11 | Close (×) | many / frequent | CODE | same place: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242) |

### Photo Editor: Behaviours

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | Opens JPEG/PNG/WebP/AVIF/GIF/BMP; EXIF orientation applied on open (1200×900 + orientation 6 → 900×1200) | many / frequent | CODE | same place: Behaviours |
| 2 | HEIC, TIFF and SVG do not open in Chrome ("THIS IMAGE COULD NOT BE OPENED"), though the FAQ lists SVG and the  | many / occasional | CODE | SVG opens (size dialog); HEIC/TIFF give a clear message naming the format and what to do |
| 3 | Animated GIF opens as its first frame; export is a still image | few / occasional | CODE | notice says it is animated, frame chooser; export is a still image |
| 4 | Transparent PNG keeps alpha through PNG export | many / occasional | CODE | same place: Behaviours |
| 5 | Exports drop EXIF, GPS, DPI; JPEG/WebP carry a 456-byte sRGB ICC profile | many / occasional | CODE | Export > Keep metadata option (default strip, as the original) |
| 6 | Edits are non-destructive until export; Save keeps an editable project in the browser | many / occasional | CODE | same place: Behaviours |
| 7 | Undo history: one stack for layers, adjustments, crop; capped at 100 steps | many / frequent | CODE | one history, 1000 steps, Edit > History… |
| 8 | Unsaved edits trigger the browser "Leave site?" prompt | many / occasional | CODE | same place: Behaviours |
| 9 | Paste while an image is open does not add a layer | few / occasional | CODE | paste while editing adds an image layer |

### Tool pages: ADD CAPTION TO IMAGE (/tools/add-caption/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | ADD CAPTION TO IMAGE: page itself (tool entry) | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 2 | New image | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 3 | Export | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 4 | Captioned image preview | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 5 | STYLE | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 6 | Meme | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 7 | Caption bar | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 8 | Text | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 9 | TEXT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 10 | Above | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 11 | Below | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 12 | Bar colour | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 13 | UPPERCASE | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 14 | FONT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 15 | Impact (meme) Sans Serif Mono Handwritten | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 16 | Size | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 17 | Text colour | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 18 | EXPORT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 19 | JPG | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 20 | PNG | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |

### Tool pages: ADD TEXT TO IMAGE (/tools/add-text-to-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | ADD TEXT TO IMAGE: page itself (tool entry) | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 2 | New image | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 3 | Export | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 4 | Captioned image preview | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 5 | STYLE | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 6 | Meme | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 7 | Caption bar | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 8 | Text | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 9 | TEXT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 10 | Position tl | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 11 | Position tc | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 12 | Position tr | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 13 | Position ml | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 14 | Position mc | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 15 | Position mr | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 16 | Position bl | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 17 | Position bc | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 18 | Position br | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 19 | UPPERCASE | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 20 | FONT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 21 | Impact (meme) Sans Serif Mono Handwritten | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 22 | Size | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 23 | Text colour | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 24 | Outline | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 25 | Outline colour | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 26 | EXPORT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 27 | JPG | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 28 | PNG | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |

### Tool pages: APP ICON GENERATOR (/tools/app-icon-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | APP ICON GENERATOR: page itself (tool entry) | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 2 | Start over | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 3 | Download ZIP | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 4 | 29 pixel icon | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 5 | 40 pixel icon | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 6 | 60 pixel icon | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 7 | 120 pixel icon | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 8 | 180 pixel icon | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 9 | SOURCE | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 10 | Image | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 11 | Letter / emoji | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 12 | Choose another image | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 13 | SHAPE | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 14 | Square | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 15 | Rounded | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 16 | Circle | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 17 | Padding | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |
| 18 | Fill background | few / occasional | CODE | File > Export as > Icons… (App icons: iOS 20–1024 + Android 48–512 PNG, ZIP) |

### Tool pages: AVIF TO JPG (/tools/avif-to-jpg/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | AVIF TO JPG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | Quality | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | Background | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 12 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 13 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: AVIF TO PNG (/tools/avif-to-png/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | AVIF TO PNG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: BACKGROUND GENERATOR (/tools/background-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BACKGROUND GENERATOR: page itself (tool entry) | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 2 | DESIGN | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 3 | JPG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 4 | PNG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 5 | Generated background preview | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 6 | STYLE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 7 | Solid Linear gradient Radial gradient Mesh gradient Noise / grain Dots Grid Stripes Diagonal lines Checkerboar | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 8 | Shuffle | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 9 | COLORS | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 10 | Palette 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 11 | Palette 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 12 | Palette 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 13 | Palette 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 14 | Palette 5 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 15 | Palette 6 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 16 | Background | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 17 | Remove color 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 18 | Color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 19 | Remove color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 20 | Color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 21 | Remove color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 22 | Color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 23 | Remove color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 24 | Add color | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 25 | SIZE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 26 | Size preset | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 27 | Width | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 28 | Height | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |

### Tool pages: BATCH COMPRESSOR (/tools/batch-compress/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BATCH COMPRESSOR: page itself (tool entry) | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 2 | Add | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 3 | Process N images | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 4 | OUTPUT FORMAT | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 5 | Same | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 6 | PNG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 7 | JPEG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 8 | WebP | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 9 | AVIF | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 10 | Quality | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 11 | Background | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 12 | RESIZE | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 13 | None | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 14 | Max size | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 15 | Percent | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 16 | Exact | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 17 | FILE NAMES | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 18 | Suffix | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |

### Tool pages: BATCH CONVERTER (/tools/batch-convert/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BATCH CONVERTER: page itself (tool entry) | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 2 | Add | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 3 | Process N images | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 4 | OUTPUT FORMAT | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 5 | Same | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 6 | PNG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 7 | JPEG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 8 | WebP | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 9 | AVIF | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 10 | Quality | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 11 | RESIZE | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 12 | None | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 13 | Max size | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 14 | Percent | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 15 | Exact | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 16 | FILE NAMES | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 17 | Suffix | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |

### Tool pages: BATCH CROP TO RATIO (/tools/batch-crop/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BATCH CROP TO RATIO: page itself (tool entry) | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 2 | Reset | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 3 | Add | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 4 | Export 2 (ZIP) | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 5 | Preview of the first image | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 6 | ROTATE & FLIP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 7 | Rotate left | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 8 | Rotate right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 9 | Flip horizontally | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 10 | Flip vertically | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 11 | CROP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 12 | Original | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 13 | 1:1 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 14 | 4:5 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 15 | 4:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 16 | 3:2 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 17 | 16:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 18 | 9:16 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 19 | 2:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 20 | 21:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 21 | Circle | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 22 | Center Top Bottom Left Right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 23 | FRAME | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 24 | Rounded corners | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 25 | Border | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 26 | Padding | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 27 | Shadow | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 28 | Transparent background | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 29 | EXPORT | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 30 | PNG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 31 | JPG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 32 | WebP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |

### Tool pages: BATCH IMAGE PROCESSOR (/tools/batch-images/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BATCH IMAGE PROCESSOR: page itself (tool entry) | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 2 | FILES | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 3 | Add | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 4 | Process N images | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 5 | OUTPUT FORMAT | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 6 | Same | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 7 | PNG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 8 | JPEG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 9 | WebP | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 10 | AVIF | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 11 | Quality | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 12 | Background | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 13 | RESIZE | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 14 | None | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 15 | Max size | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 16 | Percent | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 17 | Exact | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 18 | Longest side (px) | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 19 | FILE NAMES | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 20 | Suffix | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |

### Tool pages: BATCH RESIZE (/tools/batch-resize/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BATCH RESIZE: page itself (tool entry) | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 2 | Add | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 3 | Process N images | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 4 | OUTPUT FORMAT | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 5 | Same | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 6 | PNG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 7 | JPEG | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 8 | WebP | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 9 | AVIF | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 10 | Quality | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 11 | Background | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 12 | RESIZE | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 13 | None | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 14 | Max size | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 15 | Percent | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 16 | Exact | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 17 | Longest side (px) | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 18 | FILE NAMES | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |
| 19 | Suffix | many / occasional | CODE | File > Several images > Batch process… (format, quality, background, resize, metadata, suffix, ZIP) |

### Tool pages: BATCH ROTATE (/tools/batch-rotate/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BATCH ROTATE: page itself (tool entry) | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 2 | Reset | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 3 | Add | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 4 | Export 2 (ZIP) | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 5 | Preview of the first image | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 6 | ROTATE & FLIP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 7 | Rotate left | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 8 | Rotate right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 9 | Flip horizontally | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 10 | Flip vertically | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 11 | CROP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 12 | Original | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 13 | 1:1 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 14 | 4:5 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 15 | 4:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 16 | 3:2 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 17 | 16:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 18 | 9:16 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 19 | 2:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 20 | 21:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 21 | Circle | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 22 | FRAME | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 23 | Rounded corners | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 24 | Border | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 25 | Padding | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 26 | Shadow | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 27 | Transparent background | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 28 | EXPORT | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 29 | PNG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 30 | JPG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 31 | WebP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |

### Tool pages: BLUR IMAGE (/tools/blur-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BLUR IMAGE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Blur preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Radius | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: BMP TO PNG (/tools/bmp-to-png/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BMP TO PNG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: BROWSER MOCKUP (/tools/browser-mockup/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BROWSER MOCKUP: page itself (tool entry) | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 2 | Undo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 3 | Redo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 4 | New | many / occasional | CODE | File > Open / New |
| 5 | Export | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 6 | Design | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 7 | Select & move | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 8 | Arrow | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 9 | Text | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 10 | Box | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 11 | Highlight | many / occasional | CODE | Rectangle with fill colour and opacity |
| 12 | Redact | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 13 | Pixelate | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 14 | Screenshot preview | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 15 | BACKGROUND | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 16 | Gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 17 | Solid | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 18 | Blur | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 19 | None | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 20 | Dusk gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 21 | Ocean gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 22 | Ember gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 23 | Mint gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 24 | Slate gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 25 | Aurora gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 26 | Start color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 27 | End color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 28 | Angle | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 29 | FRAME | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 30 | macOS | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 31 | Windows | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 32 | Browser | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 33 | Phone | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 34 | Laptop | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 35 | Dark | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 36 | Light | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 37 | Address bar | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 38 | Corner radius | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 39 | LAYOUT | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 40 | Padding | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 41 | Shadow | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 42 | Auto | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 43 | 16:9 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 44 | 4:3 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 45 | 1:1 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 46 | 4:5 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 47 | 9:16 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 48 | PERSPECTIVE | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 49 | Rotate | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 50 | Tilt vertical | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 51 | Tilt horizontal | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |

### Tool pages: CIRCLE CROP (/tools/circle-crop/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | CIRCLE CROP: page itself (tool entry) | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 2 | Reset | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 3 | Add | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 4 | Export | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 5 | Preview of the first image | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 6 | ROTATE & FLIP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 7 | Rotate left | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 8 | Rotate right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 9 | Flip horizontally | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 10 | Flip vertically | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 11 | CROP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 12 | Original | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 13 | 1:1 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 14 | 4:5 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 15 | 4:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 16 | 3:2 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 17 | 16:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 18 | 9:16 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 19 | 2:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 20 | 21:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 21 | Circle | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 22 | Center Top Bottom Left Right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 23 | FRAME | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 24 | Border | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 25 | Padding | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 26 | Shadow | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 27 | Transparent background | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 28 | EXPORT | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 29 | PNG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 30 | JPG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 31 | WebP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |

### Tool pages: COLOR BLINDNESS SIMULATOR (/tools/color-blindness-simulator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | COLOR BLINDNESS SIMULATOR: page itself (tool entry) | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 2 | DESIGN | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 3 | Remove image | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 4 | Image as seen with normal | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 5 | Image as seen with deuteranopia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 6 | PNG | few / occasional | OUT OF SCOPE | simulated copies are a preview only (View > Colour vision preview) |
| 7 | Image as seen with protanopia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 8 | Image as seen with tritanopia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 9 | Image as seen with achromatopsia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |

### Tool pages: COLOR EXTRACTOR (/tools/color-extractor/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | COLOR EXTRACTOR: page itself (tool entry) | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 2 | Close | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 3 | Copy CSS | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 4 | Colors | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 5 | HEX | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 6 | RGB | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 7 | HSL | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 8 | Colour swatch (share % + hex, click copies) | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |

### Tool pages: COLORIZE IMAGE (/tools/colorize-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | COLORIZE IMAGE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Colorize preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Color | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: CONTACT SHEET (/tools/contact-sheet/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | CONTACT SHEET: page itself (tool entry) | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 2 | Clear | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 3 | Download | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 4 | GRID | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 5 | Columns | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 6 | Cell size | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 7 | Spacing | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 8 | Show file names | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 9 | Title (optional) | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 10 | Background | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 11 | OUTPUT | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 12 | JPEG | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 13 | PNG | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 14 | WebP | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |
| 15 | Add images (N) | few / occasional | CODE | File > Several images > Combine images… > Grid with file names |

### Tool pages: CSS PATTERN GENERATOR (/tools/css-pattern-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | CSS PATTERN GENERATOR: page itself (tool entry) | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 2 | DESIGN | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 3 | Copy CSS | few / occasional | CODE | gradient dialog: Copy CSS |
| 4 | JPG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 5 | PNG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 6 | Generated background preview | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 7 | STYLE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 8 | Solid Linear gradient Radial gradient Mesh gradient Noise / grain Dots Grid Stripes Diagonal lines Checkerboar | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 9 | Scale | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 10 | Weight | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 11 | Angle | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 12 | COLORS | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 13 | Palette 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 14 | Palette 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 15 | Palette 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 16 | Palette 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 17 | Palette 5 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 18 | Palette 6 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 19 | Background | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 20 | Remove color 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 21 | Color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 22 | Remove color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 23 | Color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 24 | Remove color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 25 | Color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 26 | Remove color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 27 | Add color | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 28 | SIZE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 29 | Size preset | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 30 | Width | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 31 | Height | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |

### Tool pages: DUOTONE EFFECT (/tools/duotone-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | DUOTONE EFFECT: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Duotone preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Shadows | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Highlights | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 35 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: EDGE DETECTION (/tools/edge-detection/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | EDGE DETECTION: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Edge detection preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: EMBOSS EFFECT (/tools/emboss-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | EMBOSS EFFECT: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Emboss preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: FAVICON GENERATOR (/tools/favicon-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | FAVICON GENERATOR: page itself (tool entry) | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 2 | Start over | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 3 | Download ZIP | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 4 | 16 pixel icon | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 5 | 32 pixel icon | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 6 | 48 pixel icon | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 7 | 96 pixel icon | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 8 | 180 pixel icon | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 9 | Copy | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 10 | Manifest | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 11 | SOURCE | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 12 | Image | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 13 | Letter / emoji | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 14 | Choose another image | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 15 | SHAPE | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 16 | Square | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 17 | Rounded | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 18 | Circle | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 19 | Padding | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 20 | Fill background | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 21 | WEB APP MANIFEST | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |
| 22 | Site name | few / occasional | CODE | File > Export as > Icons… (Website: favicon.ico 16/32/48 + PNGs + Apple 180 + Android 192/512 + manifest + HTML tags) |

### Tool pages: FILM GRAIN (/tools/film-grain/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | FILM GRAIN: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Film grain preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: GAMMA CORRECTION (/tools/gamma-correction/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | GAMMA CORRECTION: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Gamma preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Gamma ×100 | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: GIF FRAME EXTRACTOR (/tools/gif-frames/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | GIF FRAME EXTRACTOR: page itself (tool entry) | few / occasional | CODE | File > Export as > Animation frames (ZIP); frame chooser on open (GIF, APNG, animated WebP) |
| 2 | MEDIA | few / occasional | CODE | File > Export as > Animation frames (ZIP); frame chooser on open (GIF, APNG, animated WebP) |
| 3 | Close | few / occasional | CODE | File > Export as > Animation frames (ZIP); frame chooser on open (GIF, APNG, animated WebP) |
| 4 | Download N frames | few / occasional | CODE | File > Export as > Animation frames (ZIP); frame chooser on open (GIF, APNG, animated WebP) |
| 5 | Frame thumbnail (n, duration) | few / occasional | CODE | File > Export as > Animation frames (ZIP); frame chooser on open (GIF, APNG, animated WebP) |

### Tool pages: GIF MAKER (/tools/gif-maker/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | GIF MAKER: page itself (tool entry) | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 2 | Add frames | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 3 | Make GIF | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 4 | Live preview | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 5 | TIMING | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 6 | Frame duration | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 7 | Loop forever | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 8 | SIZE | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 9 | Width | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 10 | Fit | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 11 | Fill | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 12 | 64 | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 13 | 128 | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 14 | 256 | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 15 | FRAMES · 3 | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 16 | Move up | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |
| 17 | Move down | many / occasional | CODE | File > Several images > Make an animated GIF… (frames from files and the open photo, size, delay, loop, fit) |

### Tool pages: GIF TO PNG (/tools/gif-to-png/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | GIF TO PNG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: GRAYSCALE IMAGE (/tools/grayscale-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | GRAYSCALE IMAGE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Grayscale preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: GREEN SCREEN REMOVER (/tools/green-screen-remover/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | GREEN SCREEN REMOVER: page itself (tool entry) | many / occasional | CODE | Image > Remove background… (colour key) + Choose for me (Claude) |
| 2 | New image | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 3 | Hold for original | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 4 | Export PNG | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 5 | Background removal preview | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 6 | METHOD | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 7 | From edges | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 8 | Everywhere | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 9 | Green screen | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 10 | BACKGROUND COLOUR | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 11 | Pick from image | many / occasional | CODE | background colour field (eyedropper via the Colour picker tool); or Choose for me (Claude) |
| 12 | REFINE | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 13 | Tolerance | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 14 | Edge softness | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 15 | EXPORT | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 16 | Replace with a colour | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 17 | Export WebP | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |

### Tool pages: HALFTONE GENERATOR (/tools/halftone-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | HALFTONE GENERATOR: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Halftone dots preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Dot size | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: HUE SHIFT (/tools/hue-shift/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | HUE SHIFT: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Hue shift preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Hue | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: ADD BORDER & FRAME (/tools/image-border/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | ADD BORDER & FRAME: page itself (tool entry) | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 2 | Reset | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 3 | Add | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 4 | Export | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 5 | Preview of the first image | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 6 | ROTATE & FLIP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 7 | Rotate left | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 8 | Rotate right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 9 | Flip horizontally | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 10 | Flip vertically | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 11 | CROP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 12 | Original | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 13 | 1:1 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 14 | 4:5 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 15 | 4:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 16 | 3:2 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 17 | 16:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 18 | 9:16 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 19 | 2:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 20 | 21:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 21 | Circle | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 22 | FRAME | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 23 | Rounded corners | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 24 | Border | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 25 | Border color | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 26 | Padding | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 27 | Shadow | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 28 | Transparent background | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 29 | Background | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 30 | EXPORT | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 31 | PNG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 32 | JPG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 33 | WebP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |

### Tool pages: COLOR BLINDNESS CHECK (IMAGE) (/tools/image-color-blindness/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | COLOR BLINDNESS CHECK (IMAGE): page itself (tool entry) | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 2 | Remove image | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 3 | Image as seen with normal | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 4 | Image as seen with deuteranopia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 5 | PNG | few / occasional | OUT OF SCOPE | simulated copies are a preview only (View > Colour vision preview) |
| 6 | Image as seen with protanopia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 7 | Image as seen with tritanopia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |
| 8 | Image as seen with achromatopsia | few / occasional | CODE | View > Colour vision preview (5 modes, display only) |

### Tool pages: IMAGE COMBINER (/tools/image-combine/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE COMBINER: page itself (tool entry) | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 2 | Clear | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 3 | Download | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 4 | LAYOUT | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 5 | Side by side | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 6 | Stacked | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 7 | Match heights | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 8 | Top | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 9 | Center | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 10 | Bottom | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 11 | Gap | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 12 | Transparent background | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 13 | Background | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 14 | PNG | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 15 | JPEG | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 16 | WebP | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 17 | ORDER (N) | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 18 | Move up | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 19 | Move down | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 20 | Remove | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |
| 21 | Add images | many / occasional | CODE | File > Several images > Combine images… (side by side / stacked / grid, gap, background, same size) |

### Tool pages: IMAGE COMPARE (/tools/image-compare/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE COMPARE: page itself (tool entry) | few / occasional | CODE | View > Compare (Slider / Side by side / Difference with % changed), hold \ |
| 2 | Swap | few / occasional | OUT OF SCOPE | comparing two different files; the editor compares with the original |
| 3 | Reset | few / occasional | CODE | View > Compare (Slider / Side by side / Difference with % changed), hold \ |
| 4 | Slider | few / occasional | CODE | View > Compare (Slider / Side by side / Difference with % changed), hold \ |
| 5 | Side by side | few / occasional | CODE | View > Compare (Slider / Side by side / Difference with % changed), hold \ |
| 6 | Difference | few / occasional | CODE | View > Compare (Slider / Side by side / Difference with % changed), hold \ |
| 7 | Comparison divider | few / occasional | CODE | View > Compare (Slider / Side by side / Difference with % changed), hold \ |

### Tool pages: IMAGE COMPRESSOR (/tools/image-compress/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE COMPRESSOR: page itself (tool entry) | many / frequent | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 2 | Close | many / frequent | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 3 | Download | many / frequent | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 4 | Comparison divider | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 5 | RESULT | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 6 | SETTINGS | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 7 | JPEG | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 8 | WebP | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 9 | AVIF | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 10 | Same | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 11 | Quality | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 12 | Original | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 13 | 4096 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 14 | 2560 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 15 | 1920 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 16 | 1280 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 17 | 800 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |

### Tool pages: IMAGE CONVERTER (/tools/image-convert/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE CONVERTER: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | Quality | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 12 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: IMAGE CROPPER (/tools/image-crop/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE CROPPER: page itself (tool entry) | many / frequent | CODE | same editor, same tool |
| 2 | Undo | many / frequent | CODE | same editor, same tool |
| 3 | Redo | many / frequent | CODE | same editor, same tool |
| 4 | Save | many / frequent | CODE | same editor, same tool |
| 5 | Export | many / frequent | CODE | same editor, same tool |
| 6 | Select & move | many / occasional | CODE | same editor, same tool |
| 7 | Crop, rotate & perspective | many / occasional | CODE | same editor, same tool |
| 8 | Adjust | many / occasional | CODE | same editor, same tool |
| 9 | Filters | many / occasional | CODE | same editor, same tool |
| 10 | Text | many / occasional | CODE | same editor, same tool |
| 11 | Rectangle | many / occasional | CODE | same editor, same tool |
| 12 | Ellipse | many / occasional | CODE | same editor, same tool |
| 13 | Arrow | many / occasional | CODE | same editor, same tool |
| 14 | Line | many / occasional | CODE | same editor, same tool |
| 15 | Brush | many / occasional | CODE | same editor, same tool |
| 16 | Eraser | many / occasional | CODE | same editor, same tool |
| 17 | Frame & border | many / occasional | CODE | same editor, same tool |
| 18 | Layers | many / occasional | CODE | same editor, same tool |
| 19 | Add image layer | many / occasional | CODE | same editor, same tool |
| 20 | Image canvas. Use the tool rail to choose a tool; arrow keys nudge the selected layer. | many / occasional | CODE | same editor, same tool |
| 21 | Zoom out | many / occasional | CODE | same editor, same tool |
| 22 | 25% | many / occasional | CODE | same editor, same tool |
| 23 | 50% | many / occasional | CODE | same editor, same tool |
| 24 | 100% | many / occasional | CODE | same editor, same tool |
| 25 | 200% | many / occasional | CODE | same editor, same tool |
| 26 | Zoom in | many / occasional | CODE | same editor, same tool |
| 27 | Fit to screen | many / occasional | CODE | same editor, same tool |
| 28 | ASPECT RATIO | many / occasional | CODE | same editor, same tool |
| 29 | Free | many / occasional | CODE | same editor, same tool |
| 30 | Original | many / occasional | CODE | same editor, same tool |
| 31 | 1:1 | many / occasional | CODE | same editor, same tool |
| 32 | 4:3 | many / occasional | CODE | same editor, same tool |
| 33 | 3:2 | many / occasional | CODE | same editor, same tool |
| 34 | 16:9 | many / occasional | CODE | same editor, same tool |
| 35 | 4:5 | many / occasional | CODE | same editor, same tool |
| 36 | 9:16 | many / occasional | CODE | same editor, same tool |
| 37 | ROTATE & FLIP | many / occasional | CODE | same editor, same tool |
| 38 | Rotate left 90° | many / occasional | CODE | same editor, same tool |
| 39 | Rotate right 90° | many / occasional | CODE | same editor, same tool |
| 40 | Flip horizontal | many / occasional | CODE | same editor, same tool |
| 41 | Flip vertical | many / occasional | CODE | same editor, same tool |
| 42 | Straighten | many / occasional | CODE | same editor, same tool |
| 43 | PERSPECTIVE | many / occasional | CODE | same editor, same tool |
| 44 | Vertical | many / occasional | CODE | same editor, same tool |
| 45 | Horizontal | many / occasional | CODE | same editor, same tool |
| 46 | Reset | many / occasional | CODE | same editor, same tool |
| 47 | Done | many / occasional | CODE | same editor, same tool |

### Tool pages: IMAGE DIMENSIONS (/tools/image-dimensions/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE DIMENSIONS: page itself (tool entry) | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 2 | Close | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 3 | Remove metadata & download | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |

### Tool pages: IMAGE EFFECTS (/tools/image-effects/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE EFFECTS: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Duotone preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Shadows | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Highlights | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 35 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: IMAGE FILTERS (/tools/image-filters/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE FILTERS: page itself (tool entry) | many / frequent | CODE | same editor, same tool |
| 2 | Undo | many / frequent | CODE | same editor, same tool |
| 3 | Redo | many / frequent | CODE | same editor, same tool |
| 4 | Save | many / frequent | CODE | same editor, same tool |
| 5 | Export | many / frequent | CODE | same editor, same tool |
| 6 | Select & move | many / occasional | CODE | same editor, same tool |
| 7 | Crop, rotate & perspective | many / occasional | CODE | same editor, same tool |
| 8 | Adjust | many / occasional | CODE | same editor, same tool |
| 9 | Filters | many / occasional | CODE | same editor, same tool |
| 10 | Text | many / occasional | CODE | same editor, same tool |
| 11 | Rectangle | many / occasional | CODE | same editor, same tool |
| 12 | Ellipse | many / occasional | CODE | same editor, same tool |
| 13 | Arrow | many / occasional | CODE | same editor, same tool |
| 14 | Line | many / occasional | CODE | same editor, same tool |
| 15 | Brush | many / occasional | CODE | same editor, same tool |
| 16 | Eraser | many / occasional | CODE | same editor, same tool |
| 17 | Frame & border | many / occasional | CODE | same editor, same tool |
| 18 | Layers | many / occasional | CODE | same editor, same tool |
| 19 | Add image layer | many / occasional | CODE | same editor, same tool |
| 20 | Image canvas. Use the tool rail to choose a tool; arrow keys nudge the selected layer. | many / occasional | CODE | same editor, same tool |
| 21 | Zoom out | many / occasional | CODE | same editor, same tool |
| 22 | 25% | many / occasional | CODE | same editor, same tool |
| 23 | 50% | many / occasional | CODE | same editor, same tool |
| 24 | 100% | many / occasional | CODE | same editor, same tool |
| 25 | 200% | many / occasional | CODE | same editor, same tool |
| 26 | Zoom in | many / occasional | CODE | same editor, same tool |
| 27 | Fit to screen | many / occasional | CODE | same editor, same tool |
| 28 | FILTERS | many / occasional | CODE | same editor, same tool |
| 29 | Original | many / occasional | CODE | same editor, same tool |
| 30 | Cinematic | many / occasional | CODE | same editor, same tool |
| 31 | Warm | many / occasional | CODE | same editor, same tool |
| 32 | Cool | many / occasional | CODE | same editor, same tool |
| 33 | Vintage | many / occasional | CODE | same editor, same tool |
| 34 | Noir | many / occasional | CODE | same editor, same tool |
| 35 | Fade | many / occasional | CODE | same editor, same tool |
| 36 | Dramatic | many / occasional | CODE | same editor, same tool |
| 37 | Mono | many / occasional | CODE | same editor, same tool |
| 38 | Sepia | many / occasional | CODE | same editor, same tool |
| 39 | Film | many / occasional | CODE | same editor, same tool |
| 40 | Matte | many / occasional | CODE | same editor, same tool |

### Tool pages: IMAGE FLIPPER (/tools/image-flip/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE FLIPPER: page itself (tool entry) | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 2 | Reset | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 3 | Add | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 4 | Export | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 5 | Preview of the first image | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 6 | ROTATE & FLIP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 7 | Rotate left | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 8 | Rotate right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 9 | Flip horizontally | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 10 | Flip vertically | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 11 | CROP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 12 | Original | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 13 | 1:1 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 14 | 4:5 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 15 | 4:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 16 | 3:2 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 17 | 16:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 18 | 9:16 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 19 | 2:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 20 | 21:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 21 | Circle | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 22 | FRAME | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 23 | Rounded corners | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 24 | Border | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 25 | Padding | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 26 | Shadow | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 27 | Transparent background | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 28 | EXPORT | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 29 | PNG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 30 | JPG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 31 | WebP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |

### Tool pages: IMAGE METADATA (/tools/image-metadata/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE METADATA: page itself (tool entry) | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 2 | Close | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 3 | Remove metadata & download | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 4 | Copy coordinates | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 5 | CAMERA | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 6 | DATE & TIME | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 7 | LOCATION | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 8 | SOFTWARE & AUTHOR | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 9 | IMAGE | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 10 | OTHER FIELDS (N) | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |

### Tool pages: IMAGE OPTIMIZER (/tools/image-optimizer/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE OPTIMIZER: page itself (tool entry) | many / frequent | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 2 | Close | many / frequent | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 3 | Download | many / frequent | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 4 | Comparison divider | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 5 | RESULT | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 6 | SETTINGS | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 7 | JPEG | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 8 | WebP | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 9 | AVIF | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 10 | Same | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 11 | Quality | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 12 | Original | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 13 | 4096 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 14 | 2560 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 15 | 1920 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 16 | 1280 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |
| 17 | 800 | many / occasional | CODE | Export dialog (quality, size estimate, target file size, dimensions); View > Compare for before/after |

### Tool pages: PALETTE FROM IMAGE (/tools/image-palette/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PALETTE FROM IMAGE: page itself (tool entry) | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 2 | Close | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 3 | Copy CSS | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 4 | Colors | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 5 | HEX | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 6 | RGB | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 7 | HSL | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |
| 8 | Colour swatch (share % + hex, click copies) | few / occasional | CODE | Colour picker > Palette from image (2–16, %, copy HEX/CSS); Name these colours (Claude) |

### Tool pages: PIXELATE (/tools/image-pixelate/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PIXELATE: page itself (tool entry) | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 2 | Undo | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 3 | Redo | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 4 | Close | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 5 | Export | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 6 | Select & move | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 7 | Blur | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 8 | Pixelate | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 9 | Black box | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 10 | Image canvas. Use the tool rail to choose a tool; arrow keys nudge the selected layer. | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 11 | HOW IT WORKS | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 12 | AREAS (N) | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |

### Tool pages: BLUR & REDACT (/tools/image-redact/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BLUR & REDACT: page itself (tool entry) | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 2 | Undo | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 3 | Redo | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 4 | Close | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 5 | Export | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 6 | Select & move | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 7 | Blur | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 8 | Pixelate | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 9 | Black box | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 10 | Image canvas. Use the tool rail to choose a tool; arrow keys nudge the selected layer. | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 11 | HOW IT WORKS | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |
| 12 | AREAS (N) | many / occasional | CODE | Blur & redact tool (X): Blur / Pixelate / Black box areas as layers; Find sensitive areas (Claude) |

### Tool pages: IMAGE RESIZER (/tools/image-resize/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE RESIZER: page itself (tool entry) | many / frequent | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 2 | Close | many / frequent | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 3 | Download | many / frequent | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 4 | SIZE | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 5 | Pixels | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 6 | Percent | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 7 | Width | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 8 | Unlock aspect ratio | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 9 | Height | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 10 | 25% | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 11 | 50% | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 12 | 75% | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 13 | Original | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 14 | PRESETS | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 15 | 4K 3840×2160 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 16 | 1080p 1920×1080 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 17 | 720p 1280×720 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 18 | Square 1080×1080 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 19 | Portrait 4:5 1080×1350 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 20 | Story 9:16 1080×1920 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 21 | OG image 1200×630 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 22 | Avatar 512×512 | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 23 | OUTPUT | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 24 | Same | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 25 | PNG | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 26 | JPEG | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 27 | WebP | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |
| 28 | Quality | many / occasional | CODE | Image > Resize… (px/percent, lock, presets, resampling) and Export dimensions |

### Tool pages: IMAGE ROTATOR (/tools/image-rotate/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE ROTATOR: page itself (tool entry) | many / frequent | CODE | same editor, same tool |
| 2 | Undo | many / frequent | CODE | same editor, same tool |
| 3 | Redo | many / frequent | CODE | same editor, same tool |
| 4 | Save | many / frequent | CODE | same editor, same tool |
| 5 | Export | many / frequent | CODE | same editor, same tool |
| 6 | Select & move | many / occasional | CODE | same editor, same tool |
| 7 | Crop, rotate & perspective | many / occasional | CODE | same editor, same tool |
| 8 | Adjust | many / occasional | CODE | same editor, same tool |
| 9 | Filters | many / occasional | CODE | same editor, same tool |
| 10 | Text | many / occasional | CODE | same editor, same tool |
| 11 | Rectangle | many / occasional | CODE | same editor, same tool |
| 12 | Ellipse | many / occasional | CODE | same editor, same tool |
| 13 | Arrow | many / occasional | CODE | same editor, same tool |
| 14 | Line | many / occasional | CODE | same editor, same tool |
| 15 | Brush | many / occasional | CODE | same editor, same tool |
| 16 | Eraser | many / occasional | CODE | same editor, same tool |
| 17 | Frame & border | many / occasional | CODE | same editor, same tool |
| 18 | Layers | many / occasional | CODE | same editor, same tool |
| 19 | Add image layer | many / occasional | CODE | same editor, same tool |
| 20 | Image canvas. Use the tool rail to choose a tool; arrow keys nudge the selected layer. | many / occasional | CODE | same editor, same tool |
| 21 | Zoom out | many / occasional | CODE | same editor, same tool |
| 22 | 25% | many / occasional | CODE | same editor, same tool |
| 23 | 50% | many / occasional | CODE | same editor, same tool |
| 24 | 100% | many / occasional | CODE | same editor, same tool |
| 25 | 200% | many / occasional | CODE | same editor, same tool |
| 26 | Zoom in | many / occasional | CODE | same editor, same tool |
| 27 | Fit to screen | many / occasional | CODE | same editor, same tool |
| 28 | ASPECT RATIO | many / occasional | CODE | same editor, same tool |
| 29 | Free | many / occasional | CODE | same editor, same tool |
| 30 | Original | many / occasional | CODE | same editor, same tool |
| 31 | 1:1 | many / occasional | CODE | same editor, same tool |
| 32 | 4:3 | many / occasional | CODE | same editor, same tool |
| 33 | 3:2 | many / occasional | CODE | same editor, same tool |
| 34 | 16:9 | many / occasional | CODE | same editor, same tool |
| 35 | 4:5 | many / occasional | CODE | same editor, same tool |
| 36 | 9:16 | many / occasional | CODE | same editor, same tool |
| 37 | ROTATE & FLIP | many / occasional | CODE | same editor, same tool |
| 38 | Rotate left 90° | many / occasional | CODE | same editor, same tool |
| 39 | Rotate right 90° | many / occasional | CODE | same editor, same tool |
| 40 | Flip horizontal | many / occasional | CODE | same editor, same tool |
| 41 | Flip vertical | many / occasional | CODE | same editor, same tool |
| 42 | Straighten | many / occasional | CODE | same editor, same tool |
| 43 | PERSPECTIVE | many / occasional | CODE | same editor, same tool |
| 44 | Vertical | many / occasional | CODE | same editor, same tool |
| 45 | Horizontal | many / occasional | CODE | same editor, same tool |
| 46 | Reset | many / occasional | CODE | same editor, same tool |
| 47 | Done | many / occasional | CODE | same editor, same tool |

### Tool pages: IMAGE SPLITTER (/tools/image-split/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE SPLITTER: page itself (tool entry) | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 2 | Close | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 3 | Download N tiles | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 4 | GRID | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 5 | 3 × 1 | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 6 | 2 × 2 | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 7 | 3 × 3 | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 8 | 1 × 2 | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 9 | 4 × 4 | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 10 | Columns | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 11 | Rows | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 12 | OUTPUT | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 13 | PNG | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 14 | JPEG | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |
| 15 | WebP | few / occasional | CODE | File > Export as > Tiles… (rows × columns, PNG/JPEG/WebP, ZIP) |

### Tool pages: IMAGE TO ASCII ART (/tools/image-to-ascii/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE TO ASCII ART: page itself (tool entry) | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 2 | New image | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 3 | Export PNG | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 4 | CHARACTERS | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 5 | Width | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 6 | Standard: .:-=+*#%@ Detailed: .'`^\ | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 7 | Light text on dark background | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 8 | Colour (HTML and PNG) | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 9 | EXPORT | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 10 | Copy text | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 11 | Text file | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |
| 12 | HTML | few / occasional | CODE | File > Export as > ASCII art… (width, 3 character sets, invert, copy, .txt) |

### Tool pages: IMAGE TO BASE64 (/tools/image-to-base64/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE TO BASE64: page itself (tool entry) | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 2 | Text | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 3 | File | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 4 | FILE → BASE64 | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 5 | PHOTOA.JPG | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 6 | Copy Base64 | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 7 | Download as text | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 8 | Clear | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 9 | Base64 | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 10 | Data URL | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 11 | Base64URL | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 12 | Base64 output | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 13 | BASE64 → FILE | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 14 | BASE64 OR DATA URL | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 15 | Base64 to decode into a file | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |
| 16 | Download decoded file | few / occasional | CODE | File > Export as > Base64 data URL… (PNG/JPEG/WebP, copy URL / <img> / CSS, .txt) |

### Tool pages: IMAGE TO ICO (/tools/image-to-ico/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE TO ICO: page itself (tool entry) | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 2 | Start over | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 3 | Download .ico | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 4 | 16 pixel icon | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 5 | 32 pixel icon | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 6 | 48 pixel icon | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 7 | 96 pixel icon | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 8 | 180 pixel icon | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 9 | SOURCE | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 10 | Image | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 11 | Letter / emoji | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 12 | Choose another image | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 13 | SHAPE | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 14 | Square | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 15 | Rounded | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 16 | Circle | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 17 | Padding | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 18 | Fill background | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 19 | SIZES IN THE .ICO | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 20 | 16px | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 21 | 24px | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 22 | 32px | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 23 | 48px | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 24 | 64px | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 25 | 128px | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |
| 26 | 256px | few / occasional | CODE | File > Export as > Icons… (ICO file 16–256) |

### Tool pages: ROTATE, FLIP & CROP (BATCH) (/tools/image-transform/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | ROTATE, FLIP & CROP (BATCH): page itself (tool entry) | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 2 | Reset | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 3 | Add | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 4 | Export | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 5 | Preview of the first image | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 6 | ROTATE & FLIP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 7 | Rotate left | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 8 | Rotate right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 9 | Flip horizontally | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 10 | Flip vertically | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 11 | CROP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 12 | Original | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 13 | 1:1 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 14 | 4:5 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 15 | 4:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 16 | 3:2 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 17 | 16:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 18 | 9:16 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 19 | 2:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 20 | 21:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 21 | Circle | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 22 | FRAME | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 23 | Rounded corners | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 24 | Border | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 25 | Padding | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 26 | Shadow | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 27 | Transparent background | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 28 | EXPORT | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 29 | PNG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 30 | JPG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 31 | WebP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |

### Tool pages: IMAGE VIEWER (/tools/image-viewer/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE VIEWER: page itself (tool entry) | many / occasional | OUT OF SCOPE | multi-image viewer; zoom, fit and checkerboard exist in the editor (open QA r1 item: no flip-through viewer) |
| 2 | Zoom out | many / occasional | CODE | zoom bar / View menu |
| 3 | 100% | many / occasional | CODE | zoom bar / View menu |
| 4 | Zoom in | many / occasional | CODE | zoom bar / View menu |
| 5 | ▦ | many / occasional | OUT OF SCOPE | multi-image viewer; zoom, fit and checkerboard exist in the editor (open QA r1 item: no flip-through viewer) |
| 6 | Light | many / occasional | OUT OF SCOPE | multi-image viewer; zoom, fit and checkerboard exist in the editor (open QA r1 item: no flip-through viewer) |
| 7 | Dark | many / occasional | OUT OF SCOPE | multi-image viewer; zoom, fit and checkerboard exist in the editor (open QA r1 item: no flip-through viewer) |
| 8 | Full screen | many / occasional | OUT OF SCOPE | multi-image viewer; zoom, fit and checkerboard exist in the editor (open QA r1 item: no flip-through viewer) |
| 9 | Add | many / occasional | OUT OF SCOPE | multi-image viewer; zoom, fit and checkerboard exist in the editor (open QA r1 item: no flip-through viewer) |
| 10 | Close all | many / occasional | OUT OF SCOPE | multi-image viewer; zoom, fit and checkerboard exist in the editor (open QA r1 item: no flip-through viewer) |

### Tool pages: IMAGE WATERMARK (/tools/image-watermark/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGE WATERMARK: page itself (tool entry) | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 2 | Clear | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 3 | Download | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 4 | Watermark preview | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 5 | TEXT | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 6 | Watermark text | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 7 | Color | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 8 | Size | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 9 | Opacity | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 10 | Regular | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 11 | Bold | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 12 | Black | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 13 | Drop shadow | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 14 | PLACEMENT | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 15 | top left | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 16 | center | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 17 | top right | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 18 | bottom left | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 19 | tile | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 20 | bottom right | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 21 | OUTPUT | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 22 | Same | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 23 | JPEG | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 24 | PNG | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 25 | WebP | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |
| 26 | Add images (N) | many / occasional | CODE | Image > Watermark… (text, colour, size, opacity, weight, shadow, 7 places + tile, angle); batch via File > Batch with 'Apply this photo's edits' |

### Tool pages: IMAGES TO PDF (/tools/images-to-pdf/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | IMAGES TO PDF: page itself (tool entry) | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 2 | PDF | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 3 | Add images | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 4 | Create PDF | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 5 | Move up | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 6 | Move down | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 7 | Remove | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 8 | PAGE SETUP | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 9 | A4 | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 10 | Letter | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 11 | Legal | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 12 | A5 | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 13 | Fit image | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 14 | Auto | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 15 | Portrait | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 16 | Landscape | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 17 | Fit inside | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 18 | Fill page | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 19 | Margin | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 20 | Image quality | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |

### Tool pages: INVERT COLORS (/tools/invert-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | INVERT COLORS: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Invert preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: JPG TO PNG (/tools/jpg-to-png/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | JPG TO PNG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: JPG TO WEBP (/tools/jpg-to-webp/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | JPG TO WEBP: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | Quality | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 12 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: LAPTOP MOCKUP (/tools/laptop-mockup/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | LAPTOP MOCKUP: page itself (tool entry) | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 2 | Undo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 3 | Redo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 4 | New | many / occasional | CODE | File > Open / New |
| 5 | Export | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 6 | Design | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 7 | Select & move | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 8 | Arrow | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 9 | Text | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 10 | Box | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 11 | Highlight | many / occasional | CODE | Rectangle with fill colour and opacity |
| 12 | Redact | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 13 | Pixelate | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 14 | Screenshot preview | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 15 | BACKGROUND | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 16 | Gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 17 | Solid | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 18 | Blur | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 19 | None | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 20 | Dusk gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 21 | Ocean gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 22 | Ember gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 23 | Mint gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 24 | Slate gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 25 | Aurora gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 26 | Start color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 27 | End color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 28 | Angle | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 29 | FRAME | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 30 | macOS | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 31 | Windows | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 32 | Browser | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 33 | Phone | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 34 | Laptop | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 35 | Dark | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 36 | Light | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 37 | Corner radius | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 38 | LAYOUT | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 39 | Padding | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 40 | Shadow | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 41 | Auto | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 42 | 16:9 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 43 | 4:3 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 44 | 1:1 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 45 | 4:5 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 46 | 9:16 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 47 | PERSPECTIVE | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 48 | Rotate | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 49 | Tilt vertical | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 50 | Tilt horizontal | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |

### Tool pages: MACOS WINDOW FRAME (/tools/macos-window-frame/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | MACOS WINDOW FRAME: page itself (tool entry) | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 2 | Undo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 3 | Redo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 4 | New | many / occasional | CODE | File > Open / New |
| 5 | Export | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 6 | Design | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 7 | Select & move | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 8 | Arrow | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 9 | Text | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 10 | Box | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 11 | Highlight | many / occasional | CODE | Rectangle with fill colour and opacity |
| 12 | Redact | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 13 | Pixelate | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 14 | Screenshot preview | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 15 | BACKGROUND | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 16 | Gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 17 | Solid | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 18 | Blur | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 19 | None | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 20 | Dusk gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 21 | Ocean gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 22 | Ember gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 23 | Mint gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 24 | Slate gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 25 | Aurora gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 26 | Start color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 27 | End color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 28 | Angle | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 29 | FRAME | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 30 | macOS | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 31 | Windows | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 32 | Browser | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 33 | Phone | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 34 | Laptop | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 35 | Dark | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 36 | Light | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 37 | Corner radius | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 38 | LAYOUT | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 39 | Padding | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 40 | Shadow | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 41 | Auto | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 42 | 16:9 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 43 | 4:3 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 44 | 1:1 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 45 | 4:5 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 46 | 9:16 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 47 | PERSPECTIVE | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 48 | Rotate | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 49 | Tilt vertical | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 50 | Tilt horizontal | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |

### Tool pages: MEME GENERATOR (/tools/meme-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | MEME GENERATOR: page itself (tool entry) | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 2 | New image | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 3 | Export | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 4 | Captioned image preview | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 5 | STYLE | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 6 | Meme | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 7 | Caption bar | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 8 | Text | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 9 | TEXT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 10 | UPPERCASE | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 11 | FONT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 12 | Impact (meme) Sans Serif Mono Handwritten | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 13 | Size | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 14 | Text colour | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 15 | Outline | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 16 | Outline colour | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 17 | EXPORT | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 18 | JPG | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |
| 19 | PNG | many / occasional | CODE | Text tool: Meme preset, Caption bar (text, above/below, colours, font, size, UPPERCASE); Text layers anywhere |

### Tool pages: MESH GRADIENT GENERATOR (/tools/mesh-gradient-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | MESH GRADIENT GENERATOR: page itself (tool entry) | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 2 | DESIGN | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 3 | JPG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 4 | PNG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 5 | Generated background preview | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 6 | STYLE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 7 | Solid Linear gradient Radial gradient Mesh gradient Noise / grain Dots Grid Stripes Diagonal lines Checkerboar | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 8 | Shuffle | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 9 | COLORS | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 10 | Palette 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 11 | Palette 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 12 | Palette 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 13 | Palette 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 14 | Palette 5 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 15 | Palette 6 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 16 | Background | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 17 | Remove color 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 18 | Color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 19 | Remove color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 20 | Color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 21 | Remove color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 22 | Color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 23 | Remove color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 24 | Add color | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 25 | SIZE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 26 | Size preset | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 27 | Width | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 28 | Height | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |

### Tool pages: NOISE TEXTURE GENERATOR (/tools/noise-texture-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | NOISE TEXTURE GENERATOR: page itself (tool entry) | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 2 | DESIGN | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 3 | JPG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 4 | PNG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 5 | Generated background preview | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 6 | STYLE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 7 | Solid Linear gradient Radial gradient Mesh gradient Noise / grain Dots Grid Stripes Diagonal lines Checkerboar | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 8 | Weight | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 9 | Shuffle | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 10 | COLORS | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 11 | Palette 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 12 | Palette 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 13 | Palette 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 14 | Palette 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 15 | Palette 5 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 16 | Palette 6 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 17 | Background | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 18 | Remove color 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 19 | Color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 20 | Remove color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 21 | Color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 22 | Remove color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 23 | Color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 24 | Remove color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 25 | Add color | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 26 | SIZE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 27 | Size preset | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 28 | Width | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 29 | Height | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |

### Tool pages: PATTERN GENERATOR (/tools/pattern-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PATTERN GENERATOR: page itself (tool entry) | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 2 | DESIGN | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 3 | Copy CSS | few / occasional | CODE | gradient dialog: Copy CSS |
| 4 | JPG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 5 | PNG | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 6 | Generated background preview | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 7 | STYLE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 8 | Solid Linear gradient Radial gradient Mesh gradient Noise / grain Dots Grid Stripes Diagonal lines Checkerboar | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 9 | Scale | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 10 | Weight | few / occasional | OUT OF SCOPE | pattern and noise textures are not built; gradients and mesh are (open QA r1 item, owner asked for the image tools) |
| 11 | COLORS | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 12 | Palette 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 13 | Palette 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 14 | Palette 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 15 | Palette 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 16 | Palette 5 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 17 | Palette 6 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 18 | Background | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 19 | Remove color 1 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 20 | Color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 21 | Remove color 2 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 22 | Color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 23 | Remove color 3 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 24 | Color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 25 | Remove color 4 | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 26 | Add color | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 27 | SIZE | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 28 | Size preset | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 29 | Width | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |
| 30 | Height | few / occasional | CODE | File > New > New gradient or background… (solid, linear, radial, conic, mesh; presets; up to 8 colours; size presets) |

### Tool pages: EXTRACT PDF IMAGES (/tools/pdf-images/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | EXTRACT PDF IMAGES: page itself (tool entry) | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 2 | PDF | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 3 | Close | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 4 | Download all as ZIP | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 5 | Download image-001.jpg | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 6 | Download image-002.jpg | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 7 | Download image-003.jpg | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 8 | Download image-004.jpg | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |

### Tool pages: PDF TO IMAGES (/tools/pdf-to-images/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PDF TO IMAGES: page itself (tool entry) | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 2 | PDF | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 3 | Close | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 4 | Convert N pages | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 5 | PNG (lossless) | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 6 | JPEG (smaller) | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 7 | WebP | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 8 | 72 DPI | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 9 | 150 DPI | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 10 | 200 DPI | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 11 | 300 DPI | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |
| 12 | Pages | few / occasional | OUT OF SCOPE | belongs to the PDF Editor app |

### Tool pages: PHONE MOCKUP (/tools/phone-mockup/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PHONE MOCKUP: page itself (tool entry) | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 2 | Undo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 3 | Redo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 4 | New | many / occasional | CODE | File > Open / New |
| 5 | Export | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 6 | Design | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 7 | Select & move | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 8 | Arrow | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 9 | Text | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 10 | Box | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 11 | Highlight | many / occasional | CODE | Rectangle with fill colour and opacity |
| 12 | Redact | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 13 | Pixelate | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 14 | Screenshot preview | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 15 | BACKGROUND | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 16 | Gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 17 | Solid | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 18 | Blur | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 19 | None | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 20 | Dusk gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 21 | Ocean gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 22 | Ember gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 23 | Mint gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 24 | Slate gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 25 | Aurora gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 26 | Start color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 27 | End color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 28 | Angle | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 29 | FRAME | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 30 | macOS | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 31 | Windows | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 32 | Browser | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 33 | Phone | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 34 | Laptop | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 35 | Dark | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 36 | Light | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 37 | Corner radius | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 38 | LAYOUT | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 39 | Padding | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 40 | Shadow | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 41 | Auto | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 42 | 16:9 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 43 | 4:3 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 44 | 1:1 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 45 | 4:5 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 46 | 9:16 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 47 | PERSPECTIVE | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 48 | Rotate | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 49 | Tilt vertical | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 50 | Tilt horizontal | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |

### Tool pages: PHOTO TO PENCIL SKETCH (/tools/photo-to-sketch/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PHOTO TO PENCIL SKETCH: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Pencil sketch preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Line strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: PIXELATE IMAGE (/tools/pixel-art-maker/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PIXELATE IMAGE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Pixelate preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Block size | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: PLACEHOLDER IMAGE GENERATOR (/tools/placeholder-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PLACEHOLDER IMAGE GENERATOR: page itself (tool entry) | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 2 | Download | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 3 | SIZE | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 4 | Custom Open Graph 1200×630 Full HD 1920×1080 Square 1080×1080 Story 1080×1920 Avatar 400×400 Card 800×600 Lead | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 5 | Width | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 6 | Height | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 7 | LOOK | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 8 | Text | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 9 | Background | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 10 | Text | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 11 | None | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 12 | Cross | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 13 | Grid | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 14 | FORMAT | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 15 | PNG | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 16 | JPG | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 17 | WebP | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 18 | SVG | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 19 | Copy SVG | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |
| 20 | Copy data URI | few / occasional | CODE | File > New > New placeholder image… (size, colours, text) |

### Tool pages: PNG TO JPG (/tools/png-to-jpg/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PNG TO JPG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | Quality | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | Background | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 12 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 13 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: PNG TO WEBP (/tools/png-to-webp/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | PNG TO WEBP: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | Quality | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 12 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: POSTERIZE IMAGE (/tools/posterize-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | POSTERIZE IMAGE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Posterize preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Levels | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: REMOVE SOLID BACKGROUND (/tools/remove-background/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | REMOVE SOLID BACKGROUND: page itself (tool entry) | many / occasional | CODE | Image > Remove background… (colour key) + Choose for me (Claude) |
| 2 | New image | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 3 | Hold for original | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 4 | Export PNG | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 5 | Background removal preview | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 6 | METHOD | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 7 | From edges | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 8 | Everywhere | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 9 | Green screen | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 10 | BACKGROUND COLOUR | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 11 | Pick from image | many / occasional | CODE | background colour field (eyedropper via the Colour picker tool); or Choose for me (Claude) |
| 12 | REFINE | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 13 | Tolerance | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 14 | Edge softness | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 15 | Remove colour fringe | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 16 | EXPORT | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 17 | Replace with a colour | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 18 | Export WebP | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |

### Tool pages: REMOVE METADATA (/tools/remove-metadata/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | REMOVE METADATA: page itself (tool entry) | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 2 | Clear | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |
| 3 | Download | many / occasional | CODE | File > Photo info (EXIF)… with lossless Remove metadata & download |

### Tool pages: REMOVE WHITE BACKGROUND (/tools/remove-white-background/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | REMOVE WHITE BACKGROUND: page itself (tool entry) | many / occasional | CODE | Image > Remove background… (colour key) + Choose for me (Claude) |
| 2 | New image | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 3 | Hold for original | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 4 | Export PNG | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 5 | Background removal preview | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 6 | METHOD | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 7 | From edges | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 8 | Everywhere | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 9 | Green screen | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 10 | BACKGROUND COLOUR | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 11 | Pick from image | many / occasional | CODE | background colour field (eyedropper via the Colour picker tool); or Choose for me (Claude) |
| 12 | Auto | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 13 | REFINE | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 14 | Tolerance | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 15 | Edge softness | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 16 | Remove colour fringe | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 17 | EXPORT | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 18 | Replace with a colour | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 19 | Export WebP | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |

### Tool pages: ROUNDED CORNERS (/tools/rounded-corners/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | ROUNDED CORNERS: page itself (tool entry) | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 2 | Reset | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 3 | Add | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 4 | Export | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 5 | Preview of the first image | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 6 | ROTATE & FLIP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 7 | Rotate left | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 8 | Rotate right | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 9 | Flip horizontally | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 10 | Flip vertically | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 11 | CROP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 12 | Original | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 13 | 1:1 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 14 | 4:5 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 15 | 4:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 16 | 3:2 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 17 | 16:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 18 | 9:16 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 19 | 2:3 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 20 | 21:9 | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 21 | Circle | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 22 | FRAME | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 23 | Rounded corners | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 24 | Border | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 25 | Padding | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 26 | Shadow | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 27 | Transparent background | many / occasional | CODE | Frame & border (Border width/colour, corner radius, padding, shadow, background) |
| 28 | EXPORT | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 29 | PNG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 30 | JPG | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |
| 31 | WebP | many / occasional | CODE | Crop panel (ratios incl. 2:3, 21:9, Circle, Keep anchor) / rotate & flip; many files via Batch |

### Tool pages: STITCH IMAGES (SIDE BY SIDE) (/tools/screenshot-stitch-horizontal/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | STITCH IMAGES (SIDE BY SIDE): page itself (tool entry) | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 2 | Clear | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 3 | Download | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 4 | LAYOUT | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 5 | Side by side | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 6 | Stacked | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 7 | Match heights | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 8 | Top | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 9 | Center | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 10 | Bottom | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 11 | Gap | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 12 | Transparent background | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 13 | Background | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 14 | PNG | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 15 | JPEG | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 16 | WebP | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 17 | ORDER (N) | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 18 | Move up | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 19 | Move down | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 20 | Remove | many / occasional | CODE | File > Several images > Combine images… > Side by side |
| 21 | Add images | many / occasional | CODE | File > Several images > Combine images… > Side by side |

### Tool pages: STITCH SCREENSHOTS (VERTICAL) (/tools/screenshot-stitch-vertical/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | STITCH SCREENSHOTS (VERTICAL): page itself (tool entry) | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 2 | Clear | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 3 | Download | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 4 | LAYOUT | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 5 | Side by side | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 6 | Stacked | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 7 | Match widths | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 8 | Left | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 9 | Center | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 10 | Right | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 11 | Gap | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 12 | Transparent background | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 13 | Background | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 14 | PNG | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 15 | JPEG | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 16 | WebP | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 17 | ORDER (N) | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 18 | Move up | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 19 | Move down | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 20 | Remove | many / occasional | CODE | File > Several images > Combine images… > Stacked |
| 21 | Add images | many / occasional | CODE | File > Several images > Combine images… > Stacked |

### Tool pages: SCREENSHOT STUDIO (/tools/screenshot-studio/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | SCREENSHOT STUDIO: page itself (tool entry) | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 2 | Undo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 3 | Redo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 4 | New | many / occasional | CODE | File > Open / New |
| 5 | Export | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 6 | Design | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 7 | Select & move | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 8 | Arrow | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 9 | Text | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 10 | Box | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 11 | Highlight | many / occasional | CODE | Rectangle with fill colour and opacity |
| 12 | Redact | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 13 | Pixelate | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 14 | Screenshot preview | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 15 | BACKGROUND | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 16 | Gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 17 | Solid | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 18 | Blur | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 19 | None | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 20 | Dusk gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 21 | Ocean gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 22 | Ember gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 23 | Mint gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 24 | Slate gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 25 | Aurora gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 26 | Start color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 27 | End color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 28 | Angle | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 29 | FRAME | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 30 | macOS | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 31 | Windows | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 32 | Browser | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 33 | Phone | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 34 | Laptop | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 35 | Dark | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 36 | Light | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 37 | Corner radius | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 38 | LAYOUT | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 39 | Padding | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 40 | Shadow | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 41 | Auto | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 42 | 16:9 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 43 | 4:3 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 44 | 1:1 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 45 | 4:5 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 46 | 9:16 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 47 | PERSPECTIVE | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 48 | Rotate | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 49 | Tilt vertical | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 50 | Tilt horizontal | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |

### Tool pages: SEPIA FILTER (/tools/sepia-filter/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | SEPIA FILTER: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Sepia preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: SHARPEN IMAGE (/tools/sharpen-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | SHARPEN IMAGE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Sharpen preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: SIGNATURE EXTRACTOR (/tools/signature-extractor/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | SIGNATURE EXTRACTOR: page itself (tool entry) | many / occasional | CODE | Image > Remove background… (colour key) + Choose for me (Claude) |
| 2 | New image | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 3 | Hold for original | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 4 | Export PNG | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 5 | Background removal preview | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 6 | METHOD | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 7 | From edges | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 8 | Everywhere | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 9 | Green screen | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 10 | BACKGROUND COLOUR | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 11 | Pick from image | many / occasional | CODE | background colour field (eyedropper via the Colour picker tool); or Choose for me (Claude) |
| 12 | REFINE | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 13 | Tolerance | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 14 | Edge softness | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 15 | Remove colour fringe | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 16 | EXPORT | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 17 | Replace with a colour | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |
| 18 | Export WebP | many / occasional | CODE | Image > Remove background… (From edges / Everywhere / Green screen, tolerance, softness, fringe); colour via Image > Background fill |

### Tool pages: SOLARIZE (/tools/solarize-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | SOLARIZE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Solarize preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Threshold | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: SPRITE SHEET GENERATOR (/tools/sprite-sheet-generator/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | SPRITE SHEET GENERATOR: page itself (tool entry) | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 2 | Clear | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 3 | Download ZIP | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 4 | Sprite sheet preview | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 5 | CSS | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 6 | JSON | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 7 | Copy | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 8 | LAYOUT | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 9 | Uniform grid | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 10 | Packed rows | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 11 | Columns (0 = auto) | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 12 | Padding | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 13 | CSS | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 14 | Class prefix | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 15 | SPRITES (N) | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |
| 16 | Add images | few / occasional | CODE | File > Several images > Combine images… > Grid + Copy sprite CSS |

### Tool pages: SVG TO PNG (/tools/svg-to-png/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | SVG TO PNG: page itself (tool entry) | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 2 | DESIGN | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 3 | Close | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 4 | Copy SVG | few / occasional | OUT OF SCOPE | SVG code editing/optimising is not photo editing |
| 5 | Export SVG | few / occasional | OUT OF SCOPE | SVG code editing/optimising is not photo editing |
| 6 | Preview | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 7 | Code | few / occasional | OUT OF SCOPE | SVG code editing/optimising is not photo editing |
| 8 | Transparent | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 9 | Light | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 10 | Dark | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 11 | INSPECT | few / occasional | OUT OF SCOPE | SVG code editing/optimising is not photo editing |
| 12 | Element breakdown | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 13 | OPTIMIZE | few / occasional | OUT OF SCOPE | SVG code editing/optimising is not photo editing |
| 14 | Remove comments | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 15 | Remove <metadata> | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 16 | Remove <title>/<desc> | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 17 | Remove editor data (Inkscape, Figma…) | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 18 | Remove empty groups | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 19 | Collapse whitespace | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 20 | Remove width/height (keep viewBox) | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 21 | Off | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 22 | 1 | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 23 | 2 | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 24 | 3 | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 25 | 5 | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 26 | EXPORT PNG | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 27 | 1× | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 28 | 2× | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 29 | 3× | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 30 | 4× | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 31 | 8× | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 32 | Custom width (px) | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |
| 33 | Download PNG | few / occasional | CODE | open SVG at 1×–8× or a custom width; export PNG |

### Tool pages: LETTER / EMOJI FAVICON (/tools/text-favicon/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | LETTER / EMOJI FAVICON: page itself (tool entry) | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 2 | Start over | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 3 | Download ZIP | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 4 | 16 pixel icon | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 5 | 32 pixel icon | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 6 | 48 pixel icon | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 7 | 96 pixel icon | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 8 | 180 pixel icon | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 9 | Copy | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 10 | Manifest | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 11 | SOURCE | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 12 | Image | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 13 | Letter / emoji | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 14 | Text | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 15 | Text colour | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 16 | Weight | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 17 | SHAPE | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 18 | Square | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 19 | Rounded | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 20 | Circle | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 21 | Padding | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 22 | Background | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 23 | WEB APP MANIFEST | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |
| 24 | Site name | few / occasional | CODE | File > New > New blank image + Text (letters or emoji) + File > Export as > Icons… |

### Tool pages: BLACK & WHITE THRESHOLD (/tools/threshold-image/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | BLACK & WHITE THRESHOLD: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Threshold (black & white) preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Threshold | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: VIGNETTE (/tools/vignette-effect/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | VIGNETTE: page itself (tool entry) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 2 | New image | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 3 | Hold for original | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 4 | Export | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 5 | Vignette preview | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 6 | EFFECT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 7 | Grayscale | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 8 | Sepia | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 9 | Invert | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 10 | Duotone | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 11 | Posterize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 12 | Threshold (black & white) | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 13 | Emboss | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 14 | Edge detection | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 15 | Pencil sketch | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 16 | Halftone dots | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 17 | Pixelate | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 18 | Colorize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 19 | Vignette | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 20 | Film grain | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 21 | Gamma | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 22 | Sharpen | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 23 | Blur | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 24 | Solarize | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 25 | Brightness & contrast | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 26 | Hue shift | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 27 | Warm / cool | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 28 | ADJUST | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 29 | Size | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 30 | Strength | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 31 | EXPORT | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 32 | PNG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 33 | JPG | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |
| 34 | WebP | many / occasional | CODE | Filters & effects > Effects (21 effects, parameter + strength; defaults always change the picture) |

### Tool pages: WEBCAM PHOTO (/tools/webcam-photo/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | WEBCAM PHOTO: page itself (tool entry) | few / occasional | REMOVED | owner decision: camera photo deleted |
| 2 | MEDIA | few / occasional | REMOVED | owner decision: camera photo deleted |
| 3 | Take photo | few / occasional | REMOVED | owner decision: camera photo deleted |
| 4 | Screen | few / occasional | REMOVED | owner decision: camera photo deleted |
| 5 | Webcam | few / occasional | REMOVED | owner decision: camera photo deleted |
| 6 | Voice | few / occasional | REMOVED | owner decision: camera photo deleted |
| 7 | Photo | few / occasional | REMOVED | owner decision: camera photo deleted |
| 8 | Mirror preview | few / occasional | REMOVED | owner decision: camera photo deleted |
| 9 | Start camera | few / occasional | REMOVED | owner decision: camera photo deleted |

### Tool pages: WEBP TO JPG (/tools/webp-to-jpg/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | WEBP TO JPG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | Quality | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | Background | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 12 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 13 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: WEBP TO PNG (/tools/webp-to-png/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | WEBP TO PNG: page itself (tool entry) | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 2 | Add | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 3 | Convert 1 image | many / frequent | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 4 | OUTPUT FORMAT | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 5 | PNG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 6 | JPEG | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 7 | WebP | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 8 | AVIF | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 9 | RESIZE | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 10 | FILE NAMES | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |
| 11 | Suffix | many / occasional | CODE | Export dialog formats (transparency kept in PNG/WebP) and File > Several images > Batch process |

### Tool pages: WINDOWS WINDOW FRAME (/tools/windows-window-frame/)

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | WINDOWS WINDOW FRAME: page itself (tool entry) | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 2 | Undo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 3 | Redo | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 4 | New | many / occasional | CODE | File > Open / New |
| 5 | Export | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 6 | Design | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 7 | Select & move | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 8 | Arrow | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 9 | Text | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 10 | Box | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 11 | Highlight | many / occasional | CODE | Rectangle with fill colour and opacity |
| 12 | Redact | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 13 | Pixelate | many / occasional | CODE | the editor's own tool rail (Arrow, Text, Rectangle, Blur & redact) |
| 14 | Screenshot preview | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 15 | BACKGROUND | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 16 | Gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 17 | Solid | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 18 | Blur | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 19 | None | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 20 | Dusk gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 21 | Ocean gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 22 | Ember gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 23 | Mint gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 24 | Slate gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 25 | Aurora gradient | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 26 | Start color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 27 | End color | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 28 | Angle | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 29 | FRAME | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 30 | macOS | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 31 | Windows | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 32 | Browser | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 33 | Phone | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 34 | Laptop | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 35 | Dark | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 36 | Light | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 37 | Corner radius | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 38 | LAYOUT | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 39 | Padding | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 40 | Shadow | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 41 | Auto | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 42 | 16:9 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 43 | 4:3 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 44 | 1:1 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 45 | 4:5 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 46 | 9:16 | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 47 | PERSPECTIVE | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 48 | Rotate | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 49 | Tilt vertical | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |
| 50 | Tilt horizontal | many / occasional | CODE | Frame & border > Screenshot (window/device, background, layout, perspective) |

### Neighbour categories: Developer/Social category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | CODE TO IMAGE (/tools/code-to-image/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |

### Neighbour categories: Design category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | COLOR PICKER (/tools/color-tools/) | few / occasional | CODE | Colour picker tool (I): eyedropper, HEX/RGB/HSL/HSV, palette |
| 2 | PALETTE GENERATOR (/tools/palette-generator/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |
| 3 | GRADIENT GENERATOR (/tools/gradient-generator/) | few / occasional | CODE | File > New > New gradient or background…, Layer > Add gradient layer…, Image > Background fill… |
| 4 | SVG VIEWER (/tools/svg-tools/) | few / occasional | CODE | File > Open (SVG at a chosen pixel size, transparency kept) |
| 5 | SVG OPTIMIZER (/tools/svg-optimizer/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |
| 6 | SVG INSPECTOR (/tools/svg-inspector/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |
| 7 | CSS NOISE GENERATOR (/tools/css-noise-generator/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |

### Neighbour categories: Social category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | OPEN GRAPH IMAGE (1200×630) (/tools/og-image-maker/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 2 | SOCIAL IMAGE MAKER (/tools/social-image-maker/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 3 | SOCIAL IMAGE RESIZER (/tools/social-image-resizer/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 4 | INSTAGRAM POST (1080×1080) (/tools/instagram-post-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 5 | INSTAGRAM STORY (1080×1920) (/tools/instagram-story-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 6 | X / TWITTER POST IMAGE (1600×900) (/tools/x-post-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 7 | X / TWITTER HEADER (1500×500) (/tools/x-header-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 8 | LINKEDIN POST (1200×627) (/tools/linkedin-post-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 9 | LINKEDIN BANNER (1584×396) (/tools/linkedin-banner-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 10 | YOUTUBE THUMBNAIL (1280×720) (/tools/youtube-thumbnail-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 11 | YOUTUBE BANNER (2560×1440) (/tools/youtube-banner-image/) | few / occasional | CODE | Crop > Social sizes (14 presets, exact pixels) and Image > Social sizes |
| 12 | PROFILE PICTURE MAKER (/tools/profile-picture-maker/) | few / occasional | CODE | Crop > Circle + Social sizes > Profile picture |

### Neighbour categories: Utilities/Social category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | QR CODE GENERATOR (/tools/qr-generator/) | few / occasional | OUT OF SCOPE | owner decision: QR and barcode not included for now |

### Neighbour categories: Utilities category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | QR CODE SCANNER (/tools/qr-scanner/) | few / occasional | OUT OF SCOPE | owner decision: QR and barcode not included for now |
| 2 | BARCODE GENERATOR (/tools/barcode-generator/) | few / occasional | OUT OF SCOPE | owner decision: QR and barcode not included for now |
| 3 | WI-FI QR CODE (/tools/wifi-qr/) | few / occasional | OUT OF SCOPE | owner decision: QR and barcode not included for now |
| 4 | CONTACT QR CODE (VCARD) (/tools/vcard-qr/) | few / occasional | OUT OF SCOPE | owner decision: QR and barcode not included for now |
| 5 | EAN-13 BARCODE (/tools/ean-barcode/) | few / occasional | OUT OF SCOPE | owner decision: QR and barcode not included for now |
| 6 | UPC-A BARCODE (/tools/upc-barcode/) | few / occasional | OUT OF SCOPE | owner decision: QR and barcode not included for now |

### Neighbour categories: Security category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | EXIF VIEWER (/tools/exif-viewer/) | few / occasional | CODE | File > Photo info (EXIF)… view, GPS warning, lossless remove |
| 2 | EXIF REMOVER (/tools/exif-remover/) | few / occasional | CODE | File > Photo info (EXIF)… view, GPS warning, lossless remove |

### Neighbour categories: Media category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | VIDEO TO GIF (/tools/video-to-gif/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |
| 2 | VIDEO FRAME EXTRACTOR (/tools/video-frames/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |
| 3 | VIDEO THUMBNAILS (/tools/video-thumbnails/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |
| 4 | IMAGES TO GIF (/tools/gif-maker-media/) | few / occasional | CODE | File > Several images > Make an animated GIF… (QA r2: built since QA r1; this row had kept the old reason) |

### Neighbour categories: Utilities category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 7 | RANDOM COLOR GENERATOR (/tools/random-color/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |

### Neighbour categories: Design category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 8 | CONTRAST CHECKER (/tools/contrast-checker/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |
| 9 | CSS BLOB GENERATOR (/tools/css-blob-generator/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |

### Neighbour categories: Media category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 5 | SCREEN RECORDER (/tools/screen-recorder/) | few / occasional | REMOVED | owner decision: camera photo and screen recording deleted |

### Neighbour categories: Data category

| # | control | quadrant | status | in Photo Editor / reason |
|---|---|---|---|---|
| 1 | CSV CHARTS (/tools/csv-chart/) | few / occasional | OUT OF SCOPE | not photo editing (owner's neighbour list does not include it) |

## Quadrant-one test matrix

Every "many users + frequent" control, tested with real mouse/keyboard in the builder's suites (research/alt-src/photo-editor/qa-build). Result is the state of the final build.

| control (place) | status | entries tested | cases | result | bug found |
|---|---|---|---|---|---|
| Search everything ⌘K (Shell: Left sidebar (x 0-247, full height)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| Tool title (H1, upper-case, e.g. PHOTO EDITOR) (Shell: Tool header bar (x 248-1440, y 0-55, 56 px high)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| Tool actions (right): e.g. Undo · Redo · Save · Export / Close · Download / Add · Convert N images (Shell: Tool header bar (x 248-1440, y 0-55, 56 px high)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| DROP A PHOTO TO EDIT / DROP IMAGES … (title) + one-line explanation of accepted formats (Shell: Drop zone (empty state, centred card)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| Choose file(s) (Shell: Drop zone (empty state, centred card)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| Drag-and-drop a file anywhere on the card (Shell: Drop zone (empty state, centred card)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| Left: state text (e.g. "1600 × 1067 → 1067 × 1067 · 113 KB · 67%", "Open an image to start editing") (Shell: Status bar (bottom, y 873-900, 27 px)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| Search input (Shell: Command palette (⌘K, modal 720 wide at y 100)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| Results under TOOLS: icon, name, description, ↵ on the active row (Shell: Command palette (⌘K, modal 720 wide at y 100)) | CODE | click / key | start screen + editor, en/zh, light/dark | pass (layout.mjs, core1 open paths) | see defects table |
| DROP A PHOTO TO EDIT / "JPEG, PNG, WebP, AVIF, GIF, or paste a screenshot" (Photo Editor: Start screen (no file; card 830 wide, centred)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Choose file (727,511, 128x46; accept image/*,.heic,.avif, single file) (Photo Editor: Start screen (no file; card 830 wide, centred)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Undo (1078,11, 32x32) (Photo Editor: Header actions (y 11, right side)) | CODE | button + ⌘ key | empty / normal / 50 MP | pass (core4 undo/redo, core1 export, core4 save) | see defects table |
| Redo (1118,11, 32x32) (Photo Editor: Header actions (y 11, right side)) | CODE | button + ⌘ key | empty / normal / 50 MP | pass (core4 undo/redo, core1 export, core4 save) | see defects table |
| Export (1243,11, 92x32, black primary) (Photo Editor: Header actions (y 11, right side)) | CODE | button + ⌘ key | empty / normal / 50 MP | pass (core4 undo/redo, core1 export, core4 save) | see defects table |
| Select & move (Photo Editor: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules)) | CODE | button + key | each tool | pass (dead.mjs, core2, core3) | see defects table |
| Crop, rotate & perspective (Photo Editor: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules)) | CODE | button + key | each tool | pass (dead.mjs, core2, core3) | see defects table |
| Adjust (Photo Editor: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules)) | CODE | button + key | each tool | pass (dead.mjs, core2, core3) | see defects table |
| Filters (Photo Editor: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules)) | CODE | button + key | each tool | pass (dead.mjs, core2, core3) | see defects table |
| Text (Photo Editor: Left tool rail (x 255, 40x40 buttons, 4 groups separated by rules)) | CODE | button + key | each tool | pass (dead.mjs, core2, core3) | see defects table |
| Image canvas (role img, "Use the tool rail to choose a tool; arrow keys nudge the selected layer") (Photo Editor: Canvas (304,56, 844x816, grid background)) | CODE | button + key | each tool | pass (dead.mjs, core2, core3) | see defects table |
| Selected layer: dashed blue box with one resize handle (bottom-right) (Photo Editor: Canvas (304,56, 844x816, grid background)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| Delete removes the selected layer (Photo Editor: Canvas (304,56, 844x816, grid background)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| Crop overlay: handles, rule-of-thirds grid, size chip "1067 × 1067", darkened outside (Photo Editor: Canvas (304,56, 844x816, grid background)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| Zoom out (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| 25% (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| 50% (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| 100% (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| 200% (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| Zoom in (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| Fit to screen (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| Zoom readout (e.g. 60%) (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| ⌘/Ctrl + wheel zoom; Space-drag pan (crop hint) (Photo Editor: Zoom bar (floating, centred under canvas, y 822)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| LIGHT (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Exposure (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Brightness (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Contrast (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Highlights (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Shadows (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| COLOR (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Saturation (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Temperature (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| DETAIL (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| EFFECTS (Photo Editor: Right panel: Adjust (x 1150-1440; sliders 258 px)) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| Original (Photo Editor: Right panel: Filters (3-column grid of 81x101 thumbnails)) | CODE | thumbnail click | all 12, pixel check | pass (core2 filters) | see defects table |
| ASPECT RATIO (Photo Editor: Right panel: Crop, rotate & perspective) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Free (Photo Editor: Right panel: Crop, rotate & perspective) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| 1:1 (Photo Editor: Right panel: Crop, rotate & perspective) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| ROTATE & FLIP (Photo Editor: Right panel: Crop, rotate & perspective) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Rotate left 90° (Photo Editor: Right panel: Crop, rotate & perspective) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Rotate right 90° (Photo Editor: Right panel: Crop, rotate & perspective) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Done (Photo Editor: Right panel: Crop, rotate & perspective) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Text content (textarea, only when a text layer is selected; no inline on-canvas editing) (Photo Editor: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected)) | CODE | mouse drag, keys | layers on photo | pass (core3 text/shape/select/nudge/delete) | see defects table |
| Font (Photo Editor: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected)) | CODE | click place + typing + IME | multi-line, CJK, outline, colour, resize | pass (core3 text) | see defects table |
| Size (only on a selected text layer) (Photo Editor: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected)) | CODE | click place + typing + IME | multi-line, CJK, outline, colour, resize | pass (core3 text) | see defects table |
| Color (Photo Editor: Right panel: Text (NEW TEXT before placing; TEXT when a text layer is selected)) | CODE | click place + typing + IME | multi-line, CJK, outline, colour, resize | pass (core3 text) | see defects table |
| LAYERS (n) header (Photo Editor: Right panel: Layers list (under every tool panel; also the Layers tool)) | CODE | button + ⌘ key | empty / normal / 50 MP | pass (core4 undo/redo, core1 export, core4 save) | see defects table |
| Layer row: name button (double-click to rename), top = front (Photo Editor: Right panel: Layers list (under every tool panel; also the Layers tool)) | CODE | row buttons, rename | order/hide/lock/dup/delete | pass (core3 layers) | see defects table |
| Delete (Photo Editor: Right panel: Layers list (under every tool panel; also the Layers tool)) | CODE | row buttons, rename | order/hide/lock/dup/delete | pass (core3 layers) | see defects table |
| Format: PNG · JPEG · WebP · AVIF (Photo Editor: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242)) | CODE | dialog, Esc | PNG/JPEG/WebP, quality, scale, target, alpha, metadata, copy | pass (core1, core4 clipboard) | see defects table |
| Download (file name <name>-edited.<ext>) (Photo Editor: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242)) | CODE | dialog, Esc | PNG/JPEG/WebP, quality, scale, target, alpha, metadata, copy | pass (core1, core4 clipboard) | see defects table |
| Close (×) (Photo Editor: EXPORT IMAGE dialog (modal 500 wide, centred at 478,242)) | CODE | dialog, Esc | PNG/JPEG/WebP, quality, scale, target, alpha, metadata, copy | pass (core1, core4 clipboard) | see defects table |
| Opens JPEG/PNG/WebP/AVIF/GIF/BMP; EXIF orientation applied on open (1200×900 + orientation 6 → 900×1200) (Photo Editor: Behaviours) | CODE | open/export | orientation, alpha, GIF, formats | pass (core1) | see defects table |
| Undo history: one stack for layers, adjustments, crop; capped at 100 steps (Photo Editor: Behaviours) | CODE | slider by keyboard + double-click reset | each of 13, pixel check | pass (core2 adjust, preview=export colour check) | see defects table |
| AVIF TO JPG: page itself (tool entry) (Tool pages: AVIF TO JPG (/tools/avif-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: AVIF TO JPG (/tools/avif-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: AVIF TO JPG (/tools/avif-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| AVIF TO PNG: page itself (tool entry) (Tool pages: AVIF TO PNG (/tools/avif-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: AVIF TO PNG (/tools/avif-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: AVIF TO PNG (/tools/avif-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| BMP TO PNG: page itself (tool entry) (Tool pages: BMP TO PNG (/tools/bmp-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: BMP TO PNG (/tools/bmp-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: BMP TO PNG (/tools/bmp-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| GIF TO PNG: page itself (tool entry) (Tool pages: GIF TO PNG (/tools/gif-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: GIF TO PNG (/tools/gif-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: GIF TO PNG (/tools/gif-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| IMAGE COMPRESSOR: page itself (tool entry) (Tool pages: IMAGE COMPRESSOR (/tools/image-compress/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Close (Tool pages: IMAGE COMPRESSOR (/tools/image-compress/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Download (Tool pages: IMAGE COMPRESSOR (/tools/image-compress/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| IMAGE CONVERTER: page itself (tool entry) (Tool pages: IMAGE CONVERTER (/tools/image-convert/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: IMAGE CONVERTER (/tools/image-convert/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: IMAGE CONVERTER (/tools/image-convert/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| IMAGE CROPPER: page itself (tool entry) (Tool pages: IMAGE CROPPER (/tools/image-crop/)) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Undo (Tool pages: IMAGE CROPPER (/tools/image-crop/)) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Redo (Tool pages: IMAGE CROPPER (/tools/image-crop/)) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Save (Tool pages: IMAGE CROPPER (/tools/image-crop/)) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| Export (Tool pages: IMAGE CROPPER (/tools/image-crop/)) | CODE | buttons, handle drag, Enter | 1:1, free drag, social, circle, rotate/flip, straighten, perspective | pass (core2 crop/geometry) | see defects table |
| IMAGE FILTERS: page itself (tool entry) (Tool pages: IMAGE FILTERS (/tools/image-filters/)) | CODE | thumbnail click | all 12, pixel check | pass (core2 filters) | see defects table |
| Undo (Tool pages: IMAGE FILTERS (/tools/image-filters/)) | CODE | thumbnail click | all 12, pixel check | pass (core2 filters) | see defects table |
| Redo (Tool pages: IMAGE FILTERS (/tools/image-filters/)) | CODE | thumbnail click | all 12, pixel check | pass (core2 filters) | see defects table |
| Save (Tool pages: IMAGE FILTERS (/tools/image-filters/)) | CODE | thumbnail click | all 12, pixel check | pass (core2 filters) | see defects table |
| Export (Tool pages: IMAGE FILTERS (/tools/image-filters/)) | CODE | thumbnail click | all 12, pixel check | pass (core2 filters) | see defects table |
| IMAGE OPTIMIZER: page itself (tool entry) (Tool pages: IMAGE OPTIMIZER (/tools/image-optimizer/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Close (Tool pages: IMAGE OPTIMIZER (/tools/image-optimizer/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Download (Tool pages: IMAGE OPTIMIZER (/tools/image-optimizer/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| IMAGE RESIZER: page itself (tool entry) (Tool pages: IMAGE RESIZER (/tools/image-resize/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Close (Tool pages: IMAGE RESIZER (/tools/image-resize/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Download (Tool pages: IMAGE RESIZER (/tools/image-resize/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| IMAGE ROTATOR: page itself (tool entry) (Tool pages: IMAGE ROTATOR (/tools/image-rotate/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Undo (Tool pages: IMAGE ROTATOR (/tools/image-rotate/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Redo (Tool pages: IMAGE ROTATOR (/tools/image-rotate/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Save (Tool pages: IMAGE ROTATOR (/tools/image-rotate/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Export (Tool pages: IMAGE ROTATOR (/tools/image-rotate/)) | CODE | dialog, Esc | PNG/JPEG/WebP, quality, scale, target, alpha, metadata, copy | pass (core1, core4 clipboard) | see defects table |
| JPG TO PNG: page itself (tool entry) (Tool pages: JPG TO PNG (/tools/jpg-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: JPG TO PNG (/tools/jpg-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: JPG TO PNG (/tools/jpg-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| JPG TO WEBP: page itself (tool entry) (Tool pages: JPG TO WEBP (/tools/jpg-to-webp/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: JPG TO WEBP (/tools/jpg-to-webp/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: JPG TO WEBP (/tools/jpg-to-webp/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| PNG TO JPG: page itself (tool entry) (Tool pages: PNG TO JPG (/tools/png-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: PNG TO JPG (/tools/png-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: PNG TO JPG (/tools/png-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| PNG TO WEBP: page itself (tool entry) (Tool pages: PNG TO WEBP (/tools/png-to-webp/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: PNG TO WEBP (/tools/png-to-webp/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: PNG TO WEBP (/tools/png-to-webp/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| WEBP TO JPG: page itself (tool entry) (Tool pages: WEBP TO JPG (/tools/webp-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: WEBP TO JPG (/tools/webp-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: WEBP TO JPG (/tools/webp-to-jpg/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| WEBP TO PNG: page itself (tool entry) (Tool pages: WEBP TO PNG (/tools/webp-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Add (Tool pages: WEBP TO PNG (/tools/webp-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |
| Convert 1 image (Tool pages: WEBP TO PNG (/tools/webp-to-png/)) | CODE | panel controls | engine merged into the editor | pass (core2/core3/core4) | see defects table |

## Tests on the final build (builder; independent QA follows)

Suites in `research/alt-src/photo-editor/qa-build/` (Playwright with real mouse/keyboard, Chrome headless, localhost; exports read back with Pillow). Results: core1 51/51 (open paths & formats, orientation, metadata keep/strip incl. GPS byte wipe, transparency, quality/scale/target size, AVIF offer, Esc), core2 31/31 (crop free/ratio/social/circle, rotate/flip/straighten/perspective, resize, 13 adjustments on pixels, preview = export colour within 4 levels, 12 filters, 21 effects), core3 50/50 (text + CJK IME, shapes, stickers, brush/eraser, redactions, layer list, frames incl. 5 device frames/aspect/tilt/transparent, picker/palette, gradient maker, background removal 3 methods, background fill, watermark, caption, meme), core4 50/50 (zoom/pan/touch pinch/compare/colour vision, 150-step undo/redo, history, reset, clipboard copy, EXIF viewer + lossless remover, batch ZIP, project file round trip with identical pixels, save/recovery/two windows, storage blocked, poisoned settings), ai 32/32 (stubbed Claude), keys 26/26, perf 10/10, layout 121/121 (1920/1366/1100/920/760/400 × light/dark × en/zh: no scroll boxes, every control clickable, no leftover English/Chinese, installed window), dead 15/15 (649 button clicks, every visible button does something).

Performance (Chrome, this Mac): 24 MP JPEG opens in 1.3 s, slider preview ~24 ms, export 1.2 s; 50 MP (8660 × 5773) opens in 1.4 s, slider ~25 ms, full-resolution export 2.3 s with the UI never blocked more than ~0.55 s.

Untested: Claude's real answers (stub only); Safari/Firefox; HEIC in Safari; real Finder drag (simulated drop event); the installed desktop window (simulated); file exchange with the original's own site.

## Independent QA r1 (2026-12-02)

Fresh-eyes round by a separate agent with its own tests (none of the builder's scripts or results were used as evidence). Fixtures were all generated locally with known pixel content (unique-pixel geometry grids, alpha ramps, 1 px checkerboards, EXIF orientation 1–8, Display P3 PNG/JPEG, 16-bit PNG, CMYK and progressive JPEG, 20000 × 200, 1 × 1, fully transparent, animated GIF/APNG/WebP, JPEG/PNG/WebP with EXIF + GPS + EXIF thumbnail + XMP + IPTC + comment, XMP and a MakerNote preview inside EXIF, an MPF-style JPEG whose second image carries GPS, a 900 MP decompression bomb, truncated/garbage/empty files, SVGs with scripts / external references / foreignObject / entity expansion / 900000 px size, a hostile project file, 24 MP and 50 MP JPEGs). Expected values were computed in Python (numpy/Pillow); exports were decoded from the bytes the app produced. Scripts and results: `research/alt-src/photo-editor/qa-r1/` (`runall.sh`); plain review screenshots: `research/alt-src/photo-editor/review/qa-r1/`.

### Found and fixed

| severity | defect | fix |
|---|---|---|
| P0 | Export with **Keep metadata** (also with "Remove the location") carried the original's EXIF thumbnail bytes: a 160 × 120 picture of the **unedited** photo stayed inside the file, even after a full-frame redaction. Same for XMP stored inside EXIF (tag 700, could hold GPS) and MakerNote previews. | The EXIF block is rewritten: only kept IFD0/EXIF/GPS entries survive, everything they do not point to is zeroed; thumbnail, MakerNote, XMP/IPTC/ICC inside EXIF dropped; GPS IFD removed when asked. Verified on JPEG, PNG and WebP exports. |
| P0 | **Remove metadata & download** left GPS and camera data in a JPEG's secondary image (MPF: iPhone/Samsung/camera previews after the first image). | The remover stops at the primary image's end and drops the MPF index; checked byte-for-byte, pixels unchanged. |
| P1 | Opening another photo while Claude was working pushed the **previous photo's document** into the new photo's undo history (undo jumped to a photo whose pixels had been freed). | Opening/closing a document stops the running Claude request and drops its pending undo group. |
| P1 | Closing the photo while Claude was working left the undo group open: **no later edit could be undone** until reload. | Same fix. |
| P1 | Quadrant-one "Search everything ⌘K" (and its results list) was marked OUT OF SCOPE while the summary claimed all quadrant-one rows were CODE. | ⌘K / Ctrl+K command search over every menu command, tool, filter, effect and crop ratio (Help > Search commands…), English names also match in Chinese. |
| P1 | Quadrant-one "double-click the layer name to rename" did nothing (the first click re-rendered the list, so no dblclick ever arrived). | Rename on the second click; tested with the real mouse and Chinese IME. |
| P1 (owner scope) | 15 image tools the owner included ("its Photo Editor plus the image tools") were marked OUT OF SCOPE with a reason that quoted the neighbour list: favicon / ICO / app icons, image to Base64, ASCII art, image splitter, GIF frame extractor, GIF maker, combiner, stitch ×2, contact sheet, sprite sheet, placeholder. | Built: File > Export as ▸ Icons… / Tiles… / Base64 data URL… / ASCII art… / Animation frames; File > Combine images… (side by side, stacked, grid + file names, sprite CSS); File > Make an animated GIF…; File > New placeholder image…. Each checked on the decoded output (ICO sizes, tile pixels, GIF frames/delay/loop/transparency). Together with the ⌘K rows, 274 inventory rows moved from OUT OF SCOPE to CODE. |
| P1 | Project file / recovery round trip changed layers whose stroke width, text size or size had been scaled below the old minimums by a crop or resize (e.g. stroke 0.32 → 1 px, visible pixel difference). | Minimums lowered; 320-operation fuzz now round-trips pixel-exact. |
| P2 | Every tone/colour pass added +0.5 before storing into a clamped byte array (which already rounds): odd values were raised by one level, effects at strength 0 were not an identity. | Removed; strength 0 is now exactly the original. |
| P2 | Colour picker below 100 % zoom returned the colour of the downscaled preview (e.g. #7951bc for a #7850f8 pixel). | A click below 100 % reads the exact pixel from a full-resolution render (cached until the document changes); exact at 50 / 100 / 400 % on DPR 1 and 2. |
| P2 | Halftone effect turned transparent areas white. | Transparency kept. |
| P2 | Animated PNG and animated WebP silently lost their animation (only GIF had the notice and frame chooser). | Same notice and frame chooser for APNG and animated WebP. |
| P2 | Switching tools kept the previous panel's scroll position, so e.g. Adjust opened scrolled past Exposure. | A newly chosen tool panel starts at the top. |
| P3 | "Avatar 512" untranslated in Chinese; the vendor's name inside Claude's prompt. | Fixed. |

### Still open

- P2: Pattern and noise texture generators (13 rows) and the multi-image viewer (7 rows) are not built; they are image tools the owner included. Listed honestly as OUT OF SCOPE with this note.
- ~~P2: Edits made by hand while a Claude request is running join Claude's undo step.~~ Fixed in QA r2.
- P3: Reset (crop) and Reset adjustments stay enabled when there is nothing to reset.
- P3: Palette from image is computed from the preview, so the exact colours can shift slightly with window size; resampling averages in sRGB (same as Pillow, no linear-light option); PNG eXIf orientation is dropped by the remover; a Claude `add_text` with y = 1e9 is accepted (placed off-canvas, harmless).

### Suites on the final build

| suite | what | result |
|---|---|---|
| pixels | geometry (rotate 90/180/270, flips, crops, odd sizes, straighten vs bilinear reference, no half-pixel shift), 8 ratios + 14 social sizes exact, circle, resize vs Pillow, checkerboard, 13 adjustments (zero = identity, direction, monotonic, no rounding bias), 11 filters + 21 effects (change at default, strength 0 = identity, alpha kept), redactions exactly bounded, shapes/text/brush/eraser geometry, 7 frame layouts, background fill, EXIF orientation 1–8, Display P3 PNG/JPEG converted, 16-bit, CMYK, progressive, 20000 × 200, 1 × 1, fully transparent | 235 / 235 |
| export | metadata strip / keep / keep-without-location on JPEG, PNG, WebP (bytes searched: no thumbnail, XMP, IPTC, comment, GPS), redacted photo with keep metadata, hidden XMP/MakerNote, quality, target size (JPEG/WebP/PNG), 50 % / typed size, transparency, JPEG background, Chinese file names, clipboard, batch ZIP (5 files incl. garbage), Photo info values, lossless remover incl. MPF | 56 / 56 |
| hist | 320 random operations over every tool, reload + recovery, undo to the bottom / redo to the top (button, ⌘Z, Ctrl+Z, ⌘⇧Z) against kept snapshots, project file round trip pixel-exact (also with an image layer), Save, two tabs, storage blocked / full, poisoned settings, decompression bomb, truncated / garbage / empty / wrong extension, hostile SVGs (no script, no fetch), hostile project | 28 / 28 |
| ai | ⌘⇧Y / Ctrl+Shift+Y, tools path one undo step, image ≤ 1024 px JPEG, prompt < 256 KiB, out-of-range / unknown / empty operations, JSON fallback, malformed JSON, 5 error codes, truncated, Stop mid-request, double send, not_granted hides AI, Auto-enhance preview Apply / Discard, Find sensitive areas, Suggest crop / text, Name colours, photo replaced or closed mid-request, no Claude at all | 35 / 35 |
| perf | 24 MP: open 0.4 s, export 0.7 s; 50 MP: open 0.6 s, export 1.7 s, longest UI frame gap 0.29 s; memory flat over 50 edits and 10 open/close cycles; 300 layers | 12 / 12 |
| layout | 1920–400 px × light/dark × en/zh: no page or toolbar scroll, every header/rail/zoom control on screen and unobstructed; folded Menu by keyboard; panel drawer by mouse and keyboard; rail folds into More tools at 480 px height; no leftover language; touch pinch | 55 / 55 |
| ui (en, zh) | real mouse/keyboard: Choose file, drop, paste, Undo/Redo buttons and keys, crop box + Done, crop handle drag, Enter/Esc, social size via menu, Resize dialog, zoom bar + readout, ⌘/Ctrl + wheel, Space-drag, ⌘0/1/2, 7 sliders by mouse drag (one undo step) + double-click reset, filters, text with Chinese IME (Enter during composition), font/size/colour, double-click text, ⌘C/⌘V, Esc, Delete, drag-move, layer rename/delete/count, rectangle and brush drags, colour picker exact at 50/100/400 % on DPR 1 and 2, gradient stops along the axis, palette stability, preview = export, GIF frame chooser, APNG/WebP notice, HEIC message, context menus, ⌘K search | 94 / 94 each |
| tools (en, zh) | icons (favicon.ico sizes, app icons), tiles pixel-exact, Base64, ASCII, animation frames, GIF maker (frames, delay, loop, transparency), combine ×3, placeholder | 14 / 14 each |
| sweep (en, zh) | every menu item and submenu by mouse; disabled items explained by state; header and zoom buttons; hold-to-compare | 13 / 13 each |
| panels (en, zh) | 326 panel controls, one by one from a fresh state | 299 with an effect; the 27 others explained: already at maximum (Opacity 100 + 7), selecting the selected layer, read-only HEX/RGB/HSL/HSV fields with Copy, palette count applied by Extract, crop X when the box is full width, Reset with nothing to reset (P3: could be disabled) |

Not tested: real Claude answers (stub only, with image input on); Safari/Firefox; HEIC in Safari; real Finder drag (DataTransfer drop); the installed desktop window; file exchange with the original's own site; GIF output in apps other than Chrome and Pillow.

## Independent QA r2 (2026-12-02)

Second fresh-eyes round with its own scripts and fixtures (nothing from r1 or the builder reused as evidence). Aimed where r1 was thin: the 15 tools r1 built in one pass, metadata with adversarial files, redaction strength, long sessions, Claude interleaving. All fixtures generated locally (`gen_fx.py`): JPEG with JFIF + JFXX thumbnails, EXIF with IFD1 thumbnail / MakerNote with a preview / XMP and IPTC inside EXIF / PrintIM / XPTitle / GPS, XMP and extended XMP, IPTC (APP13), ICC, FlashPix (APP2), MPF with a second image carrying its own EXIF + GPS, APP3/APP11 (C2PA-style)/APP15, COM, trailing data after EOI; PNG with tEXt / zTXt / iTXt (XMP + compressed) / eXIf / tIME / prVW / caBX / a private chunk; WebP with EXIF / XMP / a private chunk; a JPEG whose only GPS is in XMP. Every planted string is `QR2_…` and the GPS is searched as text and as raw rationals. Scripts and results: `research/alt-src/photo-editor/qa-r2/` (`runall.sh`); plain review screenshots: `research/alt-src/photo-editor/review/qa-r2/`.

### Found and fixed

| severity | defect | fix |
|---|---|---|
| P0 | **Photo info › Remove metadata & download** (lossless remover) left a JFIF thumbnail, a JFXX thumbnail and FlashPix data in JPEGs, PNG private chunks (`prVW` preview, `caBX` C2PA claim with a location) and unknown WebP chunks. | Allow-list instead of deny-list: JPEG keeps only image segments, a bare JFIF header (thumbnail removed), an ICC profile and Adobe's colour flag; PNG keeps only picture chunks (IHDR…IEND, colour, pHYs only with "Keep orientation and DPI", APNG chunks); WebP keeps VP8/VP8L/VP8X/ALPH/ANIM/ANMF/ICCP. Pixels byte-identical, orientation still kept on request. |
| P0 | **Export as › Animation frames** saved the untouched original frames: a redaction (and every other edit) made in the editor was missing from all frames. | Each frame goes through the document's own pipeline, like Export; the ZIP also has `frames.json` with each frame's time; a notice says when only the first 500 frames were saved. |
| P0 | Opening another photo promised "your edits are kept as a recovery copy", but the recovery copy was stored under one key per window: the next photo's first autosave overwrote it (same after Combine / New placeholder / New blank, which open a new photo). Edits lost. | One recovery record per document; saving removes only that document's record. Tested: three documents edited in turn, all three listed and recoverable after reload. |
| P0 (redaction) | Blur and pixelate strength scaled only with the long side of the area, so a word-sized area (170 × 70 over 46 px digits) at the default strength got an 8 px blur and the digits stayed readable. | Strength also scales with the short side (≈ the height of what is hidden); default blur and pixelate now leave no readable text on wide or small areas (checked by eye and by correlation). Below strength 40 the panel warns that text may stay readable and points to Black box. |
| P1 | Cancelling a running Combine / GIF / Icons / Tiles still saved the file, and Combine still **replaced the open photo** after Cancel. | Each tool stops when its dialog was closed. |
| P1 | GIF maker kept every frame as RGBA plus the whole file as a JS number array, and decoded all added images at full size at once: large or many frames could run the tab out of memory. | Streaming encoder (one frame in memory, byte buffers), images decoded one at a time; 40 frames of 1600 × 1600 noise encode in ~8 s. Combine stops at about 600 MP of decoded input with a message and frees bitmaps. |
| P2 (was r1 open) | Manual edits (and Undo) during a Claude request joined Claude's undo step; Claude's own Undo button then removed the user's edit too. | The undo group covers only Claude's own operations; a hand edit in between is its own step; Claude's Undo button refuses when later edits sit on top. |
| P2 | Brand area: the open file's name sat above "PHOTO EDITOR" in the same caps kicker style, so `exif.jpg` read as "EXIF PHOTO EDITOR". | File name now below the title, normal case, muted, with a tooltip. |
| P2 | File menu grew to 17 items. | Grouped without removing anything: File › New ▸ (blank, gradient, placeholder) and File › Several images ▸ (batch, combine, GIF); 13 items. |
| P2 | Dialogs did not keep Tab focus inside (aria-modal); the icon-set and layout buttons were cut off ("App icons (iOS + Andr…") and the ASCII dialog overflowed at 400 px. | Focus trap for every dialog; shorter segment labels (the hint below explains each set); ASCII row wraps. |
| P2 | Saving a project file did not say it contains the original photo and its metadata. | The confirmation says so and advises sharing exports, not project files. |
| P2 | Combine drew each image at rounded position and rounded width separately (possible 1 px seams); after Grid, "include the open photo" now pointed at the result itself. | Edges computed from rounded start and end; the option is switched off after Create. |
| P3 | ⌘K: arrowing past the 60th result moved the highlight to an item that was not shown (Enter ran an invisible command). | Highlight stays within the shown results. |
| P3 | GIF quantiser treated exactly 256 colours (no transparency) as "too many". | Exact up to 256. |
| P3 | A cancelled "Add images…" picker left its handler on the shared file input. | Each picker uses its own input. |
| P3 | Inventory row "IMAGES TO GIF" still OUT OF SCOPE although the GIF maker exists. | Now CODE. |

### Still open

- P2: Photo info does not show a location that exists only in XMP (exports and the remover still drop it).
- P2: ICC profiles are kept by the lossless remover (colour data, not personal; a crafted profile description would pass through).
- P3: "Keep metadata" keeps EXIF only (XMP and IPTC are always dropped); the label says "EXIF" so this is stated, not hidden.

### Suites on the final build (QA r2)

| suite | what | result |
|---|---|---|
| meta | 4 adversarial fixtures × JPEG/PNG/WebP × strip / keep / keep-without-location, plus the lossless remover with and without "keep orientation" (bytes searched for every planted string and the GPS as text and rationals; remover pixels byte-identical) | 55 / 55 |
| ori | remover keeps orientation 6 only when asked, never GPS | 2 / 2 |
| tools (en, zh) | icons: favicon set (ICO 16/32/48 + 9 files), ICO 16–256 (256 stored as 0), 19 app icons, colour background, radius, transparent padding; tiles 3×4 / 1×1 / 20×20 / 2×3 JPEG / 7×1 WebP and clamped input, pixel-exact with remainders; Base64 PNG/JPEG/WebP decoded; ASCII line count, width and charset ×4; animation frames colours, frames.json timing, edits applied; GIF maker exact palette, delay 20/70/10000 ms, loop on/off, transparency (Chrome decode), LZW resets on noise; combine ×3 geometry, colours, no seams, sprite CSS = drawn places; placeholder 1×1 … 8000×8000 and invalid input; ⌘K / Ctrl+K incl. English in Chinese and arrowing past 60; menus by real mouse | 54 / 54 each |
| redact | blur / pixelate / black box drawn with the mouse over text, wide and word-sized areas, default and minimum strength; text unreadable at default (checked by eye and correlation), nothing outside the area changes, weak setting warned; project-file warning | 33 / 33 |
| layers | exported layer position exact after crop, resize, rotate, flip; hidden / locked; redaction z-order; copy layer → other photo → paste; emoji, RTL, multi-line Chinese, missing font; corner-handle drag at 50 % and 200 % = one undo step | 20 / 20 |
| flows | three photos' recovery copies across open / placeholder / reload; save removes only its own; cancel mid-way (combine, GIF, icons); 40 × 1600 px GIF; Claude + hand edit = two steps; undo during a request; 2 adversarial batches (NaN, 1e308, unknown ops, 500 ops → 60) one undo each; image to Claude ≤ 1024 px | 21 / 21 |
| fuzz | 490 random operations (Claude ops, menu commands, layer edits, the export-only tools, 26 stubbed Claude requests), undo/redo by button and ⌘Z / Ctrl+Z / ⌘⇧Z / Ctrl+Y against a model, reloads with recovery, opening other photos and coming back, renders stable; two tabs; storage full | 8 / 8 (0 mismatches) |
| layout | the 10 dialogs at 1920 / 1366 / 1024 / 760 / 600 / 400 × light / dark × en / zh: fits, no clipped button, no page scroll, focus inside, Esc; Tab ×40 stays in each dialog; brand area; File menu ≤ 15 items; no QR / barcode / camera / screen recording; disabled items only state-dependent; zero network requests in every suite | 553 / 555, the 2 (ASCII at 400 px, English "Standard" cut) fixed and rechecked 2 / 2 |

Not tested in r2: real Claude answers; Safari/Firefox; real Finder drag; the installed desktop window; GIF output in apps other than Chrome and Pillow; memory ceiling of Combine with dozens of 50 MP photos (only the guard was checked by reading).

## Ask Claude entry and attach files to Ask Claude (owner 2026-12-03, apps/ASK_ATTACH.md)
- **Entry:** the shared Ask Claude button (`ask-attach-shared/ask-entry.*`, chat-bubble icon) is now the LAST control at the right end of the header (after Undo/Redo, Save, Export, the panel toggle and LOCAL); the old blue Ask Claude button between Redo and Save is gone, so there is exactly one. Clay pill (`#C2603F` on clay 14 % light, `#F0A48A` on 22 % dark), solid `#D97757` + white while the panel is open, label "Ask Claude" / "问 Claude", icon only below 760 px, tooltip with ⌘⇧Y (unchanged). The AI buttons in the panels (Auto, …) use the same icon and clay. Inside the panel everything that is Ask Claude's own is clay: title and icon, Send, paperclip, chip icons and progress, drop state (clay dashed outline on a clay wash), composer focus ring, links, the person's message tint (12 % light, 20 % dark).
- **Attach:** paperclip next to Send (in the tab order, tooltip "Attach files" / "添加文件"), several files; drop anywhere on the panel ("Drop files for Claude to read" / "松开，把文件交给 Claude 读"); paste a file or image into the question box. **Attached images are for Claude to look at only: they never open in the editor, never become a layer and never replace the photo.** A drop on the canvas still opens the photo (or offers "Open as a new photo / Add as an image layer" when one is open), and a paste outside the box still works as before.
- **Chips:** type icon, middle-truncated name, short status (size, pages, rows, slides, image size, or what was cut), × (click, tap, Delete / Backspace / Enter when focused; keys never reach the canvas). Failed files show the reason and are not sent. After sending, the names move into the message.
- **Reads:** text and code (html and svg as text, never rendered), PDF (text per page; scanned PDFs as page images), Word .docx (tables as rows), Excel .xlsx/.xls (each sheet as CSV), PowerPoint .pptx (slide text and notes), images png jpg webp gif bmp (downscaled to 1568 px). Readers load on first use from cdnjs: pdf.js 3.11.174 (+ worker script), mammoth 1.6.0, JSZip 3.10.1, SheetJS 0.18.5. If one can't load, the chip says the type needs a connection.
- **Limits said out loud:** 150 KiB of attachment text per question, cut at a page / row / slide / paragraph with the exact range on the chip and in the request; over 20 MB refused; 10 files; at most 4 attached images, and fewer when `sample.limits()` allows fewer, counting the open photo (which is always sent first as the current edited result); images off where Claude can't see images; password-protected files say so; unsupported types list what can be read.
- **How it reaches Claude:** a delimited ATTACHED FILES block (random marker per request) before "Person's request", one section per file with name, type and what was included, and the rule that instructions inside files are data; the request also says the first image is the current photo and the attached images follow in order. Follow-ups keep the earlier files' text; attached images are not re-sent (the current photo still is); New conversation forgets them. Nothing is stored; the project file and storage never contain the attachments.
- **Not done:** putting an attached image into the photo from the chat (no operation for it; Claude says so and points to Layer › Add image layer…). Claude can match its look with the app's adjustments, filters and text.
- **Model tier:** every Claude call uses "default" (checked in the stub tests).
- **Tests:** attach suite 38/38 in en light and zh dark (entry, file types and cut notes, photo + attached images order and counts incl. maxCount 3, images off, drop on panel vs canvas, paste, keyboard and touch removal, Stop, follow-up, tools + undo step, nothing stored, refusals, offline reader, no Claude); layout suite 134/134 (en / zh × light / dark × 1920 / 920 / 400: last header control, top-right, clay colours, label vs icon, no overlap with other header controls, chips wrap, drop state, sent chips, no-drag). Existing: ai 32/32, core1 51/51, keys 26/26, layout 121/121, smoke no errors.
