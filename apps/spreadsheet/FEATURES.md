# Excel AI Alt: feature map against Excel for the web (Microsoft 365)

Target: **Excel for the web** (excel.cloud.microsoft, Microsoft 365), as captured from the owner's own account on 2026-11-28 (zh-CN UI, every ribbon control listed per tab with its position; notes in the scratch `m365/M365_WEB_NOTES.md`). The earlier round mapped the desktop app; this round moves the window to the web layout. Background for the long tail still comes from Microsoft Support ("Keyboard shortcuts in Excel", the ribbon tab help pages) and `FREE_AUDIT.md`. Nothing was installed or logged into from this app's side.

Decision column:
- **BUILT** = hand-built UI in the same place, with Excel's name and shortcut.
- **AI** = reachable by asking Claude (Cmd/Ctrl+K, the Ask Claude buttons, or the search box falling through to "Ask Claude to: …"). The `applyOps` operations (or other tools) that make it possible are named.
- **NO** = not possible inside an artifact, or not built; the reason is given.

Usage rank is an estimate for a normal office user: daily / weekly / rarely.

## 1. Layout map (Excel for the web → Excel AI Alt)

| Region | Excel for the web | Excel AI Alt |
|---|---|---|
| Title bar | App launcher, Excel icon, file name with the cloud "saved" icon · centred search "Search tools, help and more (Option+Q)" · Buy Microsoft 365, Settings, account | App icon, workbook name with a "saved on this computer" icon (turns green while edits are pending, red when the browser refused storage) · centred search "Search tools, help and more (Option+Q / Alt+Q)": lists commands, then "Ask Claude to: …" · install button (when available), Settings ⚙ (ribbon layout, theme, shortcuts, Bring your Excel data). No launcher, upsell or account: there are no accounts |
| Tab row | File · Home · Insert · Share · Page Layout · Formulas · Data · Review · View · Help · Draw; right: Comments, Catch up, mode menu "✎ Editing ▾", green Share ▾, Copilot | Same eleven tabs in the same order. Right: **Comments** (comment menu), **✎ Editing ▾** (Editing / Viewing; Viewing is read-only), green **Share ▾** (download a copy as .xlsx / .csv / .pdf, copy link; says that workbooks stay on this computer), **✦ Ask Claude** where Copilot sits. Catch up is not built |
| Ribbon | Single line (simplified) by default; "Classic ribbon / Single line ribbon" switch and "Always show / Show tabs only" behind the arrow at the right end; double-click a tab to pin / unpin | Same: single line by default, the arrow at the right end switches to the classic ribbon (groups with labels) and to Show tabs only; double-click a tab or ⌘⌥R / Ctrl+F1 toggles. The choice is remembered |
| Home | Undo ▾ · Clipboard ▾ · Format Painter · font, size, grow, shrink, B I U S, double underline, borders ▾, fill ▾, font color ▾, more font styles · Alignment ▾, Wrap Text, Merge ▾ · number format, Accounting, decrease / increase decimal · Conditional Formatting, Cell Styles, Format as Table · Insert ▾, Delete ▾, Format ▾ · AutoSum ▾, Clear, Sort & Filter, Find & Select · Add-ins / Copilot | Same order and grouping. Classic layout adds Redo, Paste / Cut / Copy, vertical align, left / center / right, % and comma style, Fill ▾ (kept from the desktop round). Add-ins / Copilot place: **Ask Claude** and **Analyze Data** |
| Insert | PivotTable ▾, Table, Forms, Pictures, Shapes, Checkbox, Recommended Charts, Insert Chart (column, line, scatter, pie, bar, histogram, combo), Slicer, Link, New Comment, Text Box | PivotTable, Table · Pictures · Recommended Charts (all chart types pane), Column, Line, Scatter, Pie, Bar, Area, Sparklines · Slicer · Link · New Comment · Chart from a question (Claude). Forms, Shapes, Checkbox and Text Box are not built |
| Share | Share, Copy Link, Link to this Sheet | Share ▾ (download a copy: .xlsx, .csv, each sheet as .csv, PDF), Copy Link (copies `Sheet1!A2:B3` for the selection), Link to this Sheet (copies `#Sheet1!A1` for Insert > Link). No online sharing: the workbook lives on this computer |
| Page Layout | Page Setup, Print Area, Breaks, Sheet Right-to-Left | Page Setup (Print to PDF pane), Print Area, Orientation ▾, Size ▾, Scale to Fit ▾ · Gridlines View / Print · Print to PDF. Breaks and Right-to-Left are not built |
| Formulas | Insert Function, AutoSum ▾, Financial, Logical, Text, Date & Time, Lookup & Reference, Math & Trig, More Functions, Name Manager, Show Formulas, Calculate Workbook, Calculate Sheet, Calculation Options | Same, plus Define Name, Use in Formula, Trace Precedents (kept from desktop) and Formula from description / Explain formula (Claude) at the right end |
| Data | Get Data ▾, Refresh All ▾, Queries & Connections, Workbook Links, Sort A→Z, Sort Z→A, Custom Sort, Filter, Data Validation, Text to Columns, Flash Fill, Remove Duplicates, Group ▾, Ungroup ▾, More Options | Same order. Queries & Connections explains that external connections can't run here; Workbook Links lists formulas that point to other workbooks. More Options: Subtotal, Clear filters, Clean Data, AI Column. Clean Data and AI Column (Claude) also sit at the right end |
| Review | Comments ▾, Notes ▾, Changes & History, Spelling & Statistics ▾, Accessibility, Performance, Protect | Comments ▾, Notes ▾ (both act on cell notes; there are no threaded comments), Changes & History (local version history), Spelling & Statistics ▾ (Spelling with Claude, Workbook Statistics), Accessibility (Claude), Translate (Claude). Performance and Protect are not built |
| View | Sheet View, Zoom to 100%, New Window, Freeze Panes ▾, Full Screen, Navigation, Focus Cell, Headings, Gridlines, Formula Bar, Data type icons, Immersive Reader | Zoom to 100%, Zoom ▾, Zoom to Selection · Freeze Panes ▾, Full Screen (inside the window; Esc leaves), Navigation (sheets, names, charts) · Gridlines, Formula Bar, Hide ▾ / Unhide, Show Formulas · Side Pane. Sheet View, New Window, Focus Cell, Headings, data type icons and Immersive Reader are not built |
| Help | Help, Keyboard Shortcuts, Function List, What's New, Feedback, Contact Support | Help, Keyboard Shortcuts, Function List, What's New, Ask Claude for help. Feedback / Contact Support are not built (no network) |
| Draw | Select, Eraser, Pen, Pen, Highlighter, Action Pen, Draw with Touch | Select, Eraser, Pen (black), Pen (red), Highlighter on a drawing layer over the grid (one undo step per stroke, kept with the workbook in this app, not written into .xlsx) · Clear Drawings · Action Pen routes to Ask Claude. Touch and pen input work through pointer events; there is no separate "Draw with Touch" switch |
| Formula bar | Name Box · ✕ ✓ fx · formula with expand toggle at the right | Name Box (shows every area of a multi-area selection) · ✕ ✓ fx · formula (multi-line) with an expand toggle at the right |
| Center | Grid, fill handle, frozen panes | Same canvas grid; Ctrl+click (Windows) / ⌘+click (Mac) adds more ranges to the selection |
| Right | Copilot / task panes | Side pane (closed by default, like Copilot): Ask Claude, AI column, Clean, Pivot, Chart, Format, Validation, Names, Sparklines, Versions, PDF |
| Bottom | Sheet tabs: ‹ ›, All Sheets ☰, tabs, + · status bar: Workbook Statistics at the left; Average / Count / Sum, zoom − 100% +, help, full screen at the right | Same: ‹ › scroll the tabs, ☰ All Sheets, tabs, + · status bar: Workbook Statistics, Enter / Edit while editing, Average / Count / Min / Max / Sum, zoom − 100% +, Help, Full Screen |
| File | Backstage: New, Open, Info, Save a Copy, Download, Print, Share, Export, About, Options | File menu: New, Open, Recent workbooks, Bring your Excel data, Save a Copy (.xlsx, .csv, each sheet as .csv, PDF), Print (to PDF), Share, Version history, Options (settings) |

## 2. Features

### File and workbook
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| New blank workbook (Ctrl/⌘N) | daily | BUILT | |
| Open .xlsx / .xlsm / .xls / .csv / .tsv / .ods (Ctrl/⌘O, drag and drop) | daily | BUILT | Also paste cells from Excel |
| Save as .xlsx (Ctrl/⌘S) | daily | BUILT | Formulas, styles, widths, merges, freeze, filters, validation, tables, charts, PivotTables, notes |
| Save As… (F12 / ⇧⌘S): CSV, each sheet as CSV, PDF | weekly | BUILT | |
| AutoSave / recent list | daily | BUILT | Kept on this computer (IndexedDB) |
| Version history | rarely | BUILT | Local snapshots, restore |
| Print (Ctrl/⌘P) | weekly | NO | `window.print()` is blocked in artifacts; Print to PDF replaces it |
| Share ▾ (download a copy), Copy Link, Link to this Sheet | weekly | BUILT | Downloads .xlsx / .csv / .pdf; links are cell references inside this workbook |
| Online sharing, co-authoring, @mentions | weekly | NO | No server or accounts in an artifact |
| OneDrive / SharePoint | daily | NO | No network to other hosts |
| Templates gallery | rarely | AI | "Describe a table and Claude builds it" (`setCells`, `format`) |
| Password to open / encrypt | rarely | NO | Encrypted files can't be read; user is told to remove the password in Excel |
| Macros (VBA), Office Scripts, add-ins | rarely | NO | No VBA runtime; .xlsm opens, macros dropped on save (user is told) |
| Workbook Statistics (Ctrl+Shift+G) | rarely | BUILT | Review tab |

### Entering and editing
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Type into cell, Enter / Tab / Shift+Enter / Shift+Tab, Esc | daily | BUILT | Tab-Tab-Enter returns to the starting column like Excel |
| F2 edit in cell, formula bar editing, ✕ ✓ buttons | daily | BUILT | |
| Alt+Enter line break, Ctrl+Enter fill selection | weekly | BUILT | |
| Undo / Redo (Ctrl/⌘Z, Ctrl+Y / ⇧⌘Z), Undo ▾ history | daily | BUILT | 150 steps; Undo ▾ undoes several at once |
| Cut / Copy / Paste (ribbon, context menu, shortcuts) | daily | BUILT | Ribbon Paste uses the in-app clipboard; from other apps use ⌘V (browser rule) |
| Paste Special dialog (Ctrl+Alt+V / ⌃⌘V): All, Formulas, Values, Formats, Transpose | daily | BUILT | Paste Values ⇧⌘V |
| Paste Special: operations (add / multiply), skip blanks, column widths, paste link | rarely | AI | `copy`, `setCells`, `resize` |
| Fill handle drag (copy, linear series, text+number, dates, months / weekdays), double-click to fill down | daily | BUILT | |
| Fill Down / Right / Up / Left (Ctrl/⌘D, Ctrl/⌘R), Fill ▸ Series… (linear, growth, date) | weekly | BUILT | |
| Flash Fill (Ctrl/⌘E) | weekly | BUILT | |
| AutoFill options button, custom lists | rarely | AI | `setCells` |
| Insert / delete rows and columns, insert / delete sheet | daily | BUILT | Home > Insert / Delete, context menu, Ctrl+Shift+= / Ctrl+− |
| Insert cells with shift right / down | rarely | AI | `copy` with move, `clear` |
| Clear: All / Formats / Contents / Notes / Hyperlinks | weekly | BUILT | |
| Find, Replace (Ctrl/⌘F, Ctrl+H), match case, entire cell | daily | BUILT | |
| Replace with regular expressions / inside formulas only | rarely | AI | `replace` (regex, inFormulas) |
| Go To (Ctrl+G / F5), Name Box navigation | weekly | BUILT | |
| Go To Special (blanks, constants, formulas, visible cells) | rarely | AI | Claude reads the cells with `getRows` and acts on them with `format` / `setCells` / `clear`; no dialog |
| Select row (Shift+Space), column (Ctrl+Space), all (Ctrl/⌘A), region (Ctrl+Shift+*), Ctrl/⌘+arrows, Ctrl+Shift+arrows, Ctrl+Home/End | daily | BUILT | |
| Multi-area selection (Ctrl+click on Windows, ⌘+click on Mac; cells, row and column headers) | weekly | BUILT | Formatting, number formats, cell styles, borders, Clear and Delete apply to every area as one undo step; the Name Box lists the areas. Copy, sort and charts use the active area (Excel refuses most of these on multiple areas too) |
| Drag selection border to move cells | weekly | NO | Not built; Cut + Paste does it, or `copy` with move |
| Insert date / time (Ctrl+; / Ctrl+Shift+:), copy from above (Ctrl+' / Ctrl+Shift+") | rarely | BUILT | |
| Spelling (F7) | weekly | AI | Review > Spelling asks Claude, which fixes typos with `setCells` |
| AutoCorrect, AutoComplete from column | weekly | NO | Not built |

### Formatting
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Font, size, grow / shrink, bold, italic, underline, double underline, strikethrough, font color, fill color, More Font Styles | daily | BUILT | Double underline is saved as `<u val="double"/>` and read back |
| Borders menu (all, outside, thick, top / bottom, none, color) | daily | BUILT | Ctrl+Shift+& / _ |
| Alignment ▾ (left / center / right, top / middle / bottom), Wrap Text, Merge ▾ (Merge & Center, Merge Across, Merge Cells, Unmerge) | daily | BUILT | |
| Number formats: General, Number, Currency, Accounting, dates, time, percent, fraction, scientific, text, custom codes; $ % , buttons; increase / decrease decimal | daily | BUILT | Ctrl+Shift+~ ! $ % ^ # @ |
| Format Cells dialog (Ctrl/⌘1): Number, Alignment, Font, Border, Fill | daily | BUILT | One undo step |
| Format Painter (single, double-click to lock) | weekly | BUILT | |
| Cell Styles gallery (Good / Bad / Neutral, headings, Total, input / output, accents, Comma / Currency / Percent) | weekly | BUILT | |
| Conditional Formatting (highlight rules, top / bottom, data bars, color scales, icon sets, formula, manage rules) | weekly | BUILT | Side pane |
| Format as Table (styles, banded rows, filter buttons, total row), convert to range | weekly | BUILT | Ctrl/⌘T |
| Row height / column width dialogs, AutoFit, drag to resize, hide / unhide | daily | BUILT | Home > Format |
| Indent, text orientation / rotation, shrink to fit | rarely | NO | Not drawn by the grid; kept as-is in files that have them |
| Diagonal / double / dashed border styles | rarely | NO | Thin and thick only |
| Themes, theme colors and fonts | rarely | NO | Theme colors in files are read and kept; changing the theme isn't offered |
| Custom cell styles (New Cell Style) | rarely | AI | `format` on a range |
| Rich text inside one cell (part bold) | rarely | NO | Kept from files, not editable |

### Formulas
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| 300+ functions incl. XLOOKUP, FILTER, SORT, UNIQUE, LET, LAMBDA, dynamic arrays, GROUPBY / PIVOTBY | daily | BUILT | |
| Formula autocomplete, argument hints, click cells to add references, F4 absolute toggle, range colors | daily | BUILT | |
| AutoSum (Alt+=) with Average / Count / Max / Min | daily | BUILT | |
| Insert Function (Shift+F3), function library menus by category, More Functions (Statistical, Information), Function List | weekly | BUILT | |
| Structured table references | weekly | BUILT | |
| Name Manager (Ctrl+F3), Define Name, Use in Formula, name from the Name Box | weekly | BUILT | |
| Show Formulas (Ctrl+`) | weekly | BUILT | |
| Trace Precedents (select precedents, Ctrl+[) | rarely | BUILT | Selects the first referenced range instead of drawing arrows |
| Trace Dependents, Evaluate Formula step by step, Watch Window, Error Checking | rarely | AI | Claude reads formulas with `getRows` (formulas:true) and `evaluateFormula` and explains |
| Calculate Workbook (F9), Calculate Sheet (⇧F9), Calculation Options | rarely | BUILT | Calculation is always automatic; the Manual option is shown as unavailable |
| Create names from selection | rarely | AI | `name` |
| Formula from a description, explain a formula, fix an error | weekly | AI | Ask panel, formula card with Insert; `evaluateFormula` checks it first |
| Data types (Stocks, Geography), IMAGE(), WEBSERVICE | rarely | NO | No network |

### Data
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Sort A→Z / Z→A, Custom Sort with levels | daily | BUILT | |
| AutoFilter (Ctrl+Shift+L): value list, search, text / number / date conditions, clear | daily | BUILT | Saved into the .xlsx |
| Sort by color, filter by color, custom list order | rarely | AI | `sort` on a helper column written with `setCells` |
| Advanced Filter (criteria range, copy to another place) | rarely | AI | `filter`, `copy`, `setCells` with FILTER() |
| Remove Duplicates | weekly | BUILT | |
| Text to Columns | weekly | BUILT | Clean pane; also `split` |
| Data Validation (list dropdown, number / date / length / custom, messages, circle invalid) | weekly | BUILT | |
| Group / Ungroup rows and columns with outline levels | rarely | BUILT | |
| Subtotal | rarely | BUILT | As a table total row; subtotals by group via Claude (`pivot`, `setCells` with SUBTOTAL) |
| Consolidate | rarely | AI | `pivot`, `setCells` with SUMIFS across sheets |
| What-If: Goal Seek, Scenario Manager, Data Table; Solver; Forecast Sheet | rarely | AI | Claude iterates with `evaluateFormula` and writes results with `setCells`; no dedicated dialogs |
| Get & Transform (Power Query), Queries & Connections, web / database sources | weekly | NO | No network; Get Data ▾ opens a local text / CSV / Excel file and Queries & Connections says so |
| Workbook Links (links to other workbooks) | rarely | BUILT | Lists the external references found in formulas; updating them is NO (no other files), replacing them with values is AI (`transform` toValues) |
| Refresh All | weekly | BUILT | Refreshes PivotTables |
| Trim, change case, text to numbers, fix dates, fill blanks, delete empty rows | weekly | BUILT | Clean pane; also `transform` |
| Classify / extract / translate / summarize a column row by row | weekly | AI | AI Column pane (batched `sample.json`), preview, Stop, one undo |
| Standardize spellings of the same value | rarely | AI | Clean pane (`sample.json` proposes groups), review before apply; or `replace` |

### Insert
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| PivotTable (rows, columns, values, sum / count / average / min / max), saved as a native PivotTable | weekly | BUILT | |
| PivotTable filters area, calculated fields, grouping dates, multiple row fields | rarely | AI | `pivot`, or GROUPBY / PIVOTBY formulas via `setCells` |
| Recommended Charts (Insert tab) | rarely | BUILT | Opens the all-charts pane on the selection |
| Recommended PivotTables | rarely | AI | "Chart from a question" / Ask Claude (`aggregate`, `pivot`) |
| Charts: column, bar, line, area, pie, doughnut, scatter, combo, stacked, 100% stacked, waterfall, funnel; titles, legend, labels, trendlines, error bars | weekly | BUILT | Ribbon buttons insert from the selection; All Charts pane edits |
| Histogram, box & whisker, treemap, sunburst, radar, stock, surface, map charts | rarely | NO | Not built; existing ones in files are kept as-is |
| PivotChart | rarely | BUILT | Bound chart next to each PivotTable |
| Sparklines (line, column, win/loss) | rarely | BUILT | |
| Slicer, Timeline | rarely | BUILT | App panels; the filter is saved natively |
| Pictures | rarely | BUILT | |
| Shapes, icons, SmartArt, text boxes, WordArt, 3D models | rarely | NO | Not built; kept from files |
| Draw tab: pen, highlighter, eraser, select | rarely | BUILT | Drawing layer over the grid, one undo step per stroke, kept with the workbook in this app; not written into .xlsx (the toast says so) |
| Action Pen (ink that edits cells) | rarely | AI | Opens Ask Claude with the selection; any `applyOps` operation |
| Link (Excel: Ctrl+K) | weekly | BUILT | Insert > Link and the context menu. ⌘/Ctrl+K opens Ask Claude in this lineup, so the link shortcut differs |
| Notes (Shift+F2), previous / next, delete, show all | weekly | BUILT | |
| Threaded comments (Comments button, Review > Comments ▾, Insert > New Comment) | weekly | BUILT | As cell notes: new / edit, delete, previous / next, show all. Replies, @mentions and resolve need Microsoft 365 identities (NO) |
| Forms (Microsoft Forms) | rarely | NO | Online service |
| Header & footer, page numbers | rarely | BUILT | Sheet name + page numbers option in Print to PDF |
| Symbols, equations | rarely | AI | `setCells` |
| Checkboxes in cells | rarely | AI | `validation` list or `setCells` with ☐ / ☑ |

### Page layout and printing
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Orientation, paper size, scale to fit, print area (selection), print gridlines, repeat header rows | weekly | BUILT | Feed Save as PDF |
| Margins, page breaks, Page Break Preview, Page Layout view, print titles for columns | rarely | NO | PDF export uses fixed margins and automatic breaks |
| Gridlines view toggle | weekly | BUILT | |
| Headings (row / column headers) view toggle | rarely | NO | Not built |
| Background picture | rarely | NO | Not built |

### Review and view
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Freeze Panes (top row, first column, at selection, unfreeze) | daily | BUILT | |
| Zoom, 100%, Zoom to Selection, status bar zoom | daily | BUILT | 50–200% |
| Formula Bar toggle and expand toggle, single line / classic ribbon, Show tabs only | weekly | BUILT | Ribbon layout remembered |
| Full Screen, Navigation (sheets, names, charts), All Sheets list, sheet tab scroll arrows | rarely | BUILT | Full Screen hides the bars inside the window; Esc leaves |
| Editing / Viewing mode | weekly | BUILT | Viewing is read-only: typing, Delete, paste, ribbon edits and Claude's `applyOps` are refused with a message and a "Switch to Editing" button |
| Focus Cell, Headings toggle, data type icons, Immersive Reader, Sheet View, Catch up, Performance | rarely | NO | Not built |
| Split window, New Window, Arrange All, View Side by Side | rarely | NO | One window per app |
| Custom Views, Sheet Views | rarely | NO | Not built |
| Hide / unhide sheet, tab color, rename, duplicate, move (drag order via menu) | weekly | BUILT | Sheet tab context menu, Home > Format |
| Switch sheets (Ctrl+PgUp/PgDn, ⌥←/→) | daily | BUILT | |
| Protect Sheet / Workbook, Allow Edit Ranges | rarely | NO | Existing protection in a file is kept and written back; setting passwords isn't offered |
| Translate | rarely | AI | AI Column > Translate |
| Smart Lookup, Thesaurus, Accessibility checker | rarely | AI | Review > Accessibility asks Claude, which reads with `getRows` and fixes with `format` / `style` / `chart` / `sheet` only after you confirm |
| Track / Show Changes | rarely | NO | No shared history; local Version History instead |
| Status bar Average / Count / Sum (+ Min / Max), Ready / Enter / Edit | daily | BUILT | |
| Search box "Search tools, help and more" (Option+Q / Alt+Q) | weekly | BUILT | Lists commands, falls through to "Ask Claude to: …" |
| Help tab: Help, Keyboard Shortcuts, Function List, What's New; F1 | rarely | BUILT | Feedback / Contact Support are NO (no network) |
| Dark mode | weekly | BUILT | Follows the system, or Settings ⚙ > Light / Dark |

### Claude (where Excel has Copilot / Analyze Data)
| Feature | Rank | Decision | Notes |
|---|---|---|---|
| Ask Claude side pane (⌘/Ctrl+K, Ask Claude button, search fall-through, context menu) | daily | BUILT | Tools: `getRows`, `aggregate`, `evaluateFormula`, `applyOps`, `writeCells`, `fillColumn`, `formatRange`, `addHighlight`, `makeChart`, `sortData`, `addSheet` |
| Long-tail actions in plain words | weekly | AI | `applyOps` with 33 typed operations: setCells, fillFormula, clear, format, style, border, merge, insertRows, deleteRows, insertColumns, deleteColumns, resize, hide, group, sort, filter, freeze, sheet, conditionalFormat, validation, chart, pivot, table, name, note, link, replace, transform, split, copy, sparkline, view, select. Each batch is one undo step; each op is verified in code and listed in the chat with ✓ / ✕; "Undo these changes" in the chat |
| Analyze Data / summarize sheet | weekly | AI | `getRows`, `aggregate` |
| Create a table from a description | rarely | AI | Home screen prompt; `writeCells` |
| Chart or PivotTable from a question | weekly | AI | `aggregate`, `chart`, `pivot` |

## 3. BUILT / AI / NO

Rows in the tables above: **BUILT 79**, **AI 28**, **NO 24** (total 131). Every row ranked daily is BUILT except OneDrive / SharePoint (NO: no network in artifacts).

| Decision | What it means here | Rows |
|---|---|---|
| BUILT | Hand-built control in Excel for the web's place, with its name and shortcut | 79 |
| AI | Ask Claude does it to the workbook (one undo step, verified per operation, listed in the chat) | 28 |
| NO | Needs a network, accounts, macros or a renderer the app doesn't have | 24 |

Every **AI** row and the operations that make it possible:

| Feature | Operations / tools |
|---|---|
| Templates gallery | "Describe a table and Claude builds it" (`setCells`, `format`) |
| Paste Special: operations (add / multiply), skip blanks, column widths, paste link | `copy`, `setCells`, `resize` |
| AutoFill options button, custom lists | `setCells` |
| Insert cells with shift right / down | `copy` with move, `clear` |
| Replace with regular expressions / inside formulas only | `replace` (regex, inFormulas) |
| Go To Special (blanks, constants, formulas, visible cells) | Claude reads the cells with `getRows` and acts on them with `format` / `setCells` / `clear`; no dialog |
| Spelling (F7) | Review > Spelling asks Claude, which fixes typos with `setCells` |
| Custom cell styles (New Cell Style) | `format` on a range |
| Trace Dependents, Evaluate Formula step by step, Watch Window, Error Checking | Claude reads formulas with `getRows` (formulas:true) and `evaluateFormula` and explains |
| Create names from selection | `name` |
| Formula from a description, explain a formula, fix an error | Ask panel, formula card with Insert; `evaluateFormula` checks it first |
| Sort by color, filter by color, custom list order | `sort` on a helper column written with `setCells` |
| Advanced Filter (criteria range, copy to another place) | `filter`, `copy`, `setCells` with FILTER() |
| Consolidate | `pivot`, `setCells` with SUMIFS across sheets |
| What-If: Goal Seek, Scenario Manager, Data Table; Solver; Forecast Sheet | Claude iterates with `evaluateFormula` and writes results with `setCells`; no dedicated dialogs |
| Classify / extract / translate / summarize a column row by row | AI Column pane (batched `sample.json`), preview, Stop, one undo |
| Standardize spellings of the same value | Clean pane (`sample.json` proposes groups), review before apply; or `replace` |
| PivotTable filters area, calculated fields, grouping dates, multiple row fields | `pivot`, or GROUPBY / PIVOTBY formulas via `setCells` |
| Recommended PivotTables | "Chart from a question" / Ask Claude (`aggregate`, `pivot`) |
| Action Pen (ink that edits cells) | Opens Ask Claude with the selection; any `applyOps` operation |
| Symbols, equations | `setCells` |
| Checkboxes in cells | `validation` list or `setCells` with ☐ / ☑ |
| Translate | AI Column > Translate |
| Smart Lookup, Thesaurus, Accessibility checker | Review > Accessibility asks Claude, which reads with `getRows` and fixes with `format` / `style` / `chart` / `sheet` only after you confirm |
| Long-tail actions in plain words | `applyOps` with 33 typed operations: setCells, fillFormula, clear, format, style, border, merge, insertRows, deleteRows, insertColumns, deleteColumns, resize, hide, group, sort, filter, freeze, sheet, conditionalFormat, validation, chart, pivot, table, name, note, link, replace, transform, split, copy, sparkline, view, select. Each batch is one undo step; each op is verified in code and listed in the chat with ✓ / ✕; "Undo these changes" in the chat |
| Analyze Data / summarize sheet | `getRows`, `aggregate` |
| Create a table from a description | Home screen prompt; `writeCells` |
| Chart or PivotTable from a question | `aggregate`, `chart`, `pivot` |

Tested with a stubbed `sample` that returns tool calls (scratch `alt-excel2/t4.mjs`, 20 requests, each checked against the workbook model, plus undo of every AI step and redo): format + border, insert rows + merge + cell style, freeze, two-key sort, two-column filter and filter off, list validation, PivotTable, sheet rename / add + cross-sheet formulas + resize, replace, transform (upper), split, hide / group / row height, name / note / link, conditional format + chart, copy as values transposed to another sheet, remove duplicates + table with total row + sparkline + view, fillFormula + toValues + delete column, failed ops reported per op, and the search box falling through to Ask Claude.

## 4. Known gaps found in testing (P2)

- `.xls` files open and save as `.xlsx`; saving back to `.xls` is not offered.
- Ribbon Paste uses the in-app clipboard; content copied in another app comes in with ⌘/Ctrl+V only (browser rule).
- When the single line ribbon is wider than the window it scrolls sideways; Excel for the web folds the overflow into a "…" menu instead.
- Fixed this round: an AutoFilter that stopped above a total row is now saved with its original range (and follows inserted / deleted rows); Merge & Center on empty cells below the data now merges the whole selection.

## 5. What a long-time Excel user would still miss

1. Online sharing and co-authoring (Share only downloads a copy here).
2. Real printing with page breaks and margins (PDF only).
3. Power Query / external data connections.
4. VBA macros.
5. Shapes, text boxes, Forms and the newer chart types (histogram, box plot, treemap); Go To Special has no dialog (Claude does it).
