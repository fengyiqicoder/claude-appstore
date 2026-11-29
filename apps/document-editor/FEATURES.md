# Word AI Alt — feature map against Word for the web (Microsoft 365, word.cloud.microsoft)

Target: **Word for the web** in Microsoft 365, the version the owner uses every day. Migration tier **B (files)**: `.docx` in and out.

Sources:
- The owner's own Word for the web, captured 2026-11-28 (zh-CN UI, dark theme): `M365_WEB_NOTES.md`, `word_shot.png` (editor), `word_file.png` (File menu), `word_home.png` (start page), `word_ribbon.json` (every ribbon control per tab with position and group label). Group names and their Chinese labels below are Microsoft's own from that capture.
- Microsoft Support: "Keyboard shortcuts in Word" (Windows and Mac tables), "What's the difference between Word for the web and Word desktop", the Word for the web ribbon / File menu / editing-mode articles. Checked 2026-11-26 to 11-28 (see `FREE_AUDIT.md`).
- The previous build's desktop-Word map (kept in git history) for features Word desktop has and Word for the web does not.

Decision key: **BUILT** = hand-built UI in Word for the web's place · **AI** = done by asking Claude, naming the `edit_document` operations that make it possible · **NO** = not possible inside an artifact, or deliberately not built (reason given).
Usage rank is my estimate for a normal Word user: daily / weekly / rarely.

## 1. Layout map: Word for the web vs Word AI Alt

| Region | Word for the web | Word AI Alt |
|---|---|---|
| Title bar, left | App launcher (9 dots), Word icon, file name, cloud "saved to OneDrive" icon | **App menu** (9 dots: New blank document, Open, Recent documents, Bring your Word documents, Install as app), app icon (our own artwork), **file name** (click to rename), **cloud icon** showing the save state (saving / saved on this computer / couldn't save; click → Save now, Version History, Download a copy) |
| Title bar, centre | Search box "Search tools, help and more (Option+Q)" | Same box and shortcut (Option+Q on Mac, Alt+Q on Windows; ⌃⌘U also works). Finds every ribbon command, every style, and commands that live in menus; questions offer Help; anything else falls through to **"✦ Ask Claude to: …"** |
| Title bar, right | "Buy Microsoft 365", Settings gear, account avatar | **Settings** gear (theme light / dark / system, ribbon display, check spelling as you type, formatting marks, your name), **account-style menu** (your initial; change your name, recent documents, options). No purchase or sign-in items: there is no account |
| Tab row | File · Home · Insert · Layout · References · Review · View · Help | Same tabs in the same order (Draw and Design are gone, as in Word for the web; their commands moved, see §9) |
| Tab row, right | Comments · Catch up · Editing ▾ (Editing / Reviewing / Viewing) · Share ▾ (blue) · Copilot | **Comments** · **Editing ▾** (Editing / Reviewing / Viewing, all three work) · **Share a copy ▾** (blue; downloads a .docx / PDF / web page to send) · **✦ Ask Claude** where Copilot sits. Catch up: NO (no co-authors) |
| Ribbon | Classic ribbon by default: large and small buttons, group name under each group, dialog launchers; chevron at the right end for ribbon display options | Same: classic by default, group names exactly as in the capture, dialog launchers (Font, Paragraph, Styles, Page Setup), chevron → **Classic ribbon / Single line ribbon / Show tabs only**; double-clicking a tab toggles tabs-only |
| Left of the page | Small Navigation pane button | Same button; Navigation pane with search, Headings, Recent |
| Centre | The page on a grey canvas (dark page in dark mode), Separate Pages on | Same; in dark mode the page is dark too and View → Switch Background flips it |
| Right | Copilot / Comments / Editor panes | One right-hand pane: **✦ Ask Claude** and **Review** (comments + tracked changes). Closed on first launch, like Word for the web |
| Status bar | Page X of Y · N words · proofing language · Editor Suggestions: Showing — view button, zoom − slider + %, Best Fit, theme toggle, Give feedback to Microsoft | Page X of Y · N words · language · Editor Suggestions: Showing/Hidden (click toggles) · Track Changes: On (only while tracking) · Claude progress with Stop — view buttons, zoom − slider + %, **Best Fit**, **theme toggle**. Feedback link: NO (no channel) |
| File | Panel under the File tab: save status, New ›, Open ›, Share ›, Create a Copy ›, Export ›, Print, Rename, Move File, Version History, Delete, Info › | Same panel and order: save status, **New ›** (blank, templates, Draft with Claude), **Open ›** (Browse, Bring your Word documents, recent files), **Share ›** (download .docx / PDF / web page), **Create a Copy ›** (download a copy, save a copy here), **Export ›** (.docx, PDF, HTML, Markdown, text), **Print** (explains the PDF route), Rename, Version History, **Delete** (asks, then Undo), **Info ›** (Properties, Word Count, Check Accessibility), **Options**. Move File: NO (no OneDrive) |

The owner's brief asked for a full-page backstage; the capture of the owner's own account (`word_file.png`) shows Word for the web now uses a drop-down panel with fly-outs, so the app follows the capture.

First launch shows a "Bring your Word documents" card above the page (drop or choose files; Skip for now; it covers nothing). Later: File → Open → Bring your Word documents, or the app menu.

## 2. File

| Feature | Use | Decision | Notes |
|---|---|---|---|
| New blank document (⌘N / Ctrl+N) | daily | BUILT | File → New, app menu; ⌘⌥N where the browser keeps ⌘N |
| New from template | weekly | BUILT | File → New ›: Résumé, cover letter, report, meeting notes |
| Open .docx (⌘O), drag a file in | daily | BUILT | File → Open › Browse; also .pdf (text), .md, .txt, .html. Old binary .doc: the app says to save as .docx |
| Recent files | daily | BUILT | File → Open › recent list, Navigation pane → Recent, app menu |
| AutoSave, saved-state cloud | daily | BUILT | Saved on this computer while typing; cloud icon shows the state; ⌘S saves now |
| Save to OneDrive / SharePoint, Move File | daily | NO | No cloud storage or accounts; documents stay on this computer |
| Share (links, invite people, permissions) | weekly | NO | No server. Share ▾ downloads a copy to send and says so |
| Create a Copy: Download a copy | weekly | BUILT | .docx keeps styles, theme, numbering, headers, tracked changes and comments |
| Create a Copy: save a copy | weekly | BUILT | "Save a copy on this computer" opens the copy; the original stays in Recent |
| Export: PDF, ODT | weekly | BUILT (PDF) / NO (ODT) | PDF with selectable text; also .html, .md, .txt. ODT writer not built |
| Print (⌘P) | weekly | NO | `window.print()` is blocked in artifacts; Print and ⌘P offer Export PDF |
| Rename | weekly | BUILT | File → Rename focuses the file name |
| Version History | weekly | BUILT | Automatic versions, preview, restore |
| Delete | rarely | BUILT | Asks first; Undo in the toast brings it back |
| Info: properties | rarely | BUILT | Title, location, last saved, source, pages, words, characters |
| Document properties beyond the title | rarely | AI | `set_title`; other properties are not stored |
| Options | rarely | BUILT | Settings gear / File → Options |
| "Open with" from Finder | daily | NO | The artifact runtime has no file-association API; use drag, File → Open or the Bring step |
| Save back to the original file on disk | daily | NO | An artifact cannot write to a file path; downloads go through the save prompt |
| Protect document, passwords | rarely | NO | Needs encryption Word understands |

## 3. Home (Undo · Clipboard · Font · Paragraph · Styles · Editing · Voice · Proofing · Claude)

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Undo, Redo (Undo group) | daily | BUILT | ⌘Z / ⌘Y and the buttons; one Ask Claude request = one step |
| Paste ▾ (⌘V, keep text only ⌘⇧V) | daily | BUILT | Keys work; the button explains that a button cannot read the clipboard here |
| Cut, Copy | daily | BUILT | Buttons and keys |
| Format Painter (⌘⌥C / ⌘⌥V) | weekly | BUILT | |
| Font, size, Increase / Decrease Font Size (⌘⇧> ⌘⇧< ⌘] ⌘[), Clear Formatting | daily | BUILT | |
| Bold, Italic, Underline, Strikethrough, Subscript, Superscript | daily | BUILT | ⌘B ⌘I ⌘U ⌘⇧X ⌘= ⌘⇧+ |
| Change Case ▾ (⇧F3, ⌘⇧A) | weekly | BUILT | |
| Text Highlight Color, Font Color (split buttons: apply / ▾ choose) | daily | BUILT | |
| Font dialog (launcher) | weekly | BUILT | Font, size, bold/italic/underline/strike, super/subscript, all caps, color; one Undo step |
| Small caps, double underline, character spacing, text effects | rarely | AI | `format_text` covers bold, italic, underline, strike, super/subscript, color, highlight, font, size; the rest have no operation and Claude says so |
| Bullets ▾, Numbering ▾, Multilevel List, Checklist | daily | BUILT | Library menus, restart numbering, set value; "- " and "1. " autoformat |
| Decrease / Increase Indent | daily | BUILT | ⌘⇧M / ⌃⇧M, Tab in lists |
| Left-to-Right / Right-to-Left Text Direction | rarely | BUILT | Saved as `w:bidi`, read back from Word files |
| Show/Hide ¶ (⌘8) | weekly | BUILT | |
| Align Left / Center / Right / Justify (⌘L ⌘E ⌘R ⌘J) | daily | BUILT | |
| Line Spacing ▾ (⌘1 ⌘2 ⌘5), space before/after | daily | BUILT | |
| Special Indent ▾ (first line, hanging) | weekly | BUILT | Saved as `w:ind firstLine/hanging` |
| Borders ▾ (bottom, top, none, horizontal line) | weekly | BUILT | Split button applies a bottom border |
| Borders: left/right/box, custom width and color | rarely | AI | `format_paragraph border_bottom` only; other sides have no operation — Claude says so |
| Shading (split button) | weekly | BUILT | `w:shd` round trip |
| Paragraph dialog (launcher) | weekly | BUILT | Alignment, left/right indent, special indent, spacing before/after, line spacing |
| Sort A→Z | weekly | BUILT | Not on Word for the web's ribbon: in the search box ("Sort"); descending and table sort via AI (`sort`, `edit_table sort_rows`) |
| Styles gallery (Normal, No Spacing, Heading 1, Heading 2) and ▾ (Title, Subtitle, Heading 1–6, Quote, Emphasis, Code) | daily | BUILT | ⌘⌥1–3, ⌘⇧N |
| Styles options (launcher): document font, paragraph spacing for the whole document | weekly | BUILT | These were Word desktop's Design → Fonts / Paragraph Spacing |
| Modify a style, Styles pane, style sets, themes | weekly | AI | `format_text` + `format_paragraph` with selector targets (`headings`, `h1`…`h6`, `paragraphs`, `title`…) restyle every block of a kind; the .docx's own style definitions are kept |
| Find (⌘F), Replace (⌃H), match case, whole words, wildcards | daily | BUILT | |
| Select ▾ (Select All) | daily | BUILT | "Select text with similar formatting": AI targets |
| Dictate ▾ | weekly | BUILT | Shown when the host provides dictation |
| Editor (spelling & grammar, F7) | daily | BUILT | Claude proofreads; each fix is a tracked change. Browser underline as you type |
| Add-ins | rarely | NO | No add-in host |
| Copilot → **Ask Claude**, Draft, Rewrite, Summarize | daily | BUILT | Home → Claude group, tab-row button, ⌘K |

## 4. Insert (Pages · Tables · Illustrations · Links · Table of Contents · Comments · Header & Footer · Symbols · Emoji)

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Page Break (⌘Enter) | weekly | BUILT | Blank Page is under Layout → Breaks ▾ and in search |
| Table: insert, rows/columns, merge/split, header row, shading, Tab between cells | daily | BUILT | |
| Table styles, convert text to table | weekly | AI | `insert_table`, `edit_table` (add/delete row and column, set_cell, sort_rows, shade_row, shade_column, header_row) |
| Formulas in table cells | rarely | NO | Not built |
| Pictures: insert, paste, drag, resize, wrap left/right, alt text | daily | BUILT | |
| Picture crop, effects, remove background | rarely | NO | Not built |
| Drawing ▾: pen, pencil, highlighter canvas; Shapes; Text Box; Horizontal Line | weekly | BUILT | Word for the web's Drawing; also where Word desktop's Draw tab went. Drawings go in as pictures |
| Link ▾ (⌘K with text selected), Remove Link | daily | BUILT | With no selection ⌘K opens Ask Claude |
| Table of Contents ▾ | weekly | BUILT | Real TOC field in .docx |
| Bookmark | rarely | NO | Not built; headings get bookmarks for the TOC only |
| Online Video (Media) | rarely | NO | No network access |
| New Comment (⌘⌥A / Ctrl+Alt+M) | daily | BUILT | Round-trips with Word |
| Header & Footer, Page Numbers ▾ (top/bottom, X of Y), different first page, odd/even | weekly | BUILT | |
| Equation (⌥=) | weekly | BUILT | LaTeX in, Word equations out |
| Symbol ▾ (grid of common symbols, More Symbols…, Date & Time) | weekly | BUILT | |
| Emoji | weekly | BUILT | Grid of 40 common emoji |
| Footnote | weekly | BUILT | On References, as in Word for the web |
| Caption | rarely | BUILT | Search box "Insert Caption" ("Figure N:" / "Table N:" as text) |
| Cover page | rarely | AI | `insert where:"start"` + `page_break` |
| WordArt, drop cap | rarely | AI | `format_text` size/color/font approximates it; real WordArt objects: NO |
| SmartArt, Chart, icons, 3D models, stock images, screenshot | rarely | NO | Not built / no network / not available in an artifact |

## 5. Layout (Page Setup · Page Background · Paragraph)

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Margins, Orientation, Size, Page Setup dialog (launcher) | weekly | BUILT | Per section when section breaks exist |
| Columns | weekly | BUILT | |
| Breaks: page, blank page, section next page / continuous | weekly | BUILT | Column break: NO |
| Line Numbers | rarely | NO | Not built; Claude says so |
| Page Color (was Word desktop's Design) | rarely | BUILT | `w:background` round trip |
| Page Borders | rarely | NO | Not built; a Word file's own page borders are kept on save |
| Indent Left / Right, Spacing Before / After | weekly | BUILT | Fields follow the cursor; ruler markers too |
| Position, Wrap Text, Arrange | weekly | NO | Pictures: inline / wrap left / wrap right only |

## 6. References (Table of Contents · Footnotes · Citations & Bibliography)

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Table of Contents ▾, Update Table, Remove Table of Contents | weekly | BUILT | |
| Insert Footnote (⌘⌥F), Next Footnote, Show Footnotes | weekly | BUILT | Endnotes from Word open as footnotes |
| Insert Endnote, Show Endnotes | rarely | NO | Not built (endnotes are read as footnotes) |
| Citation, bibliography | rarely | AI | The Citation button asks Claude: `replace_text` / `set_text` reformat references, `insert where:"end"` adds the bibliography; no source database |
| Index, table of figures | rarely | AI | `insert` builds a static list from captions or terms |

## 7. Review (Proofing · Accessibility · Translate · Comments · Markup · Tracking · Changes)

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Editor, Spelling & Grammar ▾ (F7), check as you type | daily | BUILT | |
| Word Count (⌘⇧G) | daily | BUILT | Status bar and dialog |
| Check Accessibility | rarely | BUILT | |
| Translate ▾ (selection / document) | weekly | BUILT | Claude; tracked or as a new copy |
| New Comment, Previous, Next, Delete ▾ (this comment / all), Show Comments, reply, resolve | daily | BUILT | |
| Markup: All Markup / No Markup | daily | BUILT | Simple Markup and Original: NO |
| Tracking: Track Changes (⌘⇧E) ▾ on / off, Reviewing Pane | daily | BUILT | Per-person tracking ("Just mine"): NO |
| Accept ▾, Reject ▾ (and move to next, all), Previous, Next | daily | BUILT | |
| Mark All as Read, Catch up | rarely | NO | No co-authors, so nothing is unread |
| Thesaurus | weekly | AI | `replace_text` |
| Proofing language | rarely | NO | Spell-check follows the system language (status bar says which) |

## 8. View (Document Views · Zoom · Show · Dark Mode) and Help

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Separate Pages (on: printed pages; off: one continuous page) | daily | BUILT | Also status-bar view buttons |
| Reading View | weekly | BUILT | Hides everything but the page; Esc leaves |
| Immersive Reader | weekly | BUILT | Larger, wider-spaced text with Read Aloud and Exit. Line focus, syllables, picture dictionary: NO |
| Read Aloud | weekly | BUILT | When the host provides speech (View tab) |
| Zoom box, 100%, Best Fit, ⌘+ ⌘- ⌘0 | daily | BUILT | |
| Show: Ruler, Navigation, Headers & Footers, Footnotes | weekly | BUILT | |
| Show: Endnotes | rarely | NO | Endnotes are footnotes here |
| Dark Mode, Switch Background | weekly | BUILT | Also the status-bar theme button and Settings |
| Focus mode | weekly | BUILT | Search box "Focus" |
| New Window, Split, Side by Side | rarely | NO | One document per window |
| Help: Help, Keyboard Shortcuts, Accessibility, What's New | rarely | BUILT | Our own help text; Contact Support and Feedback: NO (no support desk or channel) |
| Macros, VBA, add-ins | rarely | NO | No scripting host |

## 9. Moved from Word desktop's Draw and Design tabs (not in Word for the web)

| Feature | Where now | Decision |
|---|---|---|
| Pen, pencil, highlighter, drawing canvas | Insert → Drawing ▾ | BUILT |
| Design → Fonts (document font) | Home → Styles options ↘, search box | BUILT |
| Design → Paragraph Spacing (whole document) | Home → Styles options ↘, search box | BUILT |
| Design → Page Color | Layout → Page Color | BUILT |
| Design → Themes, style sets, theme colors | Ask Claude (`format_text`, `format_paragraph` with selector targets) | AI |
| Watermark | — | NO (needs a shape in every header part; Claude says so) |
| Mail merge, envelopes, labels (Mailings) | — | NO (no data source or print path) |

## 10. Modes (Editing / Reviewing / Viewing)

| Mode | What it does here |
|---|---|
| Editing | Edits go straight into the document. Choosing Editing turns Track Changes off |
| Reviewing | Track Changes is forced on; the Track Changes button refuses to turn it off and says why. Ask Claude's text edits are tracked |
| Viewing | The page is read-only. Typing, paste, formatting shortcuts, editing ribbon buttons, picture handles and accept/reject are blocked with a message that offers Editing. View, Help, Find, Copy, Word Count, zoom, comments navigation and Ask Claude questions still work; Ask Claude edits are refused and the card says "No changes were made" |

The mode, the ribbon display and the theme are remembered.

## 11. Ask Claude: the long tail

One assistant: the **✦ Ask Claude** button in the tab row (where Copilot sits), Home → Claude, **⌘K / Ctrl+K** (with no text selected), or typing anything the search box does not know ("✦ Ask Claude to: …").

Page tools (`sample` with `tools`): `read_document`, `find_text`, `edit_document`. `edit_document` takes a batch of typed operations; the page applies each one, checks the result in the DOM and returns what really changed:

`set_text`, `replace_text`, `insert` (Markdown), `delete`, `move`, `set_style`, `format_paragraph` (align, line spacing, space before/after, indents, shading, bottom border), `format_text` (bold, italic, underline, strike, super/subscript, color, highlight, font, size, link, clear; whole blocks or only matching text), `change_case`, `list`, `sort`, `insert_table`, `edit_table`, `page_setup` (margins, orientation, size, page color), `header_footer` (text, alignment, page numbers, different first page), `columns`, `page_break` (page or section), `toc`, `comment`, `footnote`, `images` (width, alt text), `changes` (accept all, reject all, tracking on/off), `set_title`.

Targets: block ids or `all`, `selection`, `headings`, `h1`…`h6`, `title`, `subtitle`, `paragraphs`, `bullets`, `numbers`, `list_items`, `cells`, `quotes`, `table:<id>`, with an optional `contains` filter.

Guarantees (tested with a stubbed `sample` returning tool calls): one request = one Undo step (text, page setup, header/footer together) and the chat card has its own Undo; the card is built from the page's checks, and when nothing changed it says "No changes were made to the document" instead of Claude's own claim; text edits are tracked changes (Keep / Discard); no tools → the same operations via `sample.json`; Stop, no double send, IME-safe Enter, friendly messages for not granted / rate limited / offline / truncated / wrong JSON; everything from Claude is sanitized by type. In Viewing mode edits are refused.

What Claude is told it cannot do: watermarks, SmartArt, charts, mail merge, macros, password protection, line numbers, page borders, a citations database, comparing two files, printing.

## 12. AI generation (where Word for the web puts Copilot)

| Feature | Where | Review |
|---|---|---|
| Draft from a prompt (length, tone, reference files) | Home → Claude → Draft; File → New › Draft with Claude; ⌥I on an empty line | Tracked blocks: Keep / Discard / Try again |
| Rewrite, shorten, expand, simplify, change tone, turn into bullets / table | Home → Claude → Rewrite; selection bubble; ⌥I | Tracked changes |
| Proofread | Home → Editor, Review → Editor / Spelling & Grammar, F7 | Tracked changes |
| Summarize | Home → Claude → Summarize | Answer in the pane, "Insert into document" |
| Translate | Review → Translate ▾ | Tracked changes or a translated copy |
| Explain, questions about the document | Ask Claude pane | Answer only |
| Anything else | Ask Claude, ⌘K, search box | Verified change list + Undo |

## 13. Counts

Counted from the tables in §2–§9 (one row = one feature line; a row built in part counts by its main decision): **BUILT 81 · AI 11 · NO 23** (115 rows).

The five things a long-time Word for the web user would still miss most:
1. OneDrive: share links, co-authoring, @mentions, Catch up, and saving straight back to the same file (here: saved on this computer, copies go through downloads).
2. Real printing (Print gives a PDF instead).
3. Charts, SmartArt and floating objects (position / wrap / arrange for shapes and pictures).
4. Styles as real style definitions (Modify Style, style sets, themes): Claude restyles blocks directly instead.
5. Add-ins, bookmarks and cross-references, line numbers, page borders, endnotes as their own kind.
