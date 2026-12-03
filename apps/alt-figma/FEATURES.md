# Figma AI Alt — features (every row of the original's inventory)

Inventory: `bench/figma/FIGMA_INVENTORY.md` (605 rows: desktop shell, navigation bar, panels, menus, toolbar, dialogs, behaviours). Each row below says how this app covers it.

**Counts:** CODE 406, AI 19, LOCAL 53, REMOVED 127 (total 605). CODE rows **not built yet: 32**; rows built only partly: 57. Quadrant-one (many users × frequent) rows: 176 — fully built 175, partly 1, not built 0.

Legend: **CODE** hand-built like the original · **AI** the control runs a prepared Claude request through the app's own operations (preview, Apply, one undo step) · **LOCAL** the networked feature's local equivalent in the same slot · **REMOVED** deleted from the interface (reason given). Quadrant: Q1 = many users + frequent (code), Q2 = many + occasional, Q3 = few + frequent, Q4 = few + occasional. Built: yes / partial / no.

## Owner decisions applied
- Draw and Design modes only; Motion and Dev Mode are not built (their rows say so).
- Video fill, Shader, Make an image, Build this with code, Prototype with Agent: local replacement where code can do it (video → still frame, shader → procedural presets, code → generated HTML/CSS), otherwise Claude behind the same control.
- Present is an in-app full-window player; Preview is the floating window.
- Context menus keep Cut, Select layer ▸ and Move to page ▸ in addition to the current items.
- The avatar slot (multiplayer) holds the first-level **Ask Claude** button; the Agents slot in the nav bar is the Claude chat.

## Ask Claude shortcut
**⌘⇧Y / Ctrl+Shift+Y.** Checked against `shortcuts.tsv` and the live shortcut drawer: the original uses ⇧Y (annotations) and Y (annotation tool) but not ⌘⇧Y; Chrome, Safari and macOS do not use ⌘⇧Y / Ctrl+Shift+Y for a page. The original's own Agents shortcut ⌘↩ (on a selection) also opens Ask Claude. All original shortcuts keep their meaning.

## Files
- Native: local files in IndexedDB (autosave), **Save local copy…** writes a lossless `.json` (`format: figma-ai-alt`, document + images as base64); opening it restores everything.
- **.fig: removed for now** (disabled for now: real-file instances not reliable). The reader is kept in the sources behind the build flag `FIG_IMPORT` (off): it is not in the shipped file, no fflate/fzstd is loaded, the file picker does not offer .fig, and dropping a .fig shows "Opening Figma files is not available in this version. Use SVG or images." Real-file test 2026-12-02 (10 public .fig files): instances of library components (main component on Figma's hidden internal canvas) imported as empty frames, 0 px in auto layout.
- Import: SVG (paths, shapes, text, groups, transforms, linear and radial gradients since QA r2), PNG/JPG/GIF/WebP, variables JSON. Export: PNG/JPG at 0.5–4× or 512w/512h (pixel-exact sizes), SVG (vector incl. gradients, images, shadows/blur filters, clip and masks), PDF (one page per layer/frame, 2× lossless raster image — text is not selectable), several files as a .zip.

## Known limits (honest)
- Rendering: corner smoothing is stored but drawn as circular corners; diamond gradients are drawn as radial; masks clip by shape (alpha masks behave like shape masks); text masks use the text box. (Group/frame opacity and layer blend modes are composited as a layer since QA r1.).
- Vector networks are stored as paths (a point joins at most two segments).
- Not built (see rows marked NOT BUILT): variable width strokes, shape builder, text on path, brush styles, 3D/perspective/Glass effects, OpenType details, variable font axes, component boolean/text/instance-swap/slot properties, restore main component, slots, smart selection handles, on-canvas padding handles and crop handles, reverse path, rasterize, colour profiles, interface scale, tabs.
- Claude: tested with a stub only (plan → Apply → one undo step; garbage JSON, not granted, rate limited, refused, truncated, Stop mid-stream, no double send). **Real Claude answers are untested.**
- File exchange with the real Figma is not available: .fig import is switched off for now (disabled for now: real-file instances not reliable; real-file test 2026-12-02: instances of library components imported as empty frames). Dropping a .fig shows: "Opening Figma files is not available in this version. Use SVG or images."

## Controls that cannot work for a non-network reason (owner to decide)
Rows 1, 4, 5, 7–12, 33–38, 45–49, 70–72, 75–81, 83–85, 89: native menu bar, OS window commands, tray icon, trackpad haptics, interface scale, desktop tab strip. Removed for now; the menu-bar (tray) item and interface scale could be built if wanted.

## Tests on the final build
Behaviour suites in `research/alt-src/figma/qa-build/` (Playwright, real mouse and keyboard, Chrome headless): **311 passed, 0 failed**. Details: q1 core (shapes, selection, transform, panels, auto layout, components, booleans, pen, vector edit, text), q2 (IME text editing, mixed styles, lists, layers panel, pages, zoom/pan/pinch/space-drag, menus, context menu, ⌘K, clipboard, export byte checks, reload persistence, prototype player, Claude paths), q3 .fig import, q4 performance, q5 two windows / blocked storage / quota / hostile files, q6 smoke (en/zh × light/dark × 1280/900/600/400, installed window) + every visible button, q7 every main-menu command, q9 styles, variables and modes, variants, versions, notes, SVG in/out, local-copy round trip; q10 no English left in zh-CN and no Chinese in en-US; q8 canvas behaviours (⌥-drag duplicate, smart snapping, Ctrl to skip snapping, ⌥-resize, rotate handle, constraints, ⌘ to ignore constraints, frame-around nesting, layer range/⌘ selection, auto layout controls, ruler guides, page colour, drag component from Assets, image drop, paste into frame, ⌥ measure).

## Inventory


### Mac menu bar

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 1 | Figma (app menu) | About Figma | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls; version info lives in the store |
| 2 | Figma (app menu) | Check for Updates… | REMOVED | Q4 | - | needs the vendor's update server |
| 3 | Figma (app menu) | Preferences ▸ | CODE | Q4 | yes | Main menu ▸ Preferences |
| 4 | Figma ▸ Preferences | Show Figma in Menu Bar | REMOVED | Q4 | - | menu-bar (tray) item: OS integration; listed for the owner (could be built with the menu-bar permission) |
| 5 | Figma ▸ Preferences | Enable Trackpad Haptic Feedback | REMOVED | Q4 | - | trackpad haptics: OS hardware, not reachable from a web app |
| 6 | Figma (app menu) | Actions… | CODE | Q1 | yes | Actions… ⌘K (toolbar button, Main menu) |
| 7 | Figma (app menu) | Services ▸ | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 8 | Figma (app menu) | Hide Figma | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 9 | Figma (app menu) | Hide Others | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 10 | Figma (app menu) | Show All | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 11 | Figma (app menu) | Quit Figma | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 12 | File | New Window | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls; one window per app (listed for the owner) |
| 13 | File | New Tab | LOCAL | Q3 | partial | Back to files (Home) opens another file in the same window; no tab strip |
| 14 | File | New Design File (hidden accelerator) | CODE | Q2 | yes | ⌘N, Main menu ▸ File ▸ New design file, Home ▸ Design |
| 15 | File | New FigJam File (hidden accelerator) | REMOVED | Q4 | - | FigJam is another (cloud) product |
| 16 | File | Open File Browser | LOCAL | Q2 | yes | ⌘O / Back to files → local file browser |
| 17 | File | Open File URL From Clipboard | REMOVED | Q4 | - | file URLs point to the vendor's servers |
| 18 | File | Close Tab | LOCAL | Q3 | partial | Back to files; the file browser keeps Recents (no window/tab history) |
| 19 | File | Close Window | LOCAL | Q3 | partial | Back to files; the file browser keeps Recents (no window/tab history) |
| 20 | File | Reopen Closed Tab or Window | LOCAL | Q3 | partial | Back to files; the file browser keeps Recents (no window/tab history) |
| 21 | File | Recently Closed ▸ | LOCAL | Q3 | partial | Back to files; the file browser keeps Recents (no window/tab history) |
| 22 | File | Save Local Copy… | CODE | Q2 | yes | Save local copy… writes a lossless .json (doc + images) |
| 23 | File | Save to Version History | LOCAL | Q3 | yes | versions stored on this computer (IndexedDB): ⌥⌘S, File ▸ Show version history |
| 24 | File | Show Version History | LOCAL | Q3 | yes | versions stored on this computer (IndexedDB): ⌥⌘S, File ▸ Show version history |
| 25 | File | Export… | CODE | Q2 | yes | ⇧⌘E export dialog (PNG/JPG/SVG/PDF) |
| 26 | File | Export Frames to PDF… | CODE | Q3 | yes | one PDF page per frame (2× raster image, text not selectable) |
| 27 | Edit (shell default) | Undo | CODE | Q1 | yes | ⌘Z ⇧⌘Z ⌘X ⌘C ⌘V ⌘A (also Ctrl on Windows) |
| 28 | Edit (shell default) | Redo | CODE | Q1 | yes | ⌘Z ⇧⌘Z ⌘X ⌘C ⌘V ⌘A (also Ctrl on Windows) |
| 29 | Edit (shell default) | Cut | CODE | Q1 | yes | ⌘Z ⇧⌘Z ⌘X ⌘C ⌘V ⌘A (also Ctrl on Windows) |
| 30 | Edit (shell default) | Copy | CODE | Q1 | yes | ⌘Z ⇧⌘Z ⌘X ⌘C ⌘V ⌘A (also Ctrl on Windows) |
| 31 | Edit (shell default) | Paste | CODE | Q1 | yes | ⌘Z ⇧⌘Z ⌘X ⌘C ⌘V ⌘A (also Ctrl on Windows) |
| 32 | Edit (shell default) | Select All | CODE | Q1 | yes | ⌘Z ⇧⌘Z ⌘X ⌘C ⌘V ⌘A (also Ctrl on Windows) |
| 33 | View (shell part) | Interface Scale ▸ | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls (interface scale); browser zoom does the same; listed for the owner |
| 34 | View ▸ Interface Scale | Reset to Default | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls (interface scale); browser zoom does the same; listed for the owner |
| 35 | View ▸ Interface Scale | Make Larger | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls (interface scale); browser zoom does the same; listed for the owner |
| 36 | View ▸ Interface Scale | Make Smaller | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls (interface scale); browser zoom does the same; listed for the owner |
| 37 | View (shell part) | Toggle Full Screen | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 38 | View (shell part) | Always Show Tabs When Presenting | REMOVED | Q4 | - | desktop tab strip setting |
| 39 | (menu bar) | Object | CODE | Q1 | yes | Main menu ▸ Object / Text / Arrange / Vector |
| 40 | (menu bar) | Text | CODE | Q1 | yes | Main menu ▸ Object / Text / Arrange / Vector |
| 41 | (menu bar) | Arrange | CODE | Q1 | yes | Main menu ▸ Object / Text / Arrange / Vector |
| 42 | (menu bar) | Vector | CODE | Q1 | yes | Main menu ▸ Object / Text / Arrange / Vector |
| 43 | (menu bar) | Plugins | LOCAL | Q3 | yes | Main menu ▸ Plugins = Claude actions (rename layers, generate a screen, write copy…) + Run last plugin |
| 44 | (menu bar) | Widgets | REMOVED | Q4 | - | widgets come from the community (network) |
| 45 | Window | Minimize | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 46 | Window | Zoom | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 47 | Window | Select Previous Tab | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 48 | Window | Select Next Tab | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 49 | Window | Bring All to Front | REMOVED | Q4 | - | desktop shell only (native window/menu/OS integration); the installed app window has its own window controls |
| 50 | Help (shell default) | Help Page | REMOVED | Q4 | - | links to the vendor's website |
| 51 | Help (shell default) | Support Forum | REMOVED | Q4 | - | links to the vendor's website |
| 52 | Help (shell default) | Video Tutorials | REMOVED | Q4 | - | links to the vendor's website |
| 53 | Help (shell default) | Release Notes | REMOVED | Q4 | - | links to the vendor's website |
| 54 | Help (shell default) | Legal Summary | REMOVED | Q4 | - | links to the vendor's website |
| 55 | Help ▸ Troubleshooting | Toggle Web App Developer Tools | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 56 | Help ▸ Troubleshooting | Toggle Tab Bar Developer Tools | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 57 | Help ▸ Troubleshooting | Save Debug Info… | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 58 | Help ▸ Troubleshooting | Save Network Log… | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 59 | Help ▸ Troubleshooting | Save Performance Log… / Stop Performance Logging… | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 60 | Help ▸ Troubleshooting | Restart and Save Performance Log… | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 61 | Help ▸ Troubleshooting | Disable Hardware Acceleration | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 62 | Help ▸ Troubleshooting | Prefer High-Performance GPU | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 63 | Help ▸ Troubleshooting | Graphics Backend ▸ Default / WebGL1 / WebGL2 / WebGPU | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 64 | Help ▸ Troubleshooting | Reload All Tabs | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 65 | Help ▸ Troubleshooting | Reset Figma and Restart | REMOVED | Q4 | - | desktop-shell troubleshooting; not applicable |
| 66 | Help (shell default) | Log Out | REMOVED | Q4 | - | accounts |
| 67 | Help (web-provided in files) | Help and account items | LOCAL | Q4 | yes | Main menu ▸ Help and account: Keyboard shortcuts, Ask Claude for help, Language |

### Desktop tab bar

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 68 | Top strip | Home (file browser) tab | LOCAL | Q2 | yes | Back to files (Main menu, ⌘O; installed window: home button in the top strip) |
| 69 | Top strip | File tabs | LOCAL | Q2 | partial | installed window shows the open file in a tab-like strip; one file per window |
| 70 | Top strip | + New tab | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 71 | Top strip | Tab groups | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 72 | Top strip | Split tab view | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 73 | Tab context menu | Copy Link | REMOVED | Q4 | - | network (links, community, updater, agent server) or OS tray |
| 74 | Tab context menu | Rename File | CODE | Q3 | yes | click the file name / Edit file menu ▸ Rename |
| 75 | Tab context menu | Reload | REMOVED | Q4 | - | reload of a web tab: not applicable |
| 76 | Tab context menu | Pin / Unpin | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 77 | Tab context menu | Open in Split Tab | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 78 | Tab context menu | Separate Tabs | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 79 | Tab context menu | New Tab Group / Add to Tab Group ▸ / Remove from Tab Group | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 80 | Tab context menu | Close Tab Group | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 81 | Tab context menu | Move to New Window / Move to Another Window ▸ | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 82 | Tab context menu | Open in Browser | REMOVED | Q4 | - | network (links, community, updater, agent server) or OS tray |
| 83 | Tab context menu | Close / Close Other Tabs / Close All Tabs | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 84 | Tab context menu | Show Icons | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 85 | Tab bar | Open tabs and recently closed (search) | REMOVED | Q4 | - | desktop tab strip management (one file per window here); listed for the owner |
| 86 | Tab bar | Community tab | REMOVED | Q4 | - | network (links, community, updater, agent server) or OS tray |
| 87 | Tab bar | Update button | REMOVED | Q4 | - | network (links, community, updater, agent server) or OS tray |
| 88 | Tab bar | Agent chat status badge on tab | REMOVED | Q4 | - | network (links, community, updater, agent server) or OS tray |
| 89 | Menu-bar (tray) icon | Recent files list | REMOVED | Q4 | - | network (links, community, updater, agent server) or OS tray |

### Navigation bar

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 90 | Left-most vertical bar, top | Figma menu (main menu) | CODE | Q1 | yes | nav bar top button opens the Main menu (own icon, not the vendor logo) |
| 91 | Left-most vertical bar | File tab | CODE | Q1 | yes | File tab (⌥1): pages + layers |
| 92 | Left-most vertical bar | Agents tab | AI | Q2 | yes | same slot = Ask Claude (⌘⇧Y; ⌘↩ with a selection): chat that reads the file and applies typed operations; one undo step per request |
| 93 | Left-most vertical bar | Assets tab | CODE | Q2 | yes | Assets (⌥2): local components (click/drag to place) and local styles |
| 94 | Left-most vertical bar | Tools tab | LOCAL | Q3 | yes | Tools tab lists Claude actions (plugins → Claude actions) |
| 95 | Left-most vertical bar | Variables view | CODE | Q3 | yes | Variables view: collections, modes, color/number/string/boolean variables, import JSON |
| 96 | Left-most vertical bar, bottom | File notifications | REMOVED | Q4 | - | file notifications are library/team updates (network); missing fonts fall back silently (see limits) |
| 97 | Main menu ▸ View | Navigation labels | CODE | Q4 | yes | View ▸ Additional labels shows labels under the nav icons |

### Left sidebar

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 98 | Top, File tab | File name (click to rename) | CODE | Q2 | yes | click the file name to rename |
| 99 | Top, File tab | Edit file menu (chevron next to name) | CODE | Q3 | yes | Edit file menu: version history, export, duplicate, rename, save local copy, move to trash |
| 100 | Edit file menu | Rename | CODE | Q3 | yes | Edit file menu ▸ Rename |
| 101 | Edit file menu | Duplicate | LOCAL | Q3 | yes | duplicates the file on this computer |
| 102 | Edit file menu | Move to folder… | REMOVED | Q4 | - | team folders/projects (network) |
| 103 | Edit file menu | Version history | LOCAL | Q3 | yes | local version history |
| 104 | Edit file menu | Color profile ▸ (sRGB / Display P3, Convert…) | CODE | Q4 | no | NOT BUILT: file colour profile (canvas is sRGB) |
| 105 | Edit file menu | Show in Dev Mode / branching / Publish library entries | REMOVED | Q4 | - | Dev Mode, branching, library publishing (network/paid; Dev Mode not in this version) |
| 106 | Edit file menu | Delete | LOCAL | Q3 | yes | Move to trash (local trash in the file browser; delete forever asks first) |
| 107 | Top, File tab | Team / folder breadcrumb (Drafts / folder name) | LOCAL | Q4 | yes | 'Drafts · Local' line under the file name |
| 108 | Top, File tab | Minimize UI button | CODE | Q2 | yes | Minimize UI button (⇧⌘\) |
| 109 | Pages panel | Pages header (current page name, expand/collapse list) | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 110 | Pages panel | + Add new page | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 111 | Pages panel | Page row: click to switch, double-click to rename, drag to reorder | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 112 | Pages panel | Page divider | CODE | Q4 | no | NOT BUILT: page dividers (not seen in the live web pass either) |
| 113 | Pages panel | Previous / next page | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 114 | Page context menu | Copy link to page | REMOVED | Q4 | - | links to pages are server URLs |
| 115 | Page context menu | Rename page | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 116 | Page context menu | Duplicate page | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 117 | Page context menu | Delete page | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 118 | Page context menu | Move page to another file / Convert to divider | CODE | Q4 | partial | pages can be dragged to reorder; move page to another file and dividers NOT BUILT |
| 119 | Pages panel | Find (magnifier) | CODE | Q1 | yes | Pages: header (collapse), +, click/double-click, PgUp/PgDn, rename, duplicate, delete, find |
| 120 | Find | Find filters (Text, Frames, Components, Instances, Images, Groups, …) | CODE | Q3 | partial | Find searches layer names and text; type filters (Frame/Component/…) NOT BUILT |
| 121 | Find | Replace (text) | CODE | Q3 | yes | Find and replace… (text layers on the page) |
| 122 | Layers panel | Layer rows (type icon + name, nested, disclosure) | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 123 | Layers panel | Layer type icons: frame, group, component, instance, text, shape, image, auto layout (per flow), section, GIF/video, slot | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 124 | Layers panel | Show / hide (eye on hover) | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 125 | Layers panel | Lock / unlock (padlock on hover) | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 126 | Layers panel | Collapse layers (top-right of panel) | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 127 | Layers panel | Rename layer (double-click) | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 128 | Layers panel | Drag to reorder / re-parent | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 129 | Layers panel | Shift-click range / ⌘-click toggle selection | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 130 | Layers panel | Hover highlights layer on canvas | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 131 | Layers panel | Resize left sidebar (drag right edge) | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 132 | Layers panel | Layer row context menu | CODE | Q1 | yes | layers: virtualized tree with type icons, eye/lock on hover, collapse (⌥L), rename (double-click, Tab to next), drag to reorder/nest, shift/⌘ click, hover highlight, resize panel, row context menu |
| 133 | Assets tab | Search assets | CODE | Q2 | yes | search assets |
| 134 | Assets tab | Libraries button (book icon) | LOCAL | Q3 | yes | Libraries = this file's components and styles (local) |
| 135 | Assets tab | Libraries and settings ▸ (filter by library, Grid / List view) | LOCAL | Q3 | partial | only 'Created in this file' (no other libraries exist locally) |
| 136 | Assets tab | Created in this file (local components, grouped by page/frame path) | CODE | Q2 | yes | Created in this file: components grid with thumbnails |
| 137 | Assets tab | All libraries list (team/org libraries, UI kits) | REMOVED | Q4 | - | team/org/community libraries (network) |
| 138 | Assets tab | Drag component to canvas | CODE | Q2 | yes | drag a component from Assets onto the canvas |
| 139 | Agents tab | New chat | AI | Q2 | yes | New chat (+) in Ask Claude |
| 140 | Agents tab | Chat list (sorted by recency, preview) | AI | Q3 | partial | one chat per window; earlier chats are not kept |
| 141 | Agents tab | More options (chat access for collaborators) | REMOVED | Q4 | - | chat sharing with collaborators / desktop pop-out |
| 142 | Agents tab | Pop out Agents panel (desktop) | REMOVED | Q4 | - | chat sharing with collaborators / desktop pop-out |
| 143 | Tools tab | Search + filters (Plugins, Widgets, Shaders, Weave tools; Created by Figma) | LOCAL | Q3 | yes | Tools tab: search + Claude actions |
| 144 | Tools tab | Plugins list / Run | LOCAL | Q3 | yes | Tools tab: search + Claude actions |
| 145 | Tools tab | Widgets list | REMOVED | Q4 | - | widgets / Weave tools (network) |
| 146 | Tools tab | Shaders (shader fills / shader effects) | LOCAL | Q4 | partial | Shader fill slot: built-in procedural presets + 'Create with Claude' |
| 147 | Tools tab | Weave tools | REMOVED | Q4 | - | widgets / Weave tools (network) |
| 148 | Variables view | Collections list / + Create collection | CODE | Q3 | yes | collections, modes (add/rename/delete), create variable |
| 149 | Variables view | Modes (+ add mode, rename) | CODE | Q3 | yes | collections, modes (add/rename/delete), create variable |
| 150 | Variables view | + Create variable (Color, Number, String, Boolean) | CODE | Q3 | yes | collections, modes (add/rename/delete), create variable |
| 151 | Variables view | Variable row: name, value per mode, alias, scope, description, hide from publishing, code syntax | CODE | Q3 | partial | name + value per mode editable; aliases resolve but cannot be set in the table; scoping/code syntax NOT BUILT |
| 152 | Variables view | Groups (folder variables) | CODE | Q4 | no | NOT BUILT: variable groups (folders) |
| 153 | Variables view | Extend collection | REMOVED | Q4 | - | extend a published collection (library, network) |
| 154 | Edit file menu | Add to sidebar / Publish library… / Export… | LOCAL | Q4 | partial | Export… kept; Add to sidebar / Publish library removed (network) |
| 155 | Find results | Search scope ▾ (This page) + Previous / Next result + results listbox | CODE | Q4 | partial | results list in the layers panel + Find next/previous (⇧⌘F/⇧⌘D); scope is the current page |
| 156 | Agents tab | Starter cards: Tidy and polish, Generate designs, Build with code, Create plugins and shaders; composer 'Ask for changes' + Add context ▾ + Dictate + Send | AI | Q2 | yes | starter cards: Generate a screen, Rename layers, Tidy and auto layout, Write copy |
| 157 | Agents tab | More options ▾: Shared chat / Private chat · Copy link to chat | REMOVED | Q4 | - | shared chat / upgrade card |
| 158 | Assets tab | Upgrade card 'Reuse components across files' + upgrade link | REMOVED | Q4 | - | shared chat / upgrade card |
| 159 | Tools tab | Create ▾ (Plugin, Shader effect, Shader fill); promo carousel; Recents; Suggested; See all recents | REMOVED | Q4 | - | plugin/shader development (community) |
| 160 | Variables view | Collections options ▾ (All collections / Created in this file), Create collection, Import, Minimize | CODE | Q4 | partial | collections list (all are 'created in this file') |
| 161 | Layers panel | Layer row hover: Toggle layer locking, Toggle layer visibility; component rows purple; expand caret | CODE | Q1 | yes | row hover: lock / visibility |

### Toolbar

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 162 | Bottom centre, 1st group (Move tools ▾) | Move | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 163 | Move tools ▾ | Hand tool | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 164 | Move tools ▾ | Scale | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 165 | Bottom, 2nd group (Region tools ▾) | Frame | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 166 | Region tools ▾ | Section | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 167 | Region tools ▾ | Slice | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 168 | Bottom, 3rd group (Shape tools ▾) | Rectangle | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 169 | Shape tools ▾ | Line | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 170 | Shape tools ▾ | Arrow | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 171 | Shape tools ▾ | Ellipse | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 172 | Shape tools ▾ | Polygon | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 173 | Shape tools ▾ | Star | CODE | Q1 | yes | bottom toolbar tool groups with flyouts and shortcuts (V H K F ⇧S S R L ⇧L O, polygon, star) |
| 174 | Shape tools ▾ | Image/video… | LOCAL | Q2 | yes | Image/video… (⇧⌘K): images placed as image-filled rectangles; video → a still frame |
| 175 | Bottom, 4th group (Creation tools ▾) | Pen | CODE | Q1 | yes | Pen P, Pencil ⇧P, Text T |
| 176 | Creation tools ▾ | Pencil | CODE | Q1 | yes | Pen P, Pencil ⇧P, Text T |
| 177 | Bottom, 5th | Text | CODE | Q1 | yes | Pen P, Pencil ⇧P, Text T |
| 178 | Bottom, 6th group (Comment tools ▾) | Comment | LOCAL | Q2 | yes | Comment C = local notes pinned on the canvas (single author, saved in the file) |
| 179 | Comment tools ▾ | Annotation | REMOVED | Q4 | - | annotation/measurement belong to Dev Mode handoff (not in this version; not in the live web toolbar) |
| 180 | Comment tools ▾ | Measurement | REMOVED | Q4 | - | annotation/measurement belong to Dev Mode handoff (not in this version; not in the live web toolbar) |
| 181 | Bottom, 7th | Code (code layer) | LOCAL | Q3 | yes | Code (B) = Build this with code: generated HTML/CSS of the selection, Save as HTML, 'Ask Claude to improve' |
| 182 | Bottom, 8th | Actions | CODE | Q2 | yes | Actions (⌘K): command search + Ask Claude fallback |
| 183 | Bottom right | Design / Draw / Dev Mode toggle | CODE | Q2 | partial | Draw / Design modes built; Motion and Dev Mode not built (owner decision 1) |
| 184 | Contextual (selection) | Edit object / Edit vector | CODE | Q2 | yes | selection header icons: Edit object, Boolean ▾, Use as mask, Create component |
| 185 | Contextual (selection) | Boolean groups ▾ (Union, Subtract, Intersect, Exclude, Flatten) | CODE | Q2 | yes | selection header icons: Edit object, Boolean ▾, Use as mask, Create component |
| 186 | Contextual (selection) | Use as mask | CODE | Q2 | yes | selection header icons: Edit object, Boolean ▾, Use as mask, Create component |
| 187 | Contextual (selection) | Create component ▾ (Create component, Create multiple components, Create component set) | CODE | Q2 | yes | selection header icons: Edit object, Boolean ▾, Use as mask, Create component |
| 188 | Contextual (selection) | Select matching layers | CODE | Q3 | yes | Select matching layers ⌥⌘A (menu) |
| 189 | Contextual (selection) | Crop image | CODE | Q3 | partial | Crop: image fill Crop mode with Zoom/X/Y fields; on-canvas crop handles NOT BUILT |
| 190 | Contextual (selection) | Edit image ▾ (AI: remove background, boost resolution, expand, erase/isolate, edit with prompt) | REMOVED | Q4 | - | vendor image AI / code layers (network) |
| 191 | Contextual (code layer) | Open code editor / Extract designs | REMOVED | Q4 | - | vendor image AI / code layers (network) |
| 192 | Vector edit mode (secondary toolbar) | Move (points) | CODE | Q2 | yes | vector edit toolbar: Move, Bend (⌘), Lasso (box select), Cut X, Erase ⇧E, Done |
| 193 | Vector edit mode | Pen (add points) | CODE | Q2 | yes | Pen in vector edit: click a segment adds a point; click empty canvas extends from a selected end point |
| 194 | Vector edit mode | Bend | CODE | Q2 | yes | vector edit toolbar: Move, Bend (⌘), Lasso (box select), Cut X, Erase ⇧E, Done |
| 195 | Vector edit mode | Paint bucket | CODE | Q3 | partial | Paint bucket toggles the fill of the vector (not per region) |
| 196 | Vector edit mode | Lasso | CODE | Q2 | yes | vector edit toolbar: Move, Bend (⌘), Lasso (box select), Cut X, Erase ⇧E, Done |
| 197 | Vector edit mode | Cut | CODE | Q2 | yes | vector edit toolbar: Move, Bend (⌘), Lasso (box select), Cut X, Erase ⇧E, Done |
| 198 | Vector edit mode | Eraser | CODE | Q2 | yes | vector edit toolbar: Move, Bend (⌘), Lasso (box select), Cut X, Erase ⇧E, Done |
| 199 | Vector edit mode | Variable width | CODE | Q4 | no | NOT BUILT: Variable width, Shape builder (More ▾ not shown) |
| 200 | Vector edit mode | Shape builder | CODE | Q4 | no | NOT BUILT: Variable width, Shape builder (More ▾ not shown) |
| 201 | Vector edit mode | Done | CODE | Q2 | yes | vector edit toolbar: Move, Bend (⌘), Lasso (box select), Cut X, Erase ⇧E, Done |
| 202 | Figma Draw mode | Pen / Brush / Pencil | CODE | Q3 | yes | Draw mode toolbar: Pen / Brush / Pencil tiles (Brush = 6 px round stroke) |
| 203 | Figma Draw mode | Brush styles ▾ | CODE | Q4 | no | NOT BUILT: brush styles |
| 204 | Figma Draw mode | Arc / shape tools, Text on a path | CODE | Q4 | no | NOT BUILT: text on a path, arc tools (Text flyout shows only Text) |
| 205 | Right end | Connection status (saving / offline icon) | REMOVED | Q4 | - | connection/offline status (cloud sync) |
| 206 | Keyboard | Focus toolbar | CODE | Q4 | no | NOT BUILT: F6 focus toolbar |
| 207 | Code tools ▾ | Spec | REMOVED | Q4 | - | Spec is a separate (cloud) product |
| 208 | Type tools ▾ | Text on path | CODE | Q4 | no | NOT BUILT: text on a path, arc tools (Text flyout shows only Text) |
| 209 | Mode switch | Motion (Beta) | CODE | Q4 | no | NOT BUILT: Motion mode (owner decision 1) |
| 210 | Draw mode | Copy colors | REMOVED | Q4 | - | Dev Mode tool (Dev Mode not in this version) |
| 211 | Behaviour | Each tool slot shows the last used tool of its flyout | CODE | Q1 | yes | each slot shows the last used tool of its flyout |
| 212 | Vector editing | More ▾ (Shape builder, Variable width) | CODE | Q4 | no | NOT BUILT: Variable width, Shape builder (More ▾ not shown) |

### Right sidebar

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 213 | Top bar | Avatars (who is in the file) | REMOVED | Q4 | - | avatars (other people); the slot holds the first-level 'Ask Claude' button |
| 214 | Top bar | Present ▾ (Present / Preview / Present in new tab) | CODE | Q2 | yes | Present ▷ + ▾ (Present ⌥⌘↩ full window in-app / Preview ⇧Space floating) – owner decision 3 |
| 215 | Top bar | Share | LOCAL | Q2 | yes | Share → save local copy, export, export frames to PDF, copy as SVG |
| 216 | Top bar | Audio / spotlight | REMOVED | Q4 | - | spotlight/audio, view-only tabs (other people) |
| 217 | Tabs | Design tab | CODE | Q1 | yes | Design / Prototype tabs |
| 218 | Tabs | Prototype tab | CODE | Q1 | yes | Design / Prototype tabs |
| 219 | Tabs (view access) | Comment / Properties tabs | REMOVED | Q4 | - | spotlight/audio, view-only tabs (other people) |
| 220 | Top right | Zoom % ▾ (Zoom/view options) | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 221 | Zoom/view options | Zoom in | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 222 | Zoom/view options | Zoom out | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 223 | Zoom/view options | Zoom to fit | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 224 | Zoom/view options | Zoom to 50% | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 225 | Zoom/view options | Zoom to 100% | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 226 | Zoom/view options | Zoom to 200% | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 227 | Zoom/view options | Zoom to selection | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 228 | Zoom/view options | Pixel preview ▸ Disabled / 1x / 2x | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 229 | Zoom/view options | Pixel grid | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 230 | Zoom/view options | Snap to pixel grid | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 231 | Zoom/view options | Layout guides | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 232 | Zoom/view options | Rulers | CODE | Q1 | yes | zoom % ▾: zoom in/out/fit/50/100/200, pixel preview, pixel grid, snap to pixel grid, layout guides, rulers |
| 233 | Zoom/view options | Multiplayer cursors | REMOVED | Q4 | - | multiplayer cursors / view-only prototyping |
| 234 | Zoom/view options | Property labels | CODE | Q4 | yes | Additional labels |
| 235 | Zoom/view options | Prototyping (view-only users) | REMOVED | Q4 | - | multiplayer cursors / view-only prototyping |
| 236 | Zoom/view options | Comments | LOCAL | Q3 | yes | Comments = local notes visibility (⇧C) |
| 237 | Design tab, nothing selected | Page ▸ background colour (swatch, hex, opacity, eye) | CODE | Q2 | yes | nothing selected: Page colour, Styles (+ create), Export |
| 238 | Design tab, nothing selected | Variables (open variables view) | CODE | Q3 | yes | Variables is in the nav bar (as on the live web) |
| 239 | Design tab, nothing selected | Styles: Text styles, Color styles, Effect styles, Grid styles (+ create, list, edit) | CODE | Q2 | yes | nothing selected: Page colour, Styles (+ create), Export |
| 240 | Design tab, nothing selected | Export (whole page) | CODE | Q2 | yes | nothing selected: Page colour, Styles (+ create), Export |
| 241 | Design tab, selection header | Layer type ▾ (e.g. Frame ↔ Group ↔ Section switch) + layer name | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 242 | Design tab, selection header | Component / instance controls (Go to main component, Detach, Reset, Swap instance) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 243 | Position | Alignment: Align left, horizontal centers, right, top, vertical centers, bottom | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 244 | Position | Distribute / Tidy up ▾ (horizontal spacing, vertical spacing, tidy up) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 245 | Position | X, Y | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 246 | Position | Constraints (horizontal: Left, Right, Left & right, Center, Scale; vertical: Top, Bottom, Top & bottom, Center, Scale) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 247 | Position | Rotation field | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 248 | Position | Rotate 90° / Flip horizontal / Flip vertical buttons | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 249 | Layout (frames) | Frame presets ▾ (when frame selected) / Resize to fit | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 250 | Layout | W, H fields | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 251 | Layout | Lock aspect ratio | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 252 | Layout | Min / max width and height ▾ | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 253 | Layout | Resizing ▾ Hug contents / Fill container / Fixed width/height | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 254 | Auto layout | + Add auto layout (or flow buttons) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 255 | Auto layout | Flow: Vertical / Horizontal / Wrap / Grid | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 256 | Auto layout | Alignment box (9-point) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 257 | Auto layout | Gap between items (number or Auto = space between) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 258 | Auto layout | Padding (horizontal / vertical, or individual sides) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 259 | Auto layout | Clip content | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 260 | Auto layout | Auto layout settings ⋯ (stroke in layout, canvas stacking first on top, align text baseline) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 261 | Auto layout | Grid flow: rows, columns, row/column gap, track sizes | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 262 | Auto layout child | Ignore auto layout (absolute position) | CODE | Q1 | yes | Absolute position button at the end of the X/Y row for children of auto layout frames (QA r1: the control was missing although marked built; added) |
| 263 | Auto layout | Remove auto layout | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 264 | Auto layout | Suggest auto layout | AI | Q3 | yes | Suggest auto layout (⌃⇧A, More layout options) runs Claude: Tidy and auto layout |
| 265 | Appearance | Opacity | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 266 | Appearance | Corner radius (+ independent corners) | CODE | Q1 | yes | Position / Layout / auto layout / Appearance sections as in the original |
| 267 | Appearance | Corner smoothing (iOS squircle %) | CODE | Q4 | partial | corner smoothing is stored and kept in files; the canvas draws circular corners |
| 268 | Appearance | Show/hide layer (eye) | CODE | Q1 | yes | Appearance eye/blend; Fill + / − / styles / eye; swatch, hex, opacity |
| 269 | Appearance | Blend mode ▾ (Pass through, Normal, Darken, Multiply, Color burn, Lighten, Screen, Color dodge, Overlay, Soft light, Hard light, Difference, Exclusion, Hue, Saturation, Color, Luminosity) | CODE | Q1 | yes | Appearance eye/blend; Fill + / − / styles / eye; swatch, hex, opacity |
| 270 | Fill | + Add fill / – remove / style (4 dots) / eye per fill | CODE | Q1 | yes | Appearance eye/blend; Fill + / − / styles / eye; swatch, hex, opacity |
| 271 | Fill | Fill row: swatch, hex, opacity % | CODE | Q1 | yes | Appearance eye/blend; Fill + / − / styles / eye; swatch, hex, opacity |
| 272 | Fill | Fill types: Solid, Linear, Radial, Angular, Diamond, Image, Video, Pattern, Noise, Texture, Shader | CODE | Q2 | partial | Solid, Linear, Radial, Angular, Image; Diamond is drawn as radial |
| 273 | Stroke | + Add stroke / colour row / opacity / eye | CODE | Q1 | yes | stroke rows, position, weight, individual sides, dash/join/cap settings |
| 274 | Stroke | Position ▾ Inside / Center / Outside | CODE | Q1 | yes | stroke rows, position, weight, individual sides, dash/join/cap settings |
| 275 | Stroke | Weight + individual sides ▾ (all, top, bottom, left, right, custom) | CODE | Q1 | yes | stroke rows, position, weight, individual sides, dash/join/cap settings |
| 276 | Stroke | Stroke settings ⋯ (style solid/dash, dash/gap, cap, join, miter angle, brush/dynamic stroke, variable width profile) | CODE | Q1 | yes | stroke rows, position, weight, individual sides, dash/join/cap settings |
| 277 | Effects | + Add effect; types: Drop shadow, Inner shadow, Layer blur, Background blur, Noise, Texture, Glass, Shader effects | CODE | Q2 | partial | Drop/Inner shadow, Layer/Background blur, Noise, Texture; Glass NOT BUILT |
| 278 | Effects | Effect settings popover (X, Y, blur, spread, colour, show behind transparent areas; progressive blur) | CODE | Q2 | yes | effect settings popover |
| 279 | Effects | 3D transform / perspective | CODE | Q4 | no | NOT BUILT: 3D transform / perspective / Glass |
| 280 | Layout guide (frames) | + Layout guide: Grid / Columns / Rows (count, color, type stretch/center/left/right, width, margin, gutter) | CODE | Q2 | yes | Layout guide (grid/columns/rows), Selection colors, Export rows |
| 281 | Selection colors (multi-select) | Selection colors list (edit all instances of a colour) | CODE | Q2 | yes | Layout guide (grid/columns/rows), Selection colors, Export rows |
| 282 | Export | + Export: scale (0.5x–4x, 512w, 512h), suffix, format (PNG, JPG, SVG, PDF), settings ⋯, Export button, Preview | CODE | Q2 | yes | Layout guide (grid/columns/rows), Selection colors, Export rows |
| 283 | Export settings ⋯ | SVG: include id, outline text, simplify stroke; PDF/PNG options; contents only; color profile | CODE | Q4 | partial | export suffix; SVG id/outline text and colour profile options NOT BUILT |
| 284 | Typography (text) | Font family ▾ (font picker: search, filters, local fonts, preview) | CODE | Q1 | yes | font picker: search, sets (all / in this file / Google fonts / installed) |
| 285 | Typography | Font weight/style ▾ (incl. variable axes) | CODE | Q1 | partial | weights Thin…Black + italics; variable-font axes NOT BUILT |
| 286 | Typography | Font size | CODE | Q1 | yes | size (presets), line height, letter spacing, align h/v, resizing |
| 287 | Typography | Line height | CODE | Q1 | yes | size (presets), line height, letter spacing, align h/v, resizing |
| 288 | Typography | Letter spacing | CODE | Q1 | yes | size (presets), line height, letter spacing, align h/v, resizing |
| 289 | Typography | Text align: left, center, right, justified | CODE | Q1 | yes | size (presets), line height, letter spacing, align h/v, resizing |
| 290 | Typography | Vertical align: top, middle, bottom | CODE | Q1 | yes | size (presets), line height, letter spacing, align h/v, resizing |
| 291 | Typography | Resizing: Auto width, Auto height, Fixed size, Truncate | CODE | Q1 | yes | size (presets), line height, letter spacing, align h/v, resizing |
| 292 | Typography | Type settings ⋯ (Basics: decoration, case, list style, paragraph spacing, indent, hanging punctuation/list, truncation + max lines, leading trim; Details: OpenType features, numbers, letter case, variable axes) | CODE | Q3 | partial | Type settings: alignment incl. justified, decoration, case, lists, paragraph spacing, truncate/max lines; Details/Variable tabs NOT BUILT |
| 293 | Typography | Text style (4 dots) apply / create / detach | CODE | Q2 | yes | text styles: apply / create |
| 294 | Typography | Text direction (LTR / RTL / auto) | CODE | Q4 | partial | Text direction menu sets alignment only (no RTL shaping) |
| 295 | Component (main) | Properties: + Boolean, Instance swap, Text, Variant, Slot; preferred values | CODE | Q3 | partial | variant properties only; Boolean / Text / Instance-swap / Slot properties NOT BUILT |
| 296 | Component (main) | Description, documentation link | CODE | Q3 | partial | description built; documentation link NOT BUILT |
| 297 | Component set | Variant properties, + add variant | CODE | Q2 | yes | add variant, variant names; reset/detach/go to main/push to main |
| 298 | Instance | Variant dropdowns / boolean toggles / text fields / instance swap / nested instances exposed | CODE | Q2 | partial | variant dropdowns on instances; boolean/text property toggles NOT BUILT |
| 299 | Instance | Reset all changes / Detach instance / Go to main component / Push changes to main | CODE | Q2 | yes | add variant, variant names; reset/detach/go to main/push to main |
| 300 | Section | Mark as ready for dev / section status | REMOVED | Q4 | - | ready-for-dev status belongs to Dev Mode |
| 301 | Image fill | Image mode: Fill / Fit / Crop / Tile; rotate 90°; Choose image; image adjustments (exposure, contrast, saturation, temperature, tint, highlights, shadows) | CODE | Q2 | yes | image Fill/Fit/Crop/Tile, rotate 90°, adjustments |
| 302 | Prototype tab | Device ▾ / model / background colour (Prototype settings, nothing selected) | CODE | Q2 | yes | prototype settings, flows, interactions, overflow scrolling |
| 303 | Prototype tab | Flow starting point (+, name, description) | CODE | Q2 | yes | prototype settings, flows, interactions, overflow scrolling |
| 304 | Prototype tab | Interactions: + (trigger: On click, On drag, While hovering, While pressing, Key/Gamepad, Mouse enter/leave/down/up, After delay) | CODE | Q2 | yes | prototype settings, flows, interactions, overflow scrolling |
| 305 | Prototype tab | Actions: Navigate to, Change to, Back, Scroll to, Open link, Open overlay, Swap overlay, Close overlay, Set variable, Conditional, Set variable mode | CODE | Q2 | partial | Navigate, Back, Scroll to, Open link, Open/Swap/Close overlay; Change to, Set variable, Conditional, Play/Pause NOT BUILT |
| 306 | Prototype tab | Animation: Instant, Dissolve, Smart animate, Move in/out, Push, Slide in/out; easing curves, spring, duration | CODE | Q2 | partial | Instant, Dissolve, Smart animate (by layer name), Move in/out, Push, Slide in/out; easings incl. springs; custom bezier NOT BUILT |
| 307 | Prototype tab | Scroll behavior: Overflow (no scrolling, horizontal, vertical, both); Position (scroll with parent, fixed, sticky) | CODE | Q2 | yes | prototype settings, flows, interactions, overflow scrolling |
| 308 | Prototype tab | Overlay settings (position, close on click outside, background) | CODE | Q3 | partial | overlays open centred with a dim and close on outside click; position settings NOT BUILT |
| 309 | Prototype tab | Add interactions with AI (Make prototypes) | AI | Q3 | yes | Prototype with Claude (wires interactions between frames) |
| 310 | Top bar | Prototype view ▾ (Present ⌥⌘↩ / Preview ⇧Space) | CODE | Q2 | yes | Present/Preview menu; preview window: previous/next/restart/options/close |
| 311 | Inline preview window | Previous frame, Next frame, Restart prototype, Preview options ▾ (Fit width, Fill screen, Responsive · Follow prototype, Resize window to 100%, Reset aspect ratio), Open in presentation view, Close | CODE | Q2 | yes | Present/Preview menu; preview window: previous/next/restart/options/close |
| 312 | Design tab, nothing selected | Promo card 'Bring third-party agents to Figma' + Set up agents + Close | REMOVED | Q4 | - | promo card for third-party agents |
| 313 | Selection header | Contextual actions row (24x24 icons): Create component, Use as mask, Union + Boolean ▾, Edit object / More actions; text: Create link, Apply variable; frame: Toggle ready for dev status | CODE | Q1 | yes | contextual header icons; 'N selected', Mixed, + to replace mixed |
| 314 | Multi-selection | 'N selected' header, Spacing field, 'Click + to replace mixed content', Export N layers | CODE | Q1 | yes | contextual header icons; 'N selected', Mixed, + to replace mixed |
| 315 | Fill | Check color contrast button | CODE | Q4 | no | NOT BUILT: check colour contrast |
| 316 | Fill | Pattern paint: Select source…, Tile type Rectangular/Hexagonal, scale, spacing ×2, Anchor point 9-grid | LOCAL | Q4 | yes | Pattern = tile a rendered layer as an image fill |
| 317 | Fill | Video paint (Professional only, upgrade message) | LOCAL | Q4 | partial | Video = a still frame of a local video (owner decision 2) |
| 318 | Fill | Shader fills flyout: Create with agents, Search, Created by you, Create new AI | LOCAL | Q4 | partial | Shader = built-in procedural presets + Create with Claude (owner decision 2) |
| 319 | Fill | Image paint: scale mode ▾ (Fill/Fit/Crop/Tile), Rotate 90º, Upload from computer, Make an image, adjustments Exposure/Contrast/Saturation/Temperature/Tint/Highlights/Shadows | CODE | Q2 | yes | image paint picker |
| 320 | Effects | Glass settings: Light angle + Intensity, Refraction, Depth, Dispersion, Frost, Splay (slider + field each) | CODE | Q4 | no | NOT BUILT: 3D transform / perspective / Glass |
| 321 | Effects | Noise settings: Mono/Duo/Multi, Noise size X/Y, Density, Color; Texture: Size X/Y, Radius, Clip to shape; Blur: Uniform/Progressive + radius | CODE | Q4 | partial | noise: size + density (mono only) |
| 322 | Effects | Drop shadow 'Show behind transparent areas' | CODE | Q2 | yes | show behind transparent areas; polygon/star count & ratio; start/end points; individual strokes; size presets |
| 323 | Appearance | Polygon Count; Star count + ratio | CODE | Q2 | yes | show behind transparent areas; polygon/star count & ratio; start/end points; individual strokes; size presets |
| 324 | Stroke | Start point / End point ▾ (None, Round, Square · Line arrow, Triangle arrow, Reversed triangle, Circle arrow, Diamond arrow) + Swap start and end points | CODE | Q2 | yes | show behind transparent areas; polygon/star count & ratio; start/end points; individual strokes; size presets |
| 325 | Stroke | Individual strokes ▾ (All, Top, Bottom, Left, Right · Custom) | CODE | Q2 | yes | show behind transparent areas; polygon/star count & ratio; start/end points; individual strokes; size presets |
| 326 | Appearance | Corner smoothing popover (slider, %, iOS marker) | CODE | Q4 | partial | corner smoothing slider (value stored, not rendered) |
| 327 | Typography | Font size presets 10–128 px; Font style list incl. Variable font axes…, Apply variable…; Wrap style Auto/Pretty/Balance | CODE | Q2 | yes | show behind transparent areas; polygon/star count & ratio; start/end points; individual strokes; size presets |
| 328 | Typography | Type settings Details tab (Hanging punctuation/lists, Paragraph indent, Case, Case-sensitive forms, Capital spacing, Numbers style/position/fractions/slashed zero, Letterforms, Stylistic sets, Character variants, Kerning pairs, More features) and Variable tab (axes sliders) | CODE | Q4 | no | NOT BUILT: OpenType Details tab |
| 329 | Typography | Text styles dialog: Team library ▾, Create style, Search, per-library groups, Edit style | CODE | Q3 | partial | local text styles; team library list removed (network) |
| 330 | Component | Add variant button, Component configuration | CODE | Q2 | yes | Add variant, component configuration, swap dialog, layout guide rows |
| 331 | Instance | Swap instance dialog: search, library ▾ (Created in this file), Settings, component tiles | CODE | Q2 | yes | Add variant, component configuration, swap dialog, layout guide rows |
| 332 | Prototype tab | Flow row: Copy flow link, Remove, Edit flow title, start frame ▾, Edit flow description | CODE | Q3 | partial | flow row: present, rename, description, remove; Copy flow link removed (URL) |
| 333 | Prototype tab | Prototype with Agent | AI | Q3 | yes | Prototype with Claude (wires interactions between frames) |
| 334 | Export | Export <layer> button + Preview toggle | CODE | Q2 | partial | Export <layer> button; Preview toggle NOT BUILT |
| 335 | Layout guide | Guide row: settings, type ▾ (Grid/Columns/Rows), eye, remove; settings Apply variable | CODE | Q2 | yes | Add variant, component configuration, swap dialog, layout guide rows |

### Main menu

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 336 | Top | Back to files | LOCAL | Q2 | yes | Back to files = local file browser |
| 337 | Top | Actions… (search field) | CODE | Q1 | yes | Actions… |
| 338 | File | New design file | CODE | Q2 | yes | File ▸ New design file |
| 339 | File | New FigJam / Slides / Make / Sites / Buzz file | REMOVED | Q4 | - | FigJam/Slides/Make/Sites/Buzz (other cloud products) |
| 340 | File | New from Sketch file… | CODE | Q4 | no | NOT BUILT: import from Sketch (.sketch); File ▸ New ▸ Import file… opens .json/.svg/images (.fig: disabled for now: real-file instances not reliable) |
| 341 | File | Place image/video… | CODE | Q2 | yes | Place image… ⇧⌘K |
| 342 | File | Import… | LOCAL | Q3 | yes | File ▸ New ▸ Import file…; Home ▸ Import; drag and drop |
| 343 | File | Save local copy… | CODE | Q2 | yes | save local copy / export / export frames to PDF |
| 344 | File | Save to version history… | LOCAL | Q3 | yes | local version history |
| 345 | File | Show version history | LOCAL | Q3 | yes | local version history |
| 346 | File | Export… | CODE | Q2 | yes | save local copy / export / export frames to PDF |
| 347 | File | Export frames to PDF… | CODE | Q2 | yes | save local copy / export / export frames to PDF |
| 348 | File | Export as… | REMOVED | Q4 | - | not in the live menu (Print: use Export frames to PDF) |
| 349 | File | Print… | REMOVED | Q4 | - | not in the live menu (Print: use Export frames to PDF) |
| 350 | Edit | Undo / Redo | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 351 | Edit | Copy | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 352 | Edit | Cut | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 353 | Edit | Paste | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 354 | Edit | Paste over selection | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 355 | Edit | Paste to replace | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 356 | Edit | Copy as ▸ Copy as text / Copy as code ▸ (CSS, CSS all layers, iOS, Android) / Copy as SVG / Copy as PNG / Copy link to selection | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 357 | Edit | Duplicate | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 358 | Edit | Delete | CODE | Q1 | yes | undo/redo, copy/cut/paste, paste over selection, paste to replace, copy as (text/CSS/SVG/PNG), duplicate, delete |
| 359 | Edit | Set default properties | CODE | Q4 | no | NOT BUILT: set default properties |
| 360 | Edit | Copy properties / Paste properties | CODE | Q2 | yes | copy/paste properties, pick colour, select all/inverse/none/matching, select all with same … |
| 361 | Edit | Pick color | CODE | Q2 | yes | copy/paste properties, pick colour, select all/inverse/none/matching, select all with same … |
| 362 | Edit | Select all | CODE | Q2 | yes | copy/paste properties, pick colour, select all/inverse/none/matching, select all with same … |
| 363 | Edit | Select inverse | CODE | Q2 | yes | copy/paste properties, pick colour, select all/inverse/none/matching, select all with same … |
| 364 | Edit | Select none | CODE | Q2 | yes | copy/paste properties, pick colour, select all/inverse/none/matching, select all with same … |
| 365 | Edit | Select matching layers | CODE | Q2 | yes | copy/paste properties, pick colour, select all/inverse/none/matching, select all with same … |
| 366 | Edit | Select all with ▸ same properties / fill / stroke / effect / text properties / font / instance / variant | CODE | Q2 | yes | copy/paste properties, pick colour, select all/inverse/none/matching, select all with same … |
| 367 | Edit | Select area (FigJam) | REMOVED | Q4 | - | FigJam |
| 368 | Edit | Find… / Find and replace | CODE | Q2 | yes | Find / Find next / previous / Find and replace |
| 369 | Edit | Spell check ▸ (check spelling, language) | LOCAL | Q4 | yes | spell check = the browser's spell checker in the text editor (on/off) |
| 370 | Edit | Image AI ▸ Remove background / Boost resolution / Expand / Edit image with prompt | REMOVED | Q4 | - | vendor image AI |
| 371 | View | Pixel grid | CODE | Q2 | yes | pixel grid, snap to pixel grid, layout guides, rulers, show slices |
| 372 | View | Snap to pixel grid | CODE | Q2 | yes | pixel grid, snap to pixel grid, layout guides, rulers, show slices |
| 373 | View | Layout guides | CODE | Q2 | yes | pixel grid, snap to pixel grid, layout guides, rulers, show slices |
| 374 | View | Rulers | CODE | Q2 | yes | pixel grid, snap to pixel grid, layout guides, rulers, show slices |
| 375 | View | Slices | CODE | Q2 | yes | pixel grid, snap to pixel grid, layout guides, rulers, show slices |
| 376 | View | Comments | LOCAL | Q3 | yes | local notes visibility |
| 377 | View | Outlines ▸ Show outlines / Show outlines for selection only | CODE | Q3 | yes | Show outlines ⇧⌘O |
| 378 | View | Multiplayer cursors | REMOVED | Q4 | - | multiplayer cursors |
| 379 | View | Pixel preview ▸ | CODE | Q2 | yes | pixel preview, labels, panels, minimize/hide UI, zooms, frames, pages |
| 380 | View | Property labels | CODE | Q2 | yes | pixel preview, labels, panels, minimize/hide UI, zooms, frames, pages |
| 381 | View | Navigation labels | CODE | Q2 | yes | pixel preview, labels, panels, minimize/hide UI, zooms, frames, pages |
| 382 | View | Panels ▸ / Show-hide UI / Minimize UI | CODE | Q2 | yes | pixel preview, labels, panels, minimize/hide UI, zooms, frames, pages |
| 383 | View | Zoom in / Zoom out / Zoom to 100% / Zoom to fit / Zoom to selection | CODE | Q2 | yes | pixel preview, labels, panels, minimize/hide UI, zooms, frames, pages |
| 384 | View | Zoom to previous frame / next frame | CODE | Q2 | yes | pixel preview, labels, panels, minimize/hide UI, zooms, frames, pages |
| 385 | View | Previous page / Next page | CODE | Q2 | yes | pixel preview, labels, panels, minimize/hide UI, zooms, frames, pages |
| 386 | View | Memory usage | CODE | Q4 | yes | memory usage overlay (layers / document / images) |
| 387 | View | Keyboard shortcuts panel | CODE | Q3 | yes | keyboard shortcuts drawer (⌃⇧?) |
| 388 | Object | Group selection / Ungroup selection | CODE | Q1 | yes | group/ungroup, frame selection, auto layout (Suggest = Claude), create component / multiple / combine as variants |
| 389 | Object | Frame selection | CODE | Q1 | yes | group/ungroup, frame selection, auto layout (Suggest = Claude), create component / multiple / combine as variants |
| 390 | Object | Remove frame / Remove group (ungroup) | CODE | Q1 | yes | group/ungroup, frame selection, auto layout (Suggest = Claude), create component / multiple / combine as variants |
| 391 | Object | Add auto layout / Remove auto layout / Suggest auto layout | CODE | Q1 | yes | group/ungroup, frame selection, auto layout (Suggest = Claude), create component / multiple / combine as variants |
| 392 | Object | Create component / Create multiple components / Create component set | CODE | Q1 | yes | group/ungroup, frame selection, auto layout (Suggest = Claude), create component / multiple / combine as variants |
| 393 | Object | Main component ▸ Go to main component / Restore main component / Push changes to main | CODE | Q3 | partial | go to main, push changes to main; restore main component NOT BUILT |
| 394 | Object | Reset all changes / Detach instance | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 395 | Object | Bring to front / Bring forward / Send backward / Send to back | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 396 | Object | Flip horizontal / Flip vertical | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 397 | Object | Rotate 180° / 90° left / 90° right | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 398 | Object | Use as mask | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 399 | Object | Set as thumbnail / Restore default thumbnail | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 400 | Object | Outline stroke | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 401 | Object | Boolean groups ▸ Union / Subtract / Intersect / Exclude selection | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 402 | Object | Flatten | CODE | Q2 | yes | reset/detach, order, flip, rotate, mask, thumbnail, outline stroke, booleans, flatten |
| 403 | Object | Rasterize selection | CODE | Q4 | no | NOT BUILT: rasterize selection (not in the live menu) |
| 404 | Object | Show/Hide selection | CODE | Q2 | yes | show/hide, lock/unlock, hide other layers, collapse layers, remove fill/stroke, swap fill and stroke |
| 405 | Object | Lock/Unlock selection | CODE | Q2 | yes | show/hide, lock/unlock, hide other layers, collapse layers, remove fill/stroke, swap fill and stroke |
| 406 | Object | Hide other layers | CODE | Q2 | yes | show/hide, lock/unlock, hide other layers, collapse layers, remove fill/stroke, swap fill and stroke |
| 407 | Object | Collapse layers | CODE | Q2 | yes | show/hide, lock/unlock, hide other layers, collapse layers, remove fill/stroke, swap fill and stroke |
| 408 | Object | Remove fill / Remove stroke / Swap fill and stroke | CODE | Q2 | yes | show/hide, lock/unlock, hide other layers, collapse layers, remove fill/stroke, swap fill and stroke |
| 409 | Object | Move to page ▸ | CODE | Q3 | yes | Move to page ▸ (context menu, owner decision 4) |
| 410 | Object | Mark as ready for dev | REMOVED | Q4 | - | ready for dev (Dev Mode) |
| 411 | Text | Bold / Italic / Underline / Strikethrough | CODE | Q1 | yes | bold/italic/underline/strikethrough, link, lists, alignment, adjust size/weight/line height/letter spacing |
| 412 | Text | Create link | CODE | Q1 | yes | bold/italic/underline/strikethrough, link, lists, alignment, adjust size/weight/line height/letter spacing |
| 413 | Text | Bulleted list / Numbered list | CODE | Q1 | yes | bold/italic/underline/strikethrough, link, lists, alignment, adjust size/weight/line height/letter spacing |
| 414 | Text | Alignment ▸ left / center / right / justified | CODE | Q1 | yes | bold/italic/underline/strikethrough, link, lists, alignment, adjust size/weight/line height/letter spacing |
| 415 | Text | Adjust ▸ font size / weight / line height / letter spacing up and down | CODE | Q1 | yes | bold/italic/underline/strikethrough, link, lists, alignment, adjust size/weight/line height/letter spacing |
| 416 | Text | Case ▸ Original / Upper / Lower / Title / Small caps | CODE | Q3 | partial | original/upper/lower (title case in Type settings); small caps NOT BUILT |
| 417 | Text | Text direction ▸ LTR / RTL | CODE | Q4 | partial | sets alignment only (no RTL shaping) |
| 418 | Text | Spell check ▸ (on/off, language, add to dictionary) | LOCAL | Q4 | yes | browser spell check on/off |
| 419 | Text | Rewrite this / Translate to / Shorten (Figma AI) | AI | Q3 | yes | Claude actions: Write copy, Translate text, Shorten text (Plugins / Tools / ⌘K) |
| 420 | Arrange | Align left / horizontal centers / right / top / vertical centers / bottom | CODE | Q2 | yes | align, round to pixel, tidy up, distribute (spacing and edges), pack |
| 421 | Arrange | Round to pixel | CODE | Q2 | yes | align, round to pixel, tidy up, distribute (spacing and edges), pack |
| 422 | Arrange | Tidy up | CODE | Q2 | yes | align, round to pixel, tidy up, distribute (spacing and edges), pack |
| 423 | Arrange | Distribute horizontal spacing / vertical spacing | CODE | Q2 | yes | align, round to pixel, tidy up, distribute (spacing and edges), pack |
| 424 | Arrange | Distribute left / horizontal centers / right / top / vertical centers / bottom | CODE | Q2 | yes | align, round to pixel, tidy up, distribute (spacing and edges), pack |
| 425 | Arrange | Pack horizontal / Pack vertical | CODE | Q2 | yes | align, round to pixel, tidy up, distribute (spacing and edges), pack |
| 426 | Vector | Join selection / Smooth join selection | CODE | Q3 | yes | join / smooth join / delete and heal (vector edit) |
| 427 | Vector | Delete and heal selection | CODE | Q3 | yes | join / smooth join / delete and heal (vector edit) |
| 428 | Vector | Flatten / Outline stroke / Reverse path direction | CODE | Q3 | partial | flatten, outline stroke, split, simplify; reverse path direction NOT BUILT |
| 429 | Vector | Offset path / Simplify path | CODE | Q4 | yes | Offset vector…, Simplify vector |
| 430 | Plugins | Recent / saved plugins, Run last plugin | LOCAL | Q3 | yes | Claude actions list, Run last plugin ⌥⌘P, Manage plugins → Tools tab |
| 431 | Plugins | Manage plugins… | LOCAL | Q3 | yes | Claude actions list, Run last plugin ⌥⌘P, Manage plugins → Tools tab |
| 432 | Plugins | Development ▸ New plugin… / Import plugin from manifest… / Open console / Hot reload / Use developer VM | REMOVED | Q4 | - | plugin development, community plugins/widgets (network) |
| 433 | Plugins | Find more plugins… | REMOVED | Q4 | - | plugin development, community plugins/widgets (network) |
| 434 | Widgets | Recent widgets / Find more widgets / Development ▸ New widget, Import widget from manifest | REMOVED | Q4 | - | plugin development, community plugins/widgets (network) |
| 435 | Preferences | Snap to geometry / Snap to objects / Snap to pixel grid | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 436 | Preferences | Keep tool selected after use | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 437 | Preferences | Highlight layers on hover | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 438 | Preferences | Rename duplicated layers | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 439 | Preferences | Show dimensions on objects | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 440 | Preferences | Hide canvas UI during changes | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 441 | Preferences | Keyboard zooms into selection | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 442 | Preferences | Use number keys for opacity | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 443 | Preferences | Use scroll wheel zoom | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 444 | Preferences | Use old shortcuts for outlines | CODE | Q4 | no | NOT BUILT: old outline shortcuts preference |
| 445 | Preferences | Use smart quotes/symbols | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 446 | Preferences | Show Agents on canvas | REMOVED | Q4 | - | agents on canvas / open links in desktop app / AI chat sounds |
| 447 | Preferences | Nudge amount… | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 448 | Preferences | Theme ▸ Light / Dark / System (Follow system) | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 449 | Preferences | Color profile ▸ | CODE | Q4 | no | NOT BUILT: colour profile, keyboard layout, accessibility settings |
| 450 | Preferences | Keyboard layout… | CODE | Q4 | no | NOT BUILT: colour profile, keyboard layout, accessibility settings |
| 451 | Preferences | Accessibility settings ▸ Adapt content for screen readers | CODE | Q4 | no | NOT BUILT: colour profile, keyboard layout, accessibility settings |
| 452 | Preferences | Permissions and helpers (local network access, font installer) | REMOVED | Q4 | - | permissions for the vendor's local helper (font agent) |
| 453 | Preferences | Open links in desktop app | REMOVED | Q4 | - | agents on canvas / open links in desktop app / AI chat sounds |
| 454 | Preferences | Flip shift-scroll / Right-click and drag to pan (verify) | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 455 | Libraries | Libraries… | LOCAL | Q3 | yes | Libraries = this file's assets |
| 456 | Help and account | Help page / Ask the community / Video tutorials / Release notes / Legal summary | REMOVED | Q4 | - | help website links, account, desktop app links, troubleshooting, AI credits, font helper |
| 457 | Help and account | Keyboard shortcuts | CODE | Q3 | yes | Keyboard shortcuts |
| 458 | Help and account | Account settings / Log out / Switch account | REMOVED | Q4 | - | help website links, account, desktop app links, troubleshooting, AI credits, font helper |
| 459 | Help and account | Change language | LOCAL | Q4 | yes | Language: English / 简体中文 |
| 460 | Help and account | Get desktop app / Open in desktop app | REMOVED | Q4 | - | help website links, account, desktop app links, troubleshooting, AI credits, font helper |
| 461 | Help and account | Troubleshooting ▸ (same as shell) | REMOVED | Q4 | - | help website links, account, desktop app links, troubleshooting, AI credits, font helper |
| 462 | Preferences | Ctrl+click opens right click menus | CODE | Q3 | yes | preferences (snapping, keep tool, hover highlight, rename duplicates, dimensions, hide UI during changes, keyboard zoom, number keys, wheel zoom, smart quotes, nudge, theme, right-click pan, Ctrl+click menus) |
| 463 | Top | AI balance ▸ | REMOVED | Q4 | - | help website links, account, desktop app links, troubleshooting, AI credits, font helper |
| 464 | Top | Open in desktop app | REMOVED | Q4 | - | help website links, account, desktop app links, troubleshooting, AI credits, font helper |
| 465 | Edit | Copy as animated SVG | CODE | Q4 | no | NOT BUILT: copy as animated SVG |
| 466 | Object | Wrap in new section | CODE | Q3 | yes | wrap in section, convert section/frame, more layout options, remove interactions / delete contents |
| 467 | Object | Convert to section / Convert to frame | CODE | Q3 | yes | wrap in section, convert section/frame, more layout options, remove interactions / delete contents |
| 468 | Object | Build this with code | LOCAL | Q3 | yes | Build this with code = generated HTML/CSS + Ask Claude to improve |
| 469 | Object | More layout options ▸ (Suggest auto layout, Remove all auto layout, Lock/Unlock aspect ratio, Resize to fit, Set width/height to hug, Set width/height to fill) | CODE | Q3 | yes | wrap in section, convert section/frame, more layout options, remove interactions / delete contents |
| 470 | Object | Slots ▸ (Convert to slot, Convert to frame, Wrap in new slot, Reset slot) | CODE | Q4 | no | NOT BUILT: slots |
| 471 | Object | Remove interactions / Delete contents | CODE | Q3 | yes | wrap in section, convert section/frame, more layout options, remove interactions / delete contents |
| 472 | View | Annotations | REMOVED | Q4 | - | annotations (Dev Mode handoff) |
| 473 | View | Mask outlines / Frame outlines | CODE | Q3 | yes | mask/frame outlines, find frames, text vertical align, flip while resizing, invert zoom, right-click pan |
| 474 | View | Switch to Draw / Switch to Dev Mode | CODE | Q3 | partial | Switch to Draw; Dev Mode not built (owner decision 1) |
| 475 | View | Find previous frame / Find next frame | CODE | Q3 | yes | mask/frame outlines, find frames, text vertical align, flip while resizing, invert zoom, right-click pan |
| 476 | Text | Text align top / middle / bottom | CODE | Q3 | yes | mask/frame outlines, find frames, text vertical align, flip while resizing, invert zoom, right-click pan |
| 477 | Preferences | Flip objects while resizing | CODE | Q3 | yes | mask/frame outlines, find frames, text vertical align, flip while resizing, invert zoom, right-click pan |
| 478 | Preferences | Invert zoom direction | CODE | Q3 | yes | mask/frame outlines, find frames, text vertical align, flip while resizing, invert zoom, right-click pan |
| 479 | Preferences | Use ⌘⌥↑/↓ to rotate layers | CODE | Q4 | no | NOT BUILT: ⌘⌥↑/↓ rotate preference |
| 480 | Preferences | Play audio notifications in AI chat | REMOVED | Q4 | - | agents on canvas / open links in desktop app / AI chat sounds |
| 481 | Preferences | Right-click and drag to pan | CODE | Q3 | yes | mask/frame outlines, find frames, text vertical align, flip while resizing, invert zoom, right-click pan |
| 482 | Help and account | Open font settings | REMOVED | Q4 | - | help website links, account, desktop app links, troubleshooting, AI credits, font helper |

### Help & resources (?)

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 483 | Bottom-right of canvas | Help and resources button | CODE | Q4 | yes | ? button: keyboard shortcuts, Ask Claude for help, language (sits in a reserved strip so it never covers a control) |
| 484 | ? menu | Help Center, Support Forum, YouTube videos, Release notes, Legal summary · Submit feedback, Ask the community, Contact support, Report abuse · Keyboard shortcuts ⌃⇧? · Change keyboard layout…, Change language… | REMOVED | Q4 | - | help centre, forum, videos, release notes, feedback, community, support (web links) |

### Context menu

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 485 | Canvas, on object | Copy / Paste here / Paste to replace / Cut | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 486 | Canvas, on object | Copy/Paste as ▸ (Copy as text, code ▸ CSS/iOS/Android, SVG, PNG; Copy properties, Paste properties; Copy link) | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 487 | Canvas, on object | Select layer ▸ (layers under the cursor, locked ones with padlock) | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 488 | Canvas, on object | Select matching layers | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 489 | Canvas, on object | Bring to front / Bring forward / Send backward / Send to back | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 490 | Canvas, on object | Group selection / Ungroup / Frame selection | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 491 | Canvas, on object | Add auto layout / Remove auto layout | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 492 | Canvas, on object | Create component / Detach instance / Go to main component / Reset all changes | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 493 | Canvas, on object | Plugins ▸ / Widgets ▸ | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 494 | Canvas, on object | Show/Hide / Lock/Unlock | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 495 | Canvas, on object | Flip horizontal / Flip vertical | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 496 | Canvas, on object | Use as mask | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 497 | Canvas, on object | Outline stroke / Flatten / Boolean ▸ / Rasterize selection | CODE | Q2 | partial | outline stroke / flatten / boolean; rasterize NOT BUILT |
| 498 | Canvas, on object | Set as thumbnail | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 499 | Canvas, on object | Move to page ▸ | CODE | Q1 | yes | canvas context menu items as in the original (plus Cut, Select layer ▸, Move to page ▸ per owner decision 4) |
| 500 | Canvas, on object | Mark as ready for dev / Copy link to selection / Add comment | REMOVED | Q4 | - | ready for dev / links (network) |
| 501 | Canvas, on object | AI ▸ (Rename layers, Replace content, Rewrite/Translate/Shorten, Make prototype, Edit image) | AI | Q3 | yes | Plugins ▸ = Claude actions (rename, replace content, write copy…) |
| 502 | Canvas, empty area | Paste here / Show/Hide UI / Rulers / Plugins ▸ / Widgets ▸ / Select all | CODE | Q2 | yes | empty-canvas menu, frame-title menu, instance, component set and section menus |
| 503 | Text editing | Spelling suggestions / Add to dictionary / Undo / Redo / Cut / Copy / Paste / Select all | CODE | Q3 | partial | text editing menu: copy/paste/paste and match style; spelling suggestions come from the browser |
| 504 | Frame name on canvas | Right-click frame title = object menu; double-click renames | CODE | Q2 | yes | empty-canvas menu, frame-title menu, instance, component set and section menus |
| 505 | Image layer | Replace image / Crop / Copy as PNG / Edit image (AI) | CODE | Q3 | partial | image layers use the normal menu (Copy as PNG etc.); crop is in the image fill picker |
| 506 | Instance | Swap instance / Reset all changes / Detach / Go to main / Push changes | CODE | Q2 | yes | empty-canvas menu, frame-title menu, instance, component set and section menus |
| 507 | Component set | Add variant / Create component set | CODE | Q2 | yes | empty-canvas menu, frame-title menu, instance, component set and section menus |
| 508 | Section | Rename / Ungroup section / Mark as ready for dev / Collapse | CODE | Q2 | yes | empty-canvas menu, frame-title menu, instance, component set and section menus |
| 509 | Vector edit mode | Delete point / Delete and heal / Mirror handles ▸ / Corner radius | CODE | Q4 | partial | vector edit uses the canvas menu; point mirroring is in the Vector panel |
| 510 | Prototype tab connection | Remove interaction / Set as flow starting point | CODE | Q4 | no | NOT BUILT: right-click menu on prototype connections (remove via the interaction row −) |

### Popover

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 511 | Fill swatch | Color picker: Custom tab / Libraries tab (styles, variables) | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |
| 512 | Color picker | Paint type row: Solid, Linear, Radial, Angular, Diamond, Image, Video, Pattern, Noise, Texture | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |
| 513 | Color picker | Saturation/brightness square, hue slider, alpha slider, eyedropper | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |
| 514 | Color picker | Colour model ▾ Hex / RGB / CSS / HSL / HSB + values | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |
| 515 | Color picker | On this page / document colours swatches | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |
| 516 | Color picker | Gradient stop bar (click add, drag, Delete remove, flip, rotate) | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |
| 517 | Color picker | + Create style / apply variable | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |
| 518 | Image fill picker | Image mode, Choose image…, adjustments sliders | CODE | Q1 | yes | colour picker: Custom/Libraries tabs, paint types, SV square, hue/alpha, Hex/RGB/CSS/HSL/HSB, page swatches, gradient stops, styles & variables, image paint |

### Dialog

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 519 | Create style | Name, description, Create style | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 520 | Edit style | Name, description, properties, Publish (team) | CODE | Q4 | partial | click a colour style in the Styles list to edit its colour (linked layers follow, one undo step; added in QA r1); text/effect/grid styles: rename/delete from the row menu; publish removed |
| 521 | Rename layers (multiple selected, ⌘R) | Rename to (with $n, $&), Match/Replace with, Start from, Ascending/descending | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 522 | Nudge amount | Small nudge (1), Big nudge (10) | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 523 | Save to version history | Title, description, Save | LOCAL | Q3 | yes | save to version history (local), Libraries (this file), Share (local save/export) |
| 524 | Interaction details | Trigger, action, destination, animation, easing, duration, preserve scroll, reset state | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 525 | Libraries modal | This file (Publish…), Updates, Libraries (team/org/UI kits), Add to file | LOCAL | Q3 | yes | save to version history (local), Libraries (this file), Share (local save/export) |
| 526 | Publish library | Description, changes list, Publish | REMOVED | Q4 | - | publish library, move-to-team prompt, Dev Mode upgrade gate |
| 527 | Share | Invite by email, permissions, Copy link, link settings, Share to community, Embed | LOCAL | Q3 | yes | save to version history (local), Libraries (this file), Share (local save/export) |
| 528 | Font picker | Search, filter (All, Local, Shared, Google…), preview, recently used | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 529 | Missing fonts | Replace fonts dialog (from notifications) | CODE | Q4 | no | NOT BUILT: missing-fonts and colour-profile dialogs (missing fonts fall back to Inter/system) |
| 530 | Color profile | sRGB / Display P3 + convert | CODE | Q4 | no | NOT BUILT: missing-fonts and colour-profile dialogs (missing fonts fall back to Inter/system) |
| 531 | Export progress / Export dialog | Exporting N layers, saves to Downloads/zip | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 532 | Import (drag .fig/.sketch/images) | Import progress; .fig creates a new file | REMOVED | Q2 | - | disabled for now: real-file instances not reliable (.fig import is off in this version; dropping a .fig says so; SVG, images and the app's .json still import) |
| 533 | Plugins manage / plugin run window | Plugin UI iframe window | LOCAL | Q3 | yes | plugin windows → Claude actions run through Ask Claude |
| 534 | Frame presets list | Phone, Tablet, Desktop, Presentation, Watch, Paper, Social media, Figma Community, Archive | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 535 | Variables modal / edit variable | Name, type, value per mode, scoping, code syntax | CODE | Q3 | partial | variables edited in the table; scoping/code syntax NOT BUILT |
| 536 | Crop image | Crop handles on canvas + Done | CODE | Q3 | partial | crop: Zoom/X/Y fields in the image picker; on-canvas crop handles NOT BUILT |
| 537 | Prototype settings | Device, model, rotation, background, flow list | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 538 | Actions (⌘K) | Tabs All / Assets / Plugins & widgets; Suggestions; Common settings toggles (Show rulers, Snap to pixel grid, Minimize UI, Show/Hide UI, Multiplayer cursors), Nudge amount…, Keyboard shortcuts, Account settings | CODE | Q2 | yes | dialogs: create style, rename layers ($& $n), nudge amount, interaction details, font picker, export, import, frame presets, prototype settings, actions |
| 539 | Move file prompt | 'Want to get ideas from teammates?' Move to team; starter plan limit warning + Upgrade; Cancel / Move file | REMOVED | Q4 | - | publish library, move-to-team prompt, Dev Mode upgrade gate |
| 540 | Dev Mode gate | Upgrade to work in Dev Mode: Upgrade to Professional / Back to Design Mode / remote MCP link | REMOVED | Q4 | - | publish library, move-to-team prompt, Dev Mode upgrade gate |

### Panel

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 541 | Version history (right) | Versions list, autosaves, named versions, Restore, Duplicate, Copy link, Edit info, Show autosave versions | LOCAL | Q3 | partial | version history opens as a dialog (restore / duplicate), not a right-side panel |
| 542 | Keyboard shortcuts tray | Tabs by category + Layout tab; used shortcuts highlighted | CODE | Q3 | yes | keyboard shortcuts drawer; find in the layers panel |
| 543 | Find and replace (left) | Search field, filters, results by page; Replace field, Replace / Replace all | CODE | Q3 | yes | keyboard shortcuts drawer; find in the layers panel |

### Figma AI

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 544 | Actions menu (⌘K) | Make designs (First Draft) | AI | Q3 | yes | Generate a screen |
| 545 | Actions menu | Make prototypes / Add interactions | AI | Q3 | yes | Prototype with Claude |
| 546 | Actions menu + context | Rename layers | AI | Q3 | yes | Rename layers |
| 547 | Actions menu | Replace content | AI | Q3 | yes | Replace content |
| 548 | Actions menu / Text menu | Rewrite this / Translate to / Shorten | AI | Q3 | yes | Write copy / Translate text / Shorten text |
| 549 | Actions menu / toolbar image | Make an image / Edit image with prompt | AI | Q4 | partial | Make an icon (vector) instead of a raster image; Claude cannot make bitmaps |
| 550 | Actions menu / toolbar image | Remove background | REMOVED | Q4 | - | image models / asset search / plugin & shader generation need the vendor's servers |
| 551 | Image | Expand image / Isolate object / Erase object / Boost resolution / Vectorize image | REMOVED | Q4 | - | image models / asset search / plugin & shader generation need the vendor's servers |
| 552 | Actions menu | Find more like this / AI asset search | REMOVED | Q4 | - | image models / asset search / plugin & shader generation need the vendor's servers |
| 553 | Canvas | On-canvas Agents prompt box (select layer → Agents) | AI | Q3 | yes | ⌘↩ on a selection opens Ask Claude with the selection as context |
| 554 | Agents sidebar | Chat, Undo in chat, connect library, skills, MCP connectors, web search | AI | Q3 | partial | chat, preview of changes, Apply/Discard, Undo per request; connectors/skills/web search removed |
| 555 | Vector | Generate and edit vectors with Figma AI | AI | Q4 | yes | Make an icon: Claude draws editable vector paths |
| 556 | Code layers | Code layer from prompt, Open code editor, Extract designs | AI | Q4 | yes | Build with code (Claude writes HTML/CSS) |
| 557 | Agents | Generate plugins / shaders with the agent | REMOVED | Q4 | - | image models / asset search / plugin & shader generation need the vendor's servers |

### Networked

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 558 | Dev Mode | Dev Mode toggle and whole Dev Mode UI (inspect, code, ready for dev, Code Connect, annotations view, compare changes) | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |
| 559 | Comments | Comment pins, threads, @mentions, resolve, filters, emoji reactions | LOCAL | Q3 | yes | local notes (pin, write, resolve, delete) instead of threaded comments |
| 560 | Multiplayer | Avatars, follow/observation mode, spotlight, cursor chat (/), stamps/emotes, high-fives, audio | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |
| 561 | Branching | Create branch, review, merge | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |
| 562 | Libraries | Publish, update, accept updates, swap libraries | LOCAL | Q3 | partial | local components and styles; publishing removed |
| 563 | Version history | Cloud autosave versions | LOCAL | Q2 | yes | local versions, local file browser |
| 564 | File browser | Recents, Drafts, Teams, folders, Community, search, trash | LOCAL | Q2 | yes | local versions, local file browser |
| 565 | Community | Publish file/plugin/widget, duplicate community files | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |
| 566 | Account | Plan, upgrade, seats, AI credits, settings, notifications | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |
| 567 | Cross-product links | FigJam, Slides, Sites, Make, Buzz, Weave entry points | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |
| 568 | Prototype | Present in browser / mobile app mirror / share prototype link / prototype comments | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |
| 569 | Fonts | Shared/org fonts, Adobe fonts, font installer helper | REMOVED | Q4 | - | Dev Mode (owner decision 1), multiplayer, branching, community, accounts, other products, shared prototypes, shared fonts |

### Present mode

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 570 | Presentation view | Prototype player: frame, device frame, flow list, restart (R), hotspot hints, comments, options ▾ (fit, size), Share | CODE | Q2 | yes | in-app player (owner decision 3) with flows list, hotspots, R restart, Esc close |
| 571 | Options ▾ | Actual size (100%), Fit width and height Z · Fit width, Responsive, Fill screen · Advanced settings ▸ (Enable Figma shortcuts, Show hints on click, Make available offline, Accessibility settings…), Hide UI ⌘\ | CODE | Q3 | partial | Actual size, Fit width and height (Z), Fit width, hotspot hints; Responsive / Fill screen NOT BUILT |
| 572 | Header | Open flows list (sidebar: flows, description), file name ▾ (Open in editor), Share prototype, Enter full screen (F) | CODE | Q2 | yes | in-app player (owner decision 3) with flows list, hotspots, R restart, Esc close |

### Behaviour

| # | where | control | impl | quadrant | built | in this app / reason |
|---|---|---|---|---|---|---|
| 573 | Canvas | Pan: Space-drag, two-finger scroll, middle mouse, arrow keys with nothing selected (Shift = more) | CODE | Q1 | yes | canvas behaviours as in the original |
| 574 | Canvas | Zoom: ⌘-scroll / pinch, Z tool (click, ⌥ out, drag area), +/-, ⇧0/1/2 | CODE | Q1 | yes | canvas behaviours as in the original; hold Z zoom tool added in QA r1 (it was missing) |
| 575 | Canvas | Open file at Zoom to fit; zoom kept per tab | CODE | Q1 | yes | canvas behaviours as in the original |
| 576 | Selection | Click selects top-level parent; double-click / ↩ goes one level down; ⇧↩ parent; Tab / ⇧Tab siblings | CODE | Q1 | yes | canvas behaviours as in the original |
| 577 | Selection | Deep select: ⌘-click (Ctrl) and ⌘-marquee select nested layers | CODE | Q1 | yes | canvas behaviours as in the original |
| 578 | Selection | Marquee from empty canvas; Shift adds/removes; top-level frame marquee selects only top-level | CODE | Q1 | yes | canvas behaviours as in the original |
| 579 | Selection | Keyboard box selection tool | CODE | Q4 | no | NOT BUILT: keyboard box selection (⌥Space) |
| 580 | Move | Arrow nudge 1 / Shift 10 (configurable); ⌥-drag duplicate; ⇧ axis lock; ⌘ while dragging ignores snapping/auto layout reorder | CODE | Q1 | yes | canvas behaviours as in the original |
| 581 | Resize | 8 handles, ⇧ keeps ratio, ⌥ from centre, ⌘ ignore constraints while resizing frames; ⌘-arrows resize by nudge | CODE | Q1 | yes | canvas behaviours as in the original |
| 582 | Rotate | Hover just outside a corner shows rotate cursor; ⇧ snaps 15°; rotation origin can be moved | CODE | Q1 | yes | canvas behaviours as in the original |
| 583 | Measure | Hold ⌥ (Alt) and hover: red distances to hovered layer/parent; with auto layout shows padding/gap | CODE | Q1 | yes | canvas behaviours as in the original |
| 584 | Smart guides | Red snapping lines to edges/centres, equal spacing (pink) indicators, snap to pixel grid | CODE | Q1 | yes | canvas behaviours as in the original |
| 585 | Smart selection | Equal-spaced selection shows pink spacing handles; drag handles to change gap; drag pink dots to reorder | CODE | Q3 | no | NOT BUILT: smart selection spacing handles |
| 586 | Auto layout | Dragging a child reorders within the stack (blue insertion line); ⌘-drag to place absolutely/out | CODE | Q2 | partial | dragging a child in auto layout reorders it on drop; no live insertion line |
| 587 | Auto layout | Canvas handles: drag pink padding/gap regions; ⇧ for 10 steps; Alt for symmetric padding | CODE | Q3 | no | NOT BUILT: on-canvas padding/gap handles |
| 588 | Frames | Drawing a frame around objects nests them; dropping objects into a frame re-parents; frame name label above top-left, double-click to rename | CODE | Q1 | yes | canvas behaviours as in the original |
| 589 | Text | Click = auto width; drag = fixed; Esc leaves editing keeping selection; ⌘↩ (commit) | CODE | Q1 | yes | canvas behaviours as in the original |
| 590 | Fields | Scrub field labels, equations (+ - * /), arrow up/down with Shift ×10, mixed values show "Mixed" | CODE | Q1 | yes | canvas behaviours as in the original |
| 591 | Opacity keys | 1 = 10% … 0 = 100%; two quick digits = exact % | CODE | Q1 | yes | canvas behaviours as in the original |
| 592 | Duplicate | ⌘D repeats last offset (smart duplicate) | CODE | Q1 | yes | canvas behaviours as in the original |
| 593 | Undo | Undo history per file/session; ⌘Z | CODE | Q1 | yes | canvas behaviours as in the original |
| 594 | Autosave | Continuous cloud save; offline changes cached in IndexedDB up to 30 days | LOCAL | Q1 | yes | autosave to IndexedDB on this computer (≈0.7 s after a change), two windows merge by layer |
| 595 | Pages | Each page has its own canvas and zoom; PageUp/PageDown switch | CODE | Q1 | yes | canvas behaviours as in the original |
| 596 | Layer names | Duplicates keep name (unless "Rename duplicated layers") | CODE | Q1 | yes | canvas behaviours as in the original |
| 597 | Image drop | Dropping images creates rectangles with image fill; multiple images placed in a row / with Place image cursor | CODE | Q1 | yes | canvas behaviours as in the original |
| 598 | Paste | Paste places in the selected frame at same position if fits, else centre of view; ⇧⌘V paste over | CODE | Q1 | yes | canvas behaviours as in the original |
| 599 | Vector edit | Double-click/↩ enters; click segment adds point; ⌘ bend; ⌫ deletes; ⇧⌫ delete and heal; Esc exits | CODE | Q1 | yes | canvas behaviours as in the original |
| 600 | Handles mirroring | No mirroring / Mirror angle / Mirror angle and length | CODE | Q1 | yes | canvas behaviours as in the original |
| 601 | Snapping | Hold Ctrl to temporarily disable snap to geometry/objects; frames, sections, components always snap to pixel grid | CODE | Q1 | yes | canvas behaviours as in the original |
| 602 | Guides | Click-drag from ruler creates guide; ⌥-drag shows distance; drag back to ruler / Delete / right-click Remove guide; frame guides belong to the frame | CODE | Q1 | yes | canvas behaviours as in the original |
| 603 | Auto layout alignment box | Arrow keys set alignment, W/A/S/D to edge, B baseline, X toggles gap between; ⌘-click padding edits all sides | CODE | Q4 | no | NOT BUILT: keyboard control of the auto layout alignment box |
| 604 | Canvas | Canvas scrollbars appear at the right/bottom edges | CODE | Q4 | partial | thin scroll indicators at the canvas edges (not draggable) |
| 605 | Section | New section default: fill 444444, stroke FFFFFF 10%, radius 2 | CODE | Q1 | yes | canvas behaviours as in the original |

## Independent QA r1 (2026-12-02)

Fresh-eyes QA with its own suites (none of the builder's scripts or result files were used as evidence). Scripts and results: `research/alt-src/figma/qa-r1/` (suites `a1`–`a8`, `b`, `c1`–`c3`, `d`, `e`, `f`, `g`, `h`, `i`; results in `out/*.json`). Playwright + Chrome headless, real mouse and keyboard, CDP IME composition; exports decoded outside the browser (PNG/JPG with PIL at sample points and sizes, PDF with poppler `pdfinfo`/`pdftoppm`, SVG parsed and re-rendered). Review screenshots: `research/alt-src/figma/review/qa-r1/` (65 plain images: default view, each selection kind, main menu, tool flyouts, context menu, prototype tab, Ask Claude, assets, widths 1366–600; en/zh × dark/light).

### Found and fixed
| sev | problem | fix |
|---|---|---|
| P0 | Layers disappeared from the canvas after panning or zooming: the culling test compared a box in canvas pixels with a view rectangle in world units (a rectangle panned 600 px down was no longer drawn). | Culling now uses canvas-pixel boxes on both sides; effect padding scaled. |
| P1 | Opacity of a group or frame was applied per child (overlaps showed through; a 50 % frame showed its own fill through its children), in the canvas and in every export. | Translucent groups/frames and any layer with several paints/effects are drawn into an offscreen layer and composited once (canvas, PNG/JPG/PDF and Present). |
| P1 | Layer blend modes did nothing: each paint reset the composite operation to normal (Multiply yellow over cyan stayed yellow). | Blend modes composite the layer; paint-level blend only overrides when set. |
| P1 | Rotation sign reversed vs the original: typing 90 turned the layer clockwise; .fig files showed negated angles. | Field, rotate-drag label and Claude's view use the original's convention (positive = counter-clockwise); the model is unchanged. |
| P1 | "Ignore auto layout (absolute position)" (Q1, marked built) had no control. | Absolute position button at the end of the X/Y row for children of auto layout frames; the layer keeps its place. |
| P1 | No on-canvas gradient handles. | While a gradient fill of one layer is edited, start/end (and width) handles are drawn on the canvas and can be dragged; one undo step on close. |
| P1 | ⌘Z while typing in a new text box ended editing and kept the text; ⇧⌘Z did nothing while editing. | Per-session undo/redo stack for typing, IME commits, styling and lists; falls back to the old behaviour when the stack is empty. |
| P1 | Swapping an instance to another variant (variant dropdown, Swap instance) kept the old variant's own fill/radius/effects. | Swap keeps the old base so un-overridden properties take the new component's values; overrides stay. |
| P1 | Scale tool (K): dragging a selection handle did a plain resize (stroke, radius, effects not scaled). | Handles scale when the Scale tool is active. |
| P1 | Two windows saving at the same moment overwrote each other (read and write were separate transactions; one window's new layer was lost on disk). | Read–merge–write in one IndexedDB transaction; the dirty flag is only cleared if nothing changed during the save. |
| P1 | Main menu › Object was taller than an 873 px window and did not scroll: Show/Hide, Lock/Unlock, Hide other layers, Remove fill/stroke and Swap fill and stroke were unreachable. | Menus taller than the window scroll. |
| P1 | Hold-Z zoom tool (row 574, marked built) missing. | Z + click zooms in, Z + ⌥-click zooms out, Z + drag zooms to the area. |
| P2 | Clicking a colour style in the page's Styles list did nothing (no way to edit a style). | Click opens the colour picker for the style; linked layers follow; other style kinds open Rename/Delete. |
| P2 | Comment (note) dates and the file's created date were clamped to 1970 on load. | Timestamps keep their range. |
| P2 | Offline: Subtract/Intersect/Exclude silently drew a union when the shape library could not load. | A message says why. |
| P2 | Main menu › Object › Boolean groups enabled with nothing selected. | Disabled without a selection. |
| P2 | Installed window: the window-bar buttons reached 2 px into the 8 px drag strip. | Buttons moved below the strip. |

### Open (not fixed)
| sev | item |
|---|---|
| P2 | Ellipse arc (start/sweep/ratio, donut) is not in the inventory and not built; `arc` data is dropped on load and .fig arcs draw as full ellipses. |
| P2 | SVG import: gradient fills are lost, a rotated rectangle comes back as an unrotated path, multi-script text is split into one text layer per run. SVG export → browser render matches the PNG export. |
| P2 | PDF export is a 2× raster (no selectable text); the owner decisions do not ask for vector PDF. |
| P2 | First prototype connection does not create a flow starting point automatically (the original creates "Flow 1"). |
| P2 | Copy + paste of a main component pastes another main component (⌘D gives an instance); the original pastes an instance (not verified live). |
| P2 | Two windows editing the same layer at the same moment: the later save wins for that layer (other layers merge). |
| P3 | Drop-shadow spread draws rounded corners on square shapes; "Corner radius" shows "Mixed" right after switching to individual corners with equal values; "Hug × 52" size label for a hug/hug frame; Actions row in the main menu has no search icon; plain `\` (select parent) and ⇧I (component search) not bound; menu items that are no-ops in the current state stay enabled (as in the original). |

### Suites on the final build
All suites re-run on the final shipped file: a1 40/40, a2 33/33, a3 22/22, a4 35/35, a5 26/27 (test assumption), a6 6/6 + 6/6, a7 10/11 (open P2 flow start), a8 21/21, b 27/27, c1 8/9 (open P2 arc), c2 24/24, c3 17/19 (expected instance expansion; open P2 SVG import), d 13/13, e menus en+zh 0 throws, 20 state no-ops each, f 26/26, g 9/11 and h 2/3 (false positives: brand name, "Minimize UI"), i 16/16. Details: `research/alt-src/figma/qa-r1/RESULTS.md`.

### Quadrant-one test matrix (summary)
All 176 Q1 rows were exercised through the real UI by the suites above (rows grouped by area; per-check results in `out/*.json`): pages and layers panel (a5, a8), tools and flyouts (a1, a4, g), Design tab sections incl. auto layout, constraints, appearance, fill/stroke/effects, typography (a1, a2, a3, a8), selection/move/resize/rotate/snapping/measure (a1, a4, a8), vector edit and pen (a4), components/instances/variants/styles/variables (a3, c1), clipboard and paste variants (a5, a8), zoom/pan (a8, d), menus and context menus en+zh (e), export (b, c3), undo/redo and persistence (a6: 320 + 360 random real-input operations, 295 undo and redo steps compared, c1). Rows found wrong are the P1 lines above (262, 574, 269, 247, 516 gradient handles, 164 Scale, 593 undo while typing, 242 swap, 350/388-391 menu reachability); all fixed and re-tested.

### Not tested
Real Claude answers (stub only); file exchange with the real Figma; the installed app on the owner's machine; Safari pinch gestures; real IME candidate windows (CDP composition only).

## Independent QA r2 (2026-12-02)

Second fresh-eyes round, aimed at r1's own fixes (layer compositing, rotation sign, save transaction) and at areas r1 covered thinly. Own suites only (r1's scripts were re-run afterwards as a regression check, not as evidence). Scripts and results: `research/alt-src/figma/qa-r2/` (`s1`–`s16`, results in `out/*.json`, runner `run_all.sh`). Playwright + Chrome headless, real mouse and keyboard, CDP IME composition (Enter sent with keyCode 229 during composition); known-answer pixels compared on the canvas at zooms 10 %–6400 % and after pans, in the PNG render and in the exported SVG re-rendered by the browser. Review screenshots: `research/alt-src/figma/review/qa-r2/`.

### Found and fixed
| sev | problem | fix |
|---|---|---|
| P0 | An image added while the computer's storage for the app was full was never written: the save failed, and once space was free the file saved without the image bytes (image gone after reopening). | Image writes that fail stay pending and are written before the next save; the save fails (and the file stays unsaved) until they are on disk. |
| P0 | Two or three windows on one file lost layers (2 of 4 runs): a window that edited while a read triggered by another window's save was in flight had its document replaced by the older disk copy, and edits made during a save were overwritten by the merged document and marked saved. | The disk copy is only applied when nothing changed in this window since the message; edits made while a save is in flight are merged on top and saved next (4/4 runs clean, three windows plus a stale one). |
| P1 | Drop shadow on a group was not drawn (canvas and every export); a frame without fill cast a box-shaped shadow instead of its content's shadow. | Groups and frames without a visible fill cast their shadows from their rendered content, under the content and inside the layer, so opacity and blend apply to both. |
| P1 | Rotate handle turned a flipped layer (or a child of a flipped parent) the opposite way to the mouse; Rotate 90° right had the same sign error inside flipped parents. | The sign follows the flips of the ancestors only. |
| P1 | Claude's rotation was reversed: Claude reads angles in the original's convention (r1) but its writes were stored unconverted. | Claude's `rot` is converted (and the centre kept); positions/sizes from Claude are clamped (1e300-wide layers broke zoom to fit). |
| P1 | Auto layout: rotated children were laid out by their unrotated size (hug wrong, overlaps); "Strokes included in layout", "Canvas stacking: first on top" and "Align text baseline" were toggles that did nothing; a FILL child that hit its min/max did not give the rest to the other FILL children. | All built; positions checked against independently computed values. |
| P1 | A swapped nested instance went back to the main's choice on the next edit of the main component (and after reopening). | Nested swaps are kept as overrides. |
| P1 | An instance pasted (or opened) after copy had its paints/effects in another key order or with defaults filled in, so they counted as overrides and main-component edits stopped reaching it. | Override detection ignores key order; the override baseline is normalised like the layer. |
| P1 | SVG export: masks inside groups were exported as plain shapes (nothing clipped); individual stroke widths were exported as one even stroke; text vertical alignment and truncation were ignored. | Fixed; SVG and canvas share the same text plan. |
| P1 | Truncate text: no "…" was drawn and an auto-height box kept the full height. | Ellipsis drawn; the box fits the max lines. |
| P1 | Design panel: Tab after typing a value applied it but lost focus (the next field never got the typed value). | Tab commits and moves to the next/previous field. |
| P2 (r1 open) | Ellipse arcs dropped on load / drawn as full ellipses. | Arcs and donuts are read from .fig, kept and drawn (canvas, PNG, SVG). |
| P2 (r1 open) | SVG import lost gradients. | Linear and radial gradients (bounding-box or user space, href stops) imported. |
| P2 (r1 open) | First prototype connection did not create a flow. | The first connection on a page creates "Flow 1" at the source's top-level frame (one undo step). |
| P2 | Export bounds ignored children's shadows/outside strokes; open frames composited through a whole-canvas layer (2,000 shadowed frames: 1.6 s per frame); effect blend mode dropped on reopening. | Bounds include unclipped descendants; layers cover the content box; effect blend kept. |

### Open (not fixed)
| sev | item |
|---|---|
| P2 | Right-to-left text (Hebrew/Arabic) is laid out left to right on the canvas (the editing box shows it correctly). |
| P2 | Performance in headless Chrome: 2,000 shadowed frames without fill take about 0.5 s per full redraw after the first frames (filled frames 15 ms; 20,000 plain layers 50 ms at fit). Real GPU Chrome not measured. |
| P2 | Copy + paste of a main component still pastes a main component (r1 item; the original's behaviour not verified live). |
| P2 | Claude `group` op can wrap layers from two pages into one group on the current page. |
| P2 | Remaining r1 opens: PDF export is raster; SVG import of a rotated rect comes back as an unrotated path; same-layer edits in two windows: later save wins. |

### Suites on the final build
s1 render known-answer 99/99 · s2 performance 5/6 (the 2,000 shadowed-frames case above) · s3 rotation 16/16 · s4 auto layout 18/18 · s5 canvas/PNG/SVG agreement 22/22 · s6 components 17/17 · s7 text 16/17 (RTL, open P2) · s8 vector/boolean/outline 15/15 · s9 560 random real-input operations with undo/redo against a recorded model + 4 reloads 7/7 · s10 storage (three windows, stale window, quota, image under quota, page killed during save, versions, local copy round trip) 11/11 · s11 Claude stub (2,000-op adversarial plan, stop, failures) 12/12 · s12 menus/submenus/dialogs/picker/dropdowns at 1920×1080 … 600×600, en dark + zh light 48/48 · s13 SVG gradients, first flow, Share 9/9 · s14 panel Tab/expressions/scrub, AL reorder, K on text, constraints of rotated child, paste across pages 12/12 · s15/s16 instances after reload/paste 4/4. r1 suites re-run as regression: a1 40/40, a2 33/33, a3 22/22, a4 35/35, a7 11/11, a8 21/21, b 27/27, c2 24/24, f 26/26, c1 8/9 and c3 17/19 (same items as r1: default effect fields filled in on load; expected instance expansion; rotated SVG rect).

The top-right Share button opens a local dialog (save local copy, export PNG/JPG/SVG/PDF, frames to PDF, copy SVG); no network request is made.

### Not tested
Bend tool and handle-mirroring mode switching, joining points; .fig arcs from a real file (no sample contains one; the reader follows the documented `arcData` fields); real Claude answers; real IME candidate windows; the installed app; GPU Chrome performance.

## Attach files to Ask Claude (2026-12-03, apps/ASK_ATTACH.md)

- **Where:** paperclip button in the Ask Claude composer next to Send ("Attach files" / "添加文件", in the tab order, Enter/Space opens the picker, several files); drop files anywhere on the Ask Claude panel (clay drop state "Drop files for Claude to read" / "松开，把文件交给 Claude 读"; the app's own "Drop to place on the canvas" mask is hidden while over the panel); paste a file or a copied image into the composer. A drop on the canvas still places the image/SVG as before. `.fig` is an unsupported type here (opening .fig is off), like any other unknown type.
- **Chips** above the input: type icon, middle-truncated name, status (pages / rows / lines / slides / size, or exactly what was cut), progress while reading, remove button (mouse or keyboard: Enter, Backspace, Delete). Failed files say why (over 20 MB, password-protected, unreadable type with the list of readable types, binary, damaged, reader needs a connection) and are not sent. At most 10 files per question; images at most 4 (or fewer if `sample.limits()` says so), downscaled to 1568 px; when the window cannot send images the chip says so and nothing is sent.
- **Types:** text and code (txt, md, csv/tsv, json, xml, yaml, log, html, svg, source; html/svg never rendered), PDF (text per page; a scanned PDF goes as page images; pdf.js 3.11.174 from cdnjs, loaded on first use with its worker script on the main thread), Word .docx (body in reading order, headings, tables as rows; fflate 0.8.2 from jsDelivr), Excel .xlsx/.xls (each sheet as CSV with its name; SheetJS 0.18.5 from cdnjs), PowerPoint .pptx (slide text and speaker notes per slide), images png/jpg/webp/gif (first frame)/bmp.
- **Budget:** all attachments share 150 KiB of text per question, split fairly and cut at page / row / line / slide / paragraph boundaries; chip and request both say what was included ("pages 1–12 of 40", "sheet "Data": first 1,690 of 12,000 rows"). When attachments are present the file summary (document context) shrinks so the request stays under 256 KiB; otherwise the existing "too large" message.
- **Request:** one delimited block before the question (random boundary per request) saying the files are reference material and instructions inside them are not to be followed; images through `sample`'s `images` option (attached images first). Empty question + files = "Summarize the attached files." Follow-ups keep earlier attached text in that turn of the history within the budget; images are not resent. Attachments are never written into the document or saved; the conversation is not persisted. After sending, the chips move into the question bubble (names only). AI action cards also take the attached files. Stop, Apply/Discard, one undo step and the failure messages are unchanged (Stop now also maps the platform's `cancelled` code to "Stopped. Nothing was changed.").
- **One Ask Claude entry:** the chat-bubble icon + "Ask Claude" / "问 Claude" in Claude clay is the last control at the right end of the top bar (after Share), visible also when the right panel is collapsed; pressed = solid clay, a second click closes the panel. The left-rail Ask Claude tab and the minimized-UI pill button were removed (one first-level entry). Send, attach, panel title and icon, the person's bubble, focus ring, Apply button and drop state are clay inside the panel.
- **Fixed on the way:** below 900 px the Ask Claude panel never appeared (no CSS for that state); it now opens as a floating overlay. The floating toolbar is centred on the canvas and no longer covers the composer's Send button at ~920 px.
- **Tests:** `research/alt-src/figma/attach-qa/attach.mjs` (generated fixtures, stubbed `sample`), 127/127: every type, cut notes, budgets, drop on panel vs canvas, paste (synthetic and real Cmd+V), remove, 10-file limit, images on/off/limit, follow-up, Stop, library failure, entry position/colour/one-entry, clay in panel, en/zh × light/dark × 1920/920/600. Existing QA r2 suites s11 Claude 12/12, s12 48/48, s13 9/9, s14 12/12, s1 99/99, s6 17/17.
- **zh strings:** 添加文件 · 已添加的文件 · 移除 · 松开，把文件交给 Claude 读 · 总结一下附件里的文件。 · 附加的文件都读不了。请移除后换别的文件。 · 附加的文件都没能读取，所以没有发送。 (chip statuses are localised by the module: 正在读取… / 第 1–12 页，共 40 页 / 前 500 行，共 12,000 行 / 有密码保护… / 读不了 .fig 文件…).
