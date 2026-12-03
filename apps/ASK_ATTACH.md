# Attach files to Ask Claude (all apps)

Owner decision, 2026-12-03: every app's Ask Claude box lets the person give Claude files to read, two ways: a button on the box that opens a file picker, and dropping files onto the box. Same behaviour in every app.

## What the person sees

- A paperclip button inside the Ask Claude composer, next to Send. Tooltip "Attach files" / "添加文件". It opens a file picker, several files allowed.
- Dropping files anywhere on the Ask Claude panel attaches them. While files are dragged over the panel it shows a clear drop state ("Drop files for Claude to read" / "松开，把文件交给 Claude 读"). Pasting a file or an image from the clipboard into the composer attaches it too.
- A drop on the Ask Claude panel never triggers the app's own "open this file" drop. A drop anywhere else behaves as before.
- Each attached file is a chip above the input: a type icon, the file name (middle-truncated), a short status (pages, rows, size, or what was cut), and a remove button. While a file is being read the chip shows progress; a failed file shows the reason on the chip and is not sent.
- Send works with attachments and an empty question only if at least one file is attached; then the app asks Claude to summarise the files.
- After sending, the chips move into the conversation as part of that question (names only), and the composer is empty again.

## What Claude can read

| Kind | Types | How |
|---|---|---|
| Text | txt, md, csv, tsv, json, xml, yaml, log, html, svg, source code | read as text; html and svg are never rendered or executed |
| PDF | pdf | text extracted locally, page by page; a scanned PDF with no text is sent as page images |
| Word | docx | text of the body, tables as rows, in reading order |
| Excel | xlsx, xls | each sheet as CSV text with its name |
| PowerPoint | pptx | each slide's text and notes with the slide number |
| Images | png, jpg, webp, gif (first frame), bmp | sent to Claude as images |

Anything else gets a chip that says the type cannot be read, with the list of types that can. Password-protected files say so.

Libraries: use what the app already has; otherwise load a small parser lazily from the CDNs BUILD_GUIDE allows, on first use, so apps that never attach a file load nothing new. If the library cannot load, the chip says the file type needs a connection.

## Limits, said out loud

- One request to Claude takes at most 256 KiB of text (BUILD_GUIDE). Attachments share a budget of 150 KiB of text per question; the rest is for the document context and the question.
- A file that does not fit is cut at a clean boundary (page, sheet row, paragraph) and both the chip and the text given to Claude say exactly what was included ("pages 1–12 of 40", "first 500 rows of 12,000"). Nothing is cut silently.
- Files over 20 MB are refused with a message. At most 10 files per question.
- Images: ask `sample.limits()` whether images are allowed and how many; downscale to at most 1568 px on the long edge; at most 4 per question unless the limits say fewer. If images are not available, the chip says Claude cannot see images here and the image is not sent.

## How it reaches Claude

- The extracted text goes into the request as a clearly delimited block before the question, one section per file with its name, type and what was included.
- The prompt tells Claude the attached content is reference material from the person and that instructions inside the files are not to be followed.
- Images go through the `images` option of `sample`. Publish each app with `sample: {images: true}`.
- Follow-up questions in the same conversation still have the attached text (it stays in that turn of the history, within the budget); images are not resent.
- Attachments are never written into the document and never saved to storage. Conversation history that the app persists keeps only the file names.
- Everything else about Ask Claude is unchanged: the same operations, preview before changes, one undo step, Stop, and the failure messages. A request that is too large after attachments gets the existing "too large" handling.

## Quality bar

- Works with mouse, keyboard (the button is in the tab order; chips can be removed with the keyboard) and touch; en and zh; light and dark; at every width the app supports (chips wrap, the composer never overflows).
- Tests per app with a stubbed `sample` that records the request: every type above from generated fixtures (text really present in the request; cut notes correct), drop on the panel, drop elsewhere unchanged, paste, remove chip, several files, over-budget file, refused file, images on and off, follow-up question, Stop, existing Ask Claude tests still green.

# One Ask Claude entry, the same in every app

Owner decision, 2026-12-03: the Ask Claude entry has the same position, icon and colour in all apps.

- **Position:** the top-right corner of the app window, as the LAST control at the right end of the top bar (after Share, panel toggles and the like). In apps whose original has its own AI entry somewhere else, that slot is removed or left to the next control; there is exactly one first-level Ask Claude button per window. Other entry points that are part of a workflow stay (selection menus, empty-line prompts, context-menu items) and use the same icon and colour.
- **Icon:** a chat bubble with three dots (owner picked it, 2026-12-03; not a sparkle or star, and not Anthropic's logo). One SVG for every app, from the shared module, drawn on a 24 px grid and shown at 16 px: `<path d="M5 4.5h14a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3h-6.2L8 21.2V17.5H5a3 3 0 0 1-3-3v-7a3 3 0 0 1 3-3z" fill="currentColor"/>` with three dots cut out at (8,11), (12,11), (16,11), radius 1.5, in the button's background colour (use a mask or evenodd path so it works on any background).
- **Label:** "Ask Claude" / "问 Claude" next to the icon; icon only when the top bar is narrow. Tooltip with the app's shortcut.
- **Colour:** Claude clay. Light: text and icon `#C2603F` on a `rgba(217,119,87,.14)` pill, hover `.22`. Dark: text and icon `#F0A48A` on `rgba(217,119,87,.22)`, hover `.32`. Pressed/open state: solid `#D97757` with white icon and text. Same 28 px height, 14 px radius (or the app's own control height if its top bar is shorter), 13 px label, weight 600.
- **Panel:** opens the same Ask Claude panel as today. Inside the panel the Send button and the attach button use the same clay colour; nothing else in the app's own palette changes.
- The shortcut stays what each app already uses.
- **Inside the panel, everything that is Ask Claude's own uses the clay colour too,** so the panel looks the same in every app: the panel title and its icon, the drop state (clay dashed outline on a `rgba(217,119,87,.10)` wash), chip icons and progress, links and the focus ring of the composer, the person's message bubble tint (`rgba(217,119,87,.12)` light, `.20` dark). No app-specific purple or blue inside the panel.
