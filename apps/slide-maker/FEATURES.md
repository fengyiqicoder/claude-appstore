# PowerPoint AI Alt: feature map (2026-11-28, aligned with PowerPoint for the web)

Target: **PowerPoint for the web** (Microsoft 365, powerpoint.cloud.microsoft).
Sources: the owner's own PowerPoint for the web session captured on 2026-11-28 (zh-CN UI): a full-window screenshot and every ribbon control per tab with screen position (`scratchpad/m365/ppt_ribbon.json`, `M365_WEB_NOTES.md`). Chinese labels in the app come from that capture. Keyboard shortcuts: Microsoft Support shortcut pages (fetched earlier the same day). PowerPoint is not in the local Mobbin library; nothing was installed and no Microsoft site was opened for this round.

Decision key: **BUILT** = hand-built UI in the same place as PowerPoint for the web · **AI** = done by asking Claude (the operations are named) · **NO** = not possible in an artifact (reason given).
Usage: D = daily, W = weekly, R = rarely.

Counts from the tables in section 3: **BUILT 85 · AI 12 · NO 20** (117 feature rows), plus **18 long-tail requests** done by Ask Claude (listed with their operations at the end of section 3, each tested).

## 1. Layout map (PowerPoint for the web → this app)

| Region | PowerPoint for the web | This app |
|---|---|---|
| Title bar | App launcher (9 dots), app icon, file name + cloud "saved" icon, centred **Search (Option+Q)** "search tools, help and more", Buy Microsoft 365, Settings, account | All presentations (9 dots), app icon, file name + saved icon (tooltip says Saved / Saving / Not saved), centred **Search (Option+Q)**: commands first, then "Ask Claude to: …"; Install (when available), **Settings** (theme, ribbon layout, shortcuts, help), **account-style menu** as in Word AI Alt (your initial; your name on comments, All presentations, Options; no sign-in). No store button. App icon and accent are PowerPoint orange-red (#c43e1c), as Word AI Alt is blue and Excel AI Alt green. |
| Tab row, left | File, Home, Insert, Draw, Design, Transitions, Animations, Slide Show, Review, View, Help | **same, same order**; plus PowerPoint's contextual tab (Shape Format / Picture Format / Table Design / Chart Design …) when an object is selected |
| Tab row, right | Comments, Catch up, **Present ▾**, mode menu **Editing ▾** (Editing / Viewing), **Share ▾** | Comments, **Present ▾** (From Beginning, From Current Slide, Presenter View, Custom Slide Show), **Editing ▾** (Editing / Viewing; Viewing is read-only), **Share ▾** (says sharing needs an account; downloads .pptx / PDF / PNG / outline), **Ask Claude** (where Copilot sits). No Catch up. |
| Ribbon | Classic ribbon (group names under groups) or single-line ribbon; chevron at the right end: Ribbon Display Options | Classic by default; **Single-line ribbon** from the chevron or Settings; **Show tabs only** (⌥⌘R, or double-click a tab) |
| Home | Undo▾ · Clipboard▾, Format Painter · Delete · New Slide▾, Slide Layout, Hide Slide · font name, size, grow, shrink, B I U, Highlight▾, Font Color▾, More Font Options · Bullet Library▾, Text Alignment, More Paragraph Options · Shapes, Shape Fill▾, Shape Outline▾, Shape Styles, Arrange · Find▾ · Dictate▾ · Add-ins · Designer | Undo▾ · Paste▾ (Clipboard), Cut, Copy, Format Painter · Delete, New Slide▾, Slide Layout, Hide Slide · font name, size, grow, shrink, B I U S, Highlight▾, Font Color▾, More Font Options (strikethrough, super/subscript, clear, Change Case) · Bullet Library▾, Numbering Library▾, list level, Line Spacing▾, align L/C/R/J (single-line: Text Alignment▾), More Paragraph Options · Shapes▾, Shape Fill▾, Shape Outline▾, Shape Styles▾, Arrange▾ · Find▾ · Dictate▾ · Add-ins · **Designer** · **Ask Claude ▾** (Copilot's place) |
| Insert | New Slide▾, Text Box, Table, Pictures, Clipchamp, Video, Audio, Shapes, Stock images, Icons, SmartArt, Chart, Link, New Comment, Footer, Symbol, Equation | same order without Clipchamp and stock images; plus Slide Number and WordArt next to Footer |
| Draw | Undo, Select, Draw with Touch, Lasso Select, Eraser, Pen: Black, Pen: Red, Highlighter: Yellow, Ruler | same; click an armed pen again for thickness and colors; Eraser▾ has Erase All Ink |
| Design | Themes gallery + More Themes, Variants + More Variants, Slide Layout, Slide Size, Background, Visualize Slide, Design Ideas | **Themes gallery** in the ribbon (every theme as an "Aa" tile with its colours) + More Themes (the picker with slide previews), **Variants**: four colour variants of the current theme + More Variants (colours, fonts, logo), Colors & Fonts (opened files), Slide Layout▾, Slide Size▾, Background▾, Visualize Slide (Claude), Design Ideas, Design All Slides (Claude) |
| Transitions | Transition Preview, gallery, Effect Options, Duration, Apply to All | same, plus On Mouse Click / After |
| Animations | Animation Preview, gallery, Effect Options, Start / Duration / Delay, Move Earlier, Move Later, Animation Pane | same, plus Add Animation |
| Slide Show | From Beginning, From Current Slide, Presenter View, Custom Slide Show | same, plus Hide Slide and Rehearse with Coach (Claude) |
| Review | Review Presentation, Proofing, Check Accessibility, Mark All as Read, Show Changes, New Comment, Delete▾, Previous, Next, Show Comments▾ | same order; Review Presentation and Spelling run through Claude; Show Changes opens version history |
| View | Notes, Ruler, Slide Sorter, Normal, Immersive Reader, Zoom, Fit to Window | Notes, Ruler▾ (gridlines, guides, snap, units), Slide Sorter, Normal, Reading View (in Immersive Reader's place), Zoom▾, Fit to Window, Slide Master |
| Help | Help, Contact Support, Feedback, Keyboard Shortcuts, What's New | same names; support and feedback explain there is no server and point to Ask Claude |
| Left | Slide thumbnails, **Hide thumbnails** button at the top of the slide area | same (drag to reorder, right-click menu, sections) |
| Below slide | Notes "Click to add notes" | same, resizable |
| Right | Task panes (Comments, Animation, Designer, Copilot) | Comments / Animation pane, Ask Claude pane; Designer opens as a gallery |
| Status bar | Slide n of N · language · … Give Feedback · Notes · Normal / Slide Sorter / Slide Show · zoom − slider + · % · Fit | Slide n of N · language (e.g. English (United States); opens Proofing) · Feedback · Notes · Normal / Slide Sorter / Slide Show · zoom − slider + · % · Fit |

**Start (2026-11-29, checked against the owner's PowerPoint for the web):** like Word AI Alt and PowerPoint for the web after "Blank presentation", the app opens straight into the editor: the most recently edited deck, or a new blank title slide on first launch. The first launch also shows a **Bring your PowerPoint files** card above the slide (Open a .pptx…, Create with Claude, Skip for now; files can be dropped on it). The start page with Create with Claude, New and Recent is behind the 9-dot button, the account menu and File → New.

## 2. Shortcuts carried over

New slide ⌘M / Ctrl+M and ⇧⌘N · duplicate slide ⇧⌘D · start show F5 / ⇧⌘↩ · from current slide ⇧F5 / ⌘↩ · presenter view ⌥F5 / ⌥↩ · save ⌘S · save a copy ⇧⌘S · open ⌘O · new ⌘N · print ⌘P (offers PDF) · undo ⌘Z · redo ⌘Y · find ⌘F · replace ⇧⌘H / Ctrl+H · bold/italic/underline ⌘B/I/U · align ⌘L/E/R/J (now also on layout placeholders and text from .pptx) · font size ⌘⇧> / ⌘⇧< · copy/paste formatting ⌥⌘C / ⌥⌘V (PowerPoint for the web) and ⇧⌘C / ⇧⌘V · group ⌥⌘G · ungroup ⌥⇧⌘G · bring to front ⇧⌘F · send to back ⇧⌘B · forward/backward ⌥⇧⌘F / ⌥⇧⌘B · next object Tab · rotate 15° ⌥←/→ · nudge arrows · select all ⌘A · new comment ⌘⇧M · post a comment ⌘↩ · format background ⇧⌘2 · Normal ⌘1 · Slide Sorter ⌘2 · gridlines ⇧F9 · zoom ⌘+ / ⌘− · fit ⌥⌘O · move slide ⌘↑/↓ · Search ⌥Q · show tabs only ⌥⌘R · Esc from text selects the object · in the show: N/P/arrows/space, B, W, number+Return, ⌘L laser, ⌘P pen, E erase, Esc. Every ⌘ shortcut also works with Ctrl (Windows).

One deliberate difference: **⌘K** is PowerPoint's "Insert link". Here ⌘K inserts a link only when text is selected inside a text box; otherwise it opens Ask Claude (the lineup's rule).

## 3. Features

### Window, File, Share
| Feature | Use | Decision |
|---|---|---|
| Search box (⌥Q): finds commands; unknown words go to "Ask Claude to: …" | D | BUILT |
| File name in the title bar, saved-state icon | D | BUILT |
| Editing / Viewing mode menu (Viewing is read-only: no typing, paste, drag, undo or Claude edits; presenting and export still work) | W | BUILT |
| Present ▾ (From Beginning, From Current Slide, Presenter View, Custom Slide Show) | D | BUILT |
| Share ▾ as download a copy (.pptx, PDF, PDF with notes, handouts, PNG, outline, deck file) | W | BUILT |
| Share by link, invite people, co-authoring, @mentions, Catch up | W | NO (needs a cloud account and a server) |
| Settings: Light / Dark / system theme, classic or single-line ribbon | W | BUILT |
| Open .pptx (picker, drag in, drop on start screen) | D | BUILT |
| Save (autosave on this computer, ⌘S) | D | BUILT |
| Save a Copy as .pptx (untouched slides written back byte-identical) | D | BUILT |
| New blank presentation, Recent list | D | BUILT |
| Export PDF, notes pages, handouts, PNG per slide | W | BUILT |
| Version history | R | BUILT (local snapshots; also Review > Show Changes) |
| Open .docx / .pdf / .md as an outline | W | BUILT |
| Print | W | NO (`window.print` is blocked; export a PDF) |
| Open legacy .ppt / .key | R | NO (binary formats) |
| OneDrive / SharePoint, AutoSave to cloud, Rename / Move file | D | NO (no network or accounts) |
| Templates gallery from Office.com | W | NO (no network); built-in themes and the sample deck instead |
| Export video / GIF | R | NO (no encoder that fits in the sandbox) |

### Home
| Feature | Use | Decision |
|---|---|---|
| Undo ▾ (Undo, Redo) | D | BUILT |
| Paste ▾ / Clipboard menu, Cut, Copy | D | BUILT |
| Format Painter (click once, double-click to keep painting, ⌥⌘C / ⌥⌘V) | D | BUILT |
| Delete (selected objects, or the slide when nothing is selected) | D | BUILT |
| New Slide ▾ with layout gallery | D | BUILT |
| Slide Layout | D | BUILT |
| Hide Slide | W | BUILT |
| Font, size, grow/shrink | D | BUILT |
| Bold, italic, underline; More Font Options: strikethrough, superscript, subscript, clear formatting | D | BUILT |
| Change Case (Sentence case, lowercase, UPPERCASE, Capitalize Each Word) | W | BUILT (More Font Options) |
| Font color, highlight color | D | BUILT |
| Bullet Library ▾ (bullets, numbering, none, list level) | D | BUILT, on text boxes, shapes, **layout placeholders and text from a .pptx** |
| Text Alignment: left / center / right / justify | D | BUILT, same scope (⌘L/E/R/J too) |
| More Paragraph Options: line spacing, vertical alignment (top/middle/bottom), list level | D | BUILT, same scope (list level: text boxes and .pptx text; placeholders use Tab) |
| Shapes gallery | D | BUILT |
| Shape Fill, Shape Outline, Shape Styles (with Shape Effects: shadow, WordArt effects) | D | BUILT |
| Arrange: order, align, distribute, group, rotate, flip, size and position | D | BUILT |
| Find ▾: Find, Replace, Select All, Selection Pane | W | BUILT (Selection Pane lists objects; no hide/rename) |
| Smart alignment guides, snap; click text puts the caret there | D | BUILT |
| Reset slide, Sections (add, rename, remove, collapse) | W | BUILT (Search, thumbnail right-click menu) |
| Dictate | W | NO (no microphone capability); the button says how to use the computer's own dictation, which works in every text field here |
| Add-ins | R | NO (Office Add-ins can't run in an artifact); the button points to Ask Claude |
| Designer: design ideas for this slide | W | BUILT (gallery of this slide in other layouts, applied in one undo step) + AI for more ideas (`aiSlide` "visual") |
| Copilot (Ask Claude ▾: rewrite, shorten, expand, tone, fix grammar, translate, speaker notes) | W | AI (slide rewrite actions; deck actions use `apply_ops`) |
| Character spacing, text direction, columns | R | NO (not built; Claude says so and offers the closest thing) |
| Convert text to SmartArt | R | AI (`add_object` shapes + `arrange`, or Design > Visualize Slide); result is plain shapes |

### Insert
| Feature | Use | Decision |
|---|---|---|
| New Slide ▾ | D | BUILT |
| Text Box | D | BUILT |
| Table (grid picker), edit cells, rows/columns, merge, shading | D | BUILT |
| Pictures from device, paste, drop; crop, crop to shape, brightness, alt text | D | BUILT |
| Video and audio from a file | W | BUILT |
| Icons | W | BUILT (built-in set) |
| SmartArt-style diagrams | W | BUILT (saved as grouped shapes) |
| Chart (column, bar, line, pie, doughnut), Edit Data | W | BUILT |
| Link on text | W | BUILT |
| New Comment | W | BUILT |
| Footer, Slide Number, Date (Header & Footer) | D | BUILT |
| Symbol | R | BUILT (common symbols at the caret) |
| Equation | R | BUILT |
| WordArt | R | BUILT |
| Clipchamp highlights, stock images (M365 image library), online video, 3D models, Cameo, screen recording | W | NO (no network, camera or screen capture) |
| Zoom (summary / section / slide zoom) | R | AI (`add_slide` agenda + text; no live zoom objects) |
| Action buttons, links to other slides, embedded Excel | R | NO (not built; charts keep their own data) |

### Draw
| Feature | Use | Decision |
|---|---|---|
| Undo, Select | W | BUILT |
| Draw with Touch (draw with the last pen) | W | BUILT |
| Lasso Select | R | BUILT as rectangle selection (drag on an empty spot) |
| Eraser (stroke), Erase All Ink | W | BUILT |
| Pen: Black, Pen: Red, Highlighter: Yellow; thickness and colors | W | BUILT |
| Ruler | R | BUILT as slide rulers (not PowerPoint's rotating stencil) |
| Ink to Shape, Ink to Text, Ink to Math, ink replay | R | NO (not built) |

### Design
| Feature | Use | Decision |
|---|---|---|
| Themes gallery | D | BUILT (13 built-in themes as ribbon tiles, plus More Themes; an opened file keeps its own theme) |
| Variants / colors / fonts | W | BUILT (four colour variants in the ribbon; More Variants edits colours, fonts and logo) |
| Slide Layout | D | BUILT |
| Slide Size (16:9, 4:3, custom, ensure fit) | W | BUILT |
| Background (color, gradient, picture, apply to all, reset) | W | BUILT |
| Visualize Slide | W | AI (`aiSlide` "visual": Claude re-flows the slide into cards, timeline, comparison, big number, chart or table) |
| Design Ideas | W | BUILT (Designer gallery) |
| Design all slides | R | AI (`aiDeck` layout pass, one undo step) |
| Import a .thmx / .potx theme | R | NO (not built) |

### Transitions
| Feature | Use | Decision |
|---|---|---|
| Transition Preview, 20 transitions | W | BUILT |
| Effect Options, Duration, On Mouse Click / After, Apply to All | W | BUILT |
| Morph | W | NO (kept in the file on round trip, plays as a fade here) |

### Animations
| Feature | Use | Decision |
|---|---|---|
| Animation Preview, entrance / emphasis / exit effects, motion paths | W | BUILT |
| Effect Options (direction, as one object / by paragraph) | W | BUILT |
| Start (On Click / With Previous / After Previous), Duration, Delay | W | BUILT |
| Move Earlier, Move Later | W | BUILT |
| Animation Pane | W | BUILT |
| Animation Painter, triggers on another object | R | NO (not built) |
| "Animate every slide the same way" | R | AI (`add_animation`, `clear_animations`) |

### Slide Show
| Feature | Use | Decision |
|---|---|---|
| From Beginning, From Current Slide | D | BUILT |
| Presenter View (notes, next slide, timer, clock) | D | BUILT (one window; no automatic second-display split) |
| Custom Slide Show | R | BUILT (pick slides; remembered per presentation) |
| Laser, pen, erase, black/white screen, go to slide | W | BUILT |
| Hide Slide | W | BUILT |
| Rehearse with Coach | R | AI (Claude reads the deck and notes; changes nothing) |
| Rehearse timings, record narration, live subtitles | R | NO (no recording capability) |

### Review
| Feature | Use | Decision |
|---|---|---|
| Review Presentation | W | AI (proofread with `aiDeck`, summarize with `aiSummary`, coach) |
| Proofing: spelling as you type | D | BUILT (system spell check) |
| Proofing: spelling & grammar pass over the deck | W | AI (`aiDeck` proofread pass, one undo step) |
| Translate | R | AI (`aiDeck` / `aiSlide` translate) |
| Check Accessibility | R | BUILT |
| Mark All as Read, New Comment, Delete ▾ (this slide / whole presentation), Previous, Next, Show Comments ▾ | W | BUILT |
| Reply, resolve comments | W | BUILT |
| Show Changes (version history) | R | BUILT |
| Compare two files, tracked co-authoring changes | R | NO (needs a server) |
| Thesaurus, Smart Lookup | R | AI (ask in the pane; `replace_text` applies) |

### View
| Feature | Use | Decision |
|---|---|---|
| Normal, Slide Sorter | D | BUILT |
| Notes pane toggle and resize | D | BUILT |
| Ruler; Gridlines, Guides, Snap to Grid, Ruler Units (Ruler ▾) | W | BUILT |
| Zoom ▾, slider, Fit to Window | D | BUILT |
| Reading View (in Immersive Reader's place) | W | BUILT |
| Immersive Reader (read aloud, line focus) | R | NO (not built; Reading View instead) |
| Slide Master | R | BUILT (one master; no per-layout editing) |
| Hide thumbnails | W | BUILT |
| Outline view | W | AI (`get_deck` + `set_slide`: "show me the outline", "turn this outline into slides") |
| Notes Page, Handout / Notes Master, Grayscale, New Window | R | NO (not built; notes and handouts export as PDF) |

### Help
| Feature | Use | Decision |
|---|---|---|
| Help, Keyboard Shortcuts (Mac and Windows keys), What's New | R | BUILT |
| Contact Support, Feedback | R | NO (no server); both explain and point to Ask Claude |

### Long tail done by Ask Claude (each one tested with a stubbed `sample` that returns tool calls)
| Request | Operations |
|---|---|
| "Make every heading dark blue and bold" | `format_text` |
| "Center the body text, 1.5 line spacing, numbered" (placeholders, .pptx text, text boxes) | `format_text` (align, line_spacing, list) |
| "Add slide numbers and a footer" | `set_header_footer` |
| "Rename X to Y everywhere" | `replace_text` |
| "Add a summary slide at the end" | `add_slide` |
| "Move slide 2 to the end and delete slide 3" | `move_slide`, `delete_slide` |
| "Fade between all slides, advance after 5 s" | `set_transition` |
| "Dark background on slide 1, gradient on the rest" | `set_background` |
| "Put a red Draft stamp top right" / "tilt it, make it orange" / "remove it" | `add_object`, `set_object`, `delete_object` |
| "Line these up and group them" | `arrange` |
| "Turn slide 3 into a table" | `set_slide` (layout + table) |
| "Write notes for slide 4" | `set_slide` (notes) |
| "Add a pie chart of the budget" | `add_object` (chart) |
| "Fly in the title" | `add_animation` |
| "Switch theme, teal accents" | `set_theme`, `set_brand` |
| "Hide slide 5, start a section, leave a comment" | `set_slide`, `add_section`, `add_comment` |
| "Make it 4:3" | `set_slide_size` |
| "Where do we mention rent?" | `find_text`, `get_deck` (read only) |

Tools exposed to Claude: `get_deck`, `find_text`, `apply_ops` (22 typed operations: add_slide, delete_slide, duplicate_slide, move_slide, set_slide, format_text, replace_text, set_background, set_transition, set_header_footer, add_object, set_object, delete_object, arrange, add_animation, clear_animations, set_theme, set_brand, add_section, add_comment, set_slide_size, goto_slide). One request = one undo step; the reply lists what changed, checked against the deck before and after, and can be undone or redone from the chat. Where the viewer cannot run tools the same operations come back as one JSON plan.

### Claude generation (placed where PowerPoint puts Copilot / Designer)
Deck from a topic, pasted notes or a Word/PDF/Markdown file (outline you review first) · add a slide from a prompt · rewrite / shorten / expand / tone / fix grammar per slide or whole deck · speaker notes for a slide or all slides · Visualize Slide and Design All Slides · translate · summarize (optionally added as a slide) · coach. All undoable in one step.

## 4. What a long-time user would still miss
1. Cloud: share links, co-authoring, comments with @mentions, Catch up, OneDrive files, AutoSave to the cloud.
2. Morph and the transitions and animation effects this app does not know: they stay in the file but play as a fade.
3. Designer's photo-based ideas and Copilot's image generation (Design Ideas here re-flows the slide into the app's layouts).
4. Per-layout Slide Master editing, Notes Page and Outline view.
5. Recording and media from the web: rehearse timings, narration, stock images, online video.
