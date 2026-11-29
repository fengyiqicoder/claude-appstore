# Acrobat AI Alt: feature map against Adobe Acrobat (Pro / Reader desktop)

Sources (checked 2026-11-28): Adobe help "Workspace basics" (updated 2025-09-23) and "Keyboard shortcuts for Acrobat", both read from the Wayback copy because helpx.adobe.com refuses automated fetches; "Acrobat on desktop overview" (2025-12-04). The local Mobbin entry `web/0379 adobe` is the Adobe account / Creative Cloud web home, not Acrobat, so it was not used. Earlier research for the free tier is in `FREE_AUDIT.md`.

Decision: **BUILT** = hand-built UI in Acrobat's place · **AI** = done by asking the AI Assistant (the `apply` operations are named) · **NO** = not possible or not built (reason given).
Usage: D = daily, W = weekly, R = rarely (estimate for a normal office user).

## 1. Layout map

| Region | Acrobat (new experience) | Here |
|---|---|---|
| Global bar (top) | Menu (hamburger on Windows, menu bar on macOS: File, Edit, View, E-Sign, Window, Help) · Home · one tab per open document · "+ Create" · Help, notifications, account | `Menu` (File, Edit, View, Window, Help) · Home · document tabs with close buttons and an unsaved dot · `+ Create` · `Find text or tools` · Install as app. No help/notification/account icons (no Adobe account). |
| Document bar | All tools · Edit · Convert · E-Sign · … · Find text or tools · Save · Print · Share · AI Assistant | Same order. Undo/Redo buttons added. Print explains how to print the saved file. Share exports. `…` holds Save as, flatten, reduce size, protect, revert, properties. |
| Left pane | "All tools" list; picking a tool swaps the pane for that tool's options with a back arrow; "View more" | Same: 15 tools in Acrobat's order, then View more. ⇧F4 shows or hides it. |
| Center | The document with the floating Quick action toolbar on its left edge (Select, comment, highlight, draw, text, sign, AI) | Same floating vertical bar: Select, Hand, comment, highlight, underline, strikethrough, draw, shapes, text, sign, stamp, redact, AI. Under 760px it becomes a strip above the page. |
| Right panel | Opens from the right rail: AI Assistant / Generative summary, Comments, Bookmarks, Page thumbnails | Same four panels. AI Assistant holds Chat and Notes. |
| Right rail | Panel buttons at the top; page number, page up/down, rotate, page display, zoom at the bottom | Same. |
| Home view | Left nav (Recent, Starred, Adobe cloud storage, Agreements, other storage); "Recommended tools for you"; recent files list (Name, Sharing, Opened, Size) | Left nav (Recent, Your computer, Bring your Acrobat files); Recommended tools cards; Open a file; Recent list (Name, Opened, Size). No Starred, cloud or Agreements. |
| Search | "Find text or tools" finds text in the document and tools by name | ⌘F find bar (matches, next/previous) also lists matching tools; the top-bar box searches tools and commands. Anything else falls through to "Ask Claude to: …". |

## 2. Features

### Open, view, navigate
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Open PDF (picker, drag, paste), several at once, tabs | D | BUILT | ⌘O, Ctrl+Tab between tabs, ⌘W closes |
| Recent files, reopen without picking again | D | BUILT | Home › Recent; Menu › File |
| Password-protected PDFs | W | BUILT | Asks for the password |
| Scroll, page up/down, go to page | D | BUILT | ← →, Home/End, ⇧⌘N, page box in the rail |
| Zoom in/out, fit page, actual size, fit width | D | BUILT | ⌘= ⌘− ⌘0 ⌘1 ⌘2 |
| Marquee zoom, dynamic zoom, loupe | R | NO | Not built; use zoom shortcuts |
| Rotate view | W | BUILT | ⇧⌘+ / ⇧⌘− and the rail button |
| Single page / two-page / two-page with cover | W | BUILT | Page display button, Menu › View |
| Full screen mode | W | BUILT | ⌘L |
| Read mode, dark page colors | R | BUILT | "Dark pages" |
| Find in document, next/previous | D | BUILT | ⌘F, ⌘G, ⇧⌘G |
| Advanced search across files, search index | R | NO | Ask across open files with AI Assistant instead |
| Page thumbnails panel | D | BUILT | Right rail; drag to reorder, right-click for page actions |
| Bookmarks panel (read) | D | BUILT | Jumps to destinations |
| New bookmark, rename, delete | W | BUILT | ⌘B; double-click to rename; saved into the PDF outline |
| Nested bookmark editing by drag, bookmark styles/actions | R | NO | Levels can be set through AI Assistant (`add_bookmarks` with `level`) |
| Links (web and internal) | D | BUILT | |
| Attachments panel | R | BUILT | Listed under Bookmarks |
| Layers, articles, destinations, signatures, tags panels | R | NO | Not built |
| Select and copy text | D | BUILT | |
| Snapshot tool | R | BUILT | Export this page as PNG/JPEG (whole page only) |
| Read Out Loud | R | BUILT | Menu › View; needs the `tts` capability |
| Document properties (⌘D) | W | BUILT | Read-only dialog |
| Edit title/author/subject/keywords | R | AI | `set_properties` |
| Print | D | NO | `window.print()` is blocked in artifacts; Save, then print the file |
| Hand tool, Select tool | D | BUILT | H, V, hold Space |
| Measure objects | R | NO | Not built |

### Comment
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Sticky note | D | BUILT | S |
| Highlight, underline, strikethrough | D | BUILT | U, ⇧U cycles; from a selection or with the tool on |
| Comment on a highlight | D | BUILT | |
| Text box / typewriter | D | BUILT | X |
| Freehand drawing | W | BUILT | D |
| Shapes: rectangle, oval, line, arrow | W | BUILT | R, O, L, A |
| Cloud, polygon, connected lines, callout | R | NO | Not built |
| Stamps | W | BUILT | K; standard stamp names |
| Custom image stamp | R | BUILT | Edit › Image |
| Attach file / record audio as a comment | R | NO | Not built |
| Replace/insert text markups | R | NO | Use strikethrough plus a comment |
| Comments list: jump, reply, author, export | D | BUILT | Right rail › Comments |
| Comment status (Accepted/Rejected), checkmarks, filters, sort | R | NO | Not built |
| Edit, move, resize, recolor, delete comments | D | BUILT | |
| Edit comments made in Acrobat/Preview | D | BUILT | Untouched ones are saved back byte-for-byte |
| Bulk changes: recolor every highlight, delete all stamps, delete comments on pages… | W | AI | `recolor_comments`, `delete_comments` (type, pages, contains, ids) |
| Highlight every occurrence of a phrase, with a note | W | AI | `highlight` / `underline` / `strikethrough` with `text`, `pages`, `comment` |
| Add notes, text, stamps by description | W | AI | `note`, `text_box`, `stamp` |
| Reply to / rewrite a comment | R | AI | `reply`, `edit_comment` |
| Shared review, @mentions, cloud comments | W | NO | Needs Adobe's cloud |

### Fill & Sign, forms
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Fill AcroForm fields | D | BUILT | Tab between fields |
| Fill a form from a description ("fill my name as…") | W | AI | `fill_form` |
| Signature and initials: type, draw, image | D | BUILT | Kept on this device |
| Add text, check, cross, dot, date on flat forms | D | BUILT | |
| Autofill from a saved profile | W | BUILT | |
| Clear form, flatten on save | W | BUILT | |
| Request e-signatures, track agreements | W | NO | Needs an e-sign service and email |
| Certificate digital signatures, certify, timestamp | R | NO | Needs a certificate store |
| Prepare a form (create/edit fields), JavaScript calculations | R | NO | Not built; XFA and scripted forms can't run here |
| Import/export form data (FDF, XFDF) | R | NO | Not built |

### Edit a PDF
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Edit text | W | BUILT (limited) | T: click a line, retype it. The new text is drawn in a standard font; no reflow, no original font. On save the old words are removed from the page (glyph-level, the rest of the line keeps its place); if a page can't be cleaned that way it is saved as an image. "Remove the original text when saving" (on by default) in the edit's inspector keeps them if unticked |
| Add text | D | BUILT | X |
| Add image | W | BUILT | PNG/JPEG/WebP/GIF, move and resize |
| Move/resize/replace existing images and objects | R | NO | pdf-lib can't address page objects |
| Crop pages | W | BUILT | C |
| Header & footer | W | BUILT | Six positions, {n} and {N} |
| Page numbers, Bates-style numbering | W | BUILT | Format, start number, page range |
| Watermark (text) | W | BUILT | |
| Background, image watermark | R | NO | Not built |
| Links: add/edit | R | NO | Not built |
| Add header/footer/numbers/watermark by description | W | AI | `page_numbers`, `header_footer`, `watermark` |
| Spell check, find and replace text | R | NO | Find-and-redact exists; replace doesn't |

### Organize pages
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Reorder by drag, rotate, delete | D | BUILT | Organize view and thumbnails; ⇧⌘R, ⇧⌘D |
| Insert blank page, insert from file | W | BUILT | ⇧⌘T, ⇧⌘I |
| Extract pages | W | BUILT | |
| Split by page count | W | BUILT | Saves a .zip of PDFs |
| Split by file size or top-level bookmarks | R | NO | Not built |
| Replace pages, duplicate pages | R | NO | Insert + delete instead |
| Page changes by description ("move the last page to the front", "delete the blank pages", "rotate every landscape page") | W | AI | `move_pages`, `reorder_pages`, `delete_pages`, `rotate_pages`, `insert_blank_page`, `extract_pages` |
| Page labels, page boxes dialog | R | NO | Not built |

### Combine, create, export
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Combine files (PDFs and images), reorder before combining | W | BUILT | Result opens as Binder1.pdf |
| Create PDF from images | W | BUILT | |
| Create PDF from Word / PowerPoint / text | W | BUILT (limited) | Text only: the file opens as text pages and converts to a plain PDF; no original layout |
| Create from web page, clipboard, scanner, Excel | R | NO | No network or device access; Excel not built |
| Blank PDF | R | BUILT | |
| Export to Word | W | BUILT (limited) | Headings, paragraphs, lists and simple tables as editable text; no images, fonts or exact layout |
| Export to Excel | W | BUILT | Aligned text split into cells per page; "Extract tables" uses Claude for real tables |
| Export to PowerPoint | R | NO | Not built |
| Export to image (PNG, JPEG) | W | BUILT | One page or all pages as .zip |
| Export to text, Markdown | W | BUILT | |
| Export to HTML, RTF, XML, PDF/A, EPS | R | NO | Not built |
| Save, Save as, save in place | D | BUILT (limited) | Save downloads a PDF; artifacts can't overwrite the original file |
| Reduce file size / Compress | W | BUILT | Clean-up, or resample JPEG images (text stays text) |
| Optimizer with fine settings, font subsetting | R | NO | Not built |

### Protect, redact
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Protect with password (open password, print/copy permissions) | W | BUILT | Encrypting build of pdf-lib, loaded only when used |
| Change/remove the password of a protected PDF | R | NO | Not built |
| Redact text and images (mark, then apply) | W | BUILT | ⇧Y; redacted pages become images so the content is gone |
| Find text & redact | W | BUILT | |
| Redact pages | R | BUILT | |
| Redact by description ("remove every email address") | W | AI | `redact` with `apply`, `redact_pages` |
| Redaction patterns (SSN, phone…), overlay text, codes | R | AI | Ask in words; Claude finds the strings and redacts each |
| Remove hidden information (metadata) | R | BUILT | Title, author, XMP |
| Sanitize: hidden layers, scripts, embedded content | R | NO | Not built |
| Certificate encryption, security policies | R | NO | Needs certificates |

### Scan & OCR
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Recognize text in scanned pages | W | AI | Claude reads the page images; text is used for search, chat and export, not written into the PDF |
| Scan from scanner/camera, enhance scans | R | NO | No device access |

### AI Assistant and generative features
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Ask questions with page citations, across several files | D | BUILT | ⌘K; right panel |
| Generative summary | D | BUILT | All tools › Generative summary |
| Outline → bookmarks | W | BUILT | Bookmarks › Generate; one undo step |
| Extract tables to Excel/CSV | W | BUILT | |
| Translate a page | W | BUILT | |
| Explain / summarize / translate a selection | D | BUILT | Selection toolbar |
| Key takeaways, study notes, key numbers, draft an email, compare documents | W | BUILT | AI Assistant › Tools |
| Do it for me: multi-step changes in plain words | W | AI | `apply` with any list of operations; one undo step, results verified |
| Use guided actions (Action Wizard) | R | AI | Describe the steps to AI Assistant |
| Compare files (visual diff) | R | AI | Text comparison by Claude; no side-by-side visual diff |
| Generate images, voice input | R | NO | Not available |

### Other tools under "View more"
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Add a stamp | W | BUILT | |
| Add rich media (video, sound, 3D) | R | NO | Not possible to author with pdf-lib |
| Apply PDF standards (PDF/A, PDF/X), preflight | R | NO | No validator in the browser |
| Use a certificate | R | NO | No certificate store |
| Use JavaScript, document actions | R | NO | Scripting is blocked |
| Use print production (output preview, separations) | R | NO | Not possible |
| Add search index, accessibility tagging/check | R | NO | Not built |
| Create custom tool, customize quick tools | R | NO | Not built |
| PDF Portfolios | R | NO | Not built |

## 3. Counts

123 features listed: BUILT 70 (4 of them marked limited) · AI 14 · NO 39.

What a long-time Acrobat user would still miss most: (1) true in-place text editing with the original fonts and reflow, and editing existing images; (2) printing from the app and saving over the original file; (3) Request e-signatures, shared reviews and anything else that lives in Adobe's cloud; (4) Prepare a form (creating fields) and certificate signatures; (5) layout-faithful export to Word/PowerPoint with images, and a searchable text layer written by OCR.

## 4. The AI Assistant's page functions

`get_document`, `read_pages`, `find_text`, `list_items` (read) and `apply` (write). `apply` takes a list of operations and runs them as one undo step: `highlight`, `underline`, `strikethrough`, `note`, `text_box`, `stamp`, `redact`, `redact_pages`, `delete_comments`, `recolor_comments`, `edit_comment`, `reply`, `delete_pages`, `rotate_pages`, `move_pages`, `reorder_pages`, `insert_blank_page`, `extract_pages`, `add_bookmarks`, `remove_bookmarks`, `fill_form`, `page_numbers`, `header_footer`, `watermark`, `set_properties`, `go_to_page`. Each operation checks the document after it runs; the chat shows those checked results with an Undo button. Where the host doesn't offer page functions, Claude returns the same operations as JSON and the app runs them the same way.

## 5. Shortcuts carried over from Acrobat

⌘O open · ⌘S save · ⌘P print (explains) · ⌘W close · ⌘D properties · ⌘F find · ⌘G / ⇧⌘G next/previous · ⌘= / ⌘− zoom · ⌘0 fit page · ⌘1 actual size · ⌘2 fit width · ⇧⌘+ / ⇧⌘− rotate view · ⌘L full screen · ⇧⌘N go to page · ← → pages · Home/End · Ctrl+Tab next tab · ⇧F4 tools pane · ⌘B new bookmark · ⇧⌘I insert pages · ⇧⌘T blank page · ⇧⌘D delete pages · ⇧⌘R rotate pages · ⌘Z / ⇧⌘Z · single keys V H S U ⇧U D X T K ⇧Y C R O L A · Esc back to Select. Added: ⌘K AI Assistant.
Different from Acrobat: single-key tools are always on (Acrobat needs a preference); R/O/L/A pick shapes here (Acrobat: select object, edit object, link, forms).
