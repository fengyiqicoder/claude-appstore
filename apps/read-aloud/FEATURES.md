# Speechify AI Alt: feature map

Target: Speechify (text-to-speech reader; web app, Mac/Windows apps, iOS/Android, browser extension).

Sources: local Mobbin library `ios/0637_speechify-ios` (210 screens, 44 named flows; looked at Home, Library, Adding a document, Customizing a document, Summarizing a text, Generating a quiz, Text options, Table of contents, Skip content, Edit text, Sleep timer, Changing voices, Typing text, Pasting a web link, Settings), Speechify's public text-to-speech page, and its help-center article on hot keys (Space or P play/pause, ← → skip, ↑ speed up). The web app was not opened or logged in to; where web and iOS differ this file follows the iOS screens and the public help text.

Decision key: **BUILT** = hand-built UI in the same place and with the same name. **AI** = done by asking Claude (Ask Claude, ⌘K); the operations that make it possible are named. **NO** = not possible in an artifact, with what replaces it.

Usage rank is an estimate: daily / weekly / rarely.

## 1. Layout map

| Region | Speechify | Speechify AI Alt |
|---|---|---|
| Left / bottom nav | Home, Library, + (New), Book Store, Profile. Web: sidebar with New, Library, folders | Sidebar: **New** button, search, **All Files**, **Recently listened**, **Folders** (+), **Recents** |
| Launch view | Home/Library: "Import & Listen" tiles (Files, GDrive, Kindle, Gmail, Scan, Type, Link, More), file list with `% · date · type` and a ⋯ menu per file | Library: **Import & Listen** tiles (Files, Folder, Type or Paste Text, Web Article, Sample), **Continue listening**, file list with progress, date, type and a ⋯ menu |
| New / + sheet | Create: Scan Text, Type or Paste Text, Paste Web Link, Chat with AI. Import: Kindle, From Computer, Google Drive, Gmail, Dropbox, OneDrive | **New** menu: Create (Type or Paste Text, Paste Web Article, New Folder), Import (From Computer, A Whole Folder, Bring your Speechify files…) |
| Reader top bar | ⌄ back, `Aa` (Change appearance), `AI`, contents/notes, ⋯ (Text options) | ‹ Back to Library, title, `Aa` **Change appearance**, Focus mode, Bookmark, Contents/notes, **Ask Claude**, ⋯ **Text options** |
| Reader centre | The document, current sentence tinted, current word darker | Same: sentence + word highlight, click any sentence to read from there |
| Player (pinned bottom) | progress with elapsed / remaining, voice avatar (left), « play/pause », speed chip "1.5× Speed" (right) | progress with elapsed / remaining, **voice chip** (left), ⏮ « ▶ » ⏭, Sleep Timer, **speed chip** (right) |
| ⋯ Text options | Download Audio, Table of Contents, Rename, Adjust Document, Auto Skip Content, Edit Text, Sleep Timer, Auto-Hide Player, Mix with background music, Feedback | Table of Contents, Rename, **Auto Skip Content**, **Edit Text**, **Sleep Timer**, Move to Folder, Undo/Redo, Export text / Markdown / highlights and notes, Copy all text, Keyboard shortcuts |
| AI | `AI` button → sheet with Summarize Text, Generate Quiz, "Or ask anything" box | Right panel **Ask Claude**: Summarize Text, Generate Quiz, Flashcards, Simplify for listening, Translate, Clean up PDF text, and the ask box. Tabs: Ask Claude · Notes · Contents |
| Shortcuts | Space or P play/pause, ← → skip back/forward, ↑ faster (↓ slower) | Same, plus Shift+← → paragraph, [ ] chapter, + − speed, H highlight, B bookmark, F focus, ⌘K Ask Claude, ⌘O open, ⌘Z / ⇧⌘Z |

## 2. Features

### Library and import

| Feature | Use | Decision |
|---|---|---|
| Library list with progress %, date, type | daily | BUILT |
| Recently listened / continue where you left off | daily | BUILT (Continue listening cards, Recently listened view, Recents in the sidebar; position saved per document) |
| Import PDF | daily | BUILT (text layer; running headers, footers and page numbers removed on import; outline becomes chapters) |
| Import EPUB | weekly | BUILT (DRM-free; nav/NCX titles become chapters) |
| Import Word .docx | weekly | BUILT (headings, lists, quotes) |
| Import TXT, Markdown, HTML | weekly | BUILT |
| Type or Paste Text | daily | BUILT (dialog, and ⌘V anywhere) |
| Paste Web Link | daily | NO: an artifact cannot fetch other sites. Replaced by **Paste Web Article** (copy the page, paste; headings are kept as chapters) and by opening saved .html files |
| Multi-file import, drag and drop | weekly | BUILT (any number of files; summary with counts; duplicates skipped) |
| Import a whole folder | rarely | BUILT (folder picker or drop; the folder becomes a library folder, sub-folders included) |
| Folders: create, rename, delete, move files | weekly | BUILT (sidebar, ⋯ menu, drag a file onto a folder) |
| Search library | weekly | BUILT |
| Sort files | weekly | BUILT (recently listened, date added, name, progress) |
| Rename a file | weekly | BUILT (dialog, as in Speechify) |
| Delete file / Deleted files bin | weekly | BUILT as Remove with an 8-second Undo; no permanent bin |
| Google Drive, Dropbox, OneDrive, Gmail, Kindle import | weekly | NO: no connectors to those services here. Download the file and add it; the first-run "Bring your Speechify files" step explains this |
| Scan Text with the camera, crop, skew, columns | weekly on phone | NO: no camera in the desktop artifact, and no OCR. Scanned PDFs without a text layer are refused with a clear message. (The store's Image to Text app does OCR.) |
| Book Store, wishlist | rarely | NO: store content is Speechify's own. Any DRM-free EPUB opens |
| Sync across devices, account | daily | NO: the library lives on this computer (IndexedDB). Two open windows stay in step |
| Open another document by name | weekly | AI: `open_document` |
| File this under a folder by asking | rarely | AI: `move_to_folder` (creates the folder if missing) |

### Reader and playback

| Feature | Use | Decision |
|---|---|---|
| Play / pause | daily | BUILT (button, Space, P) |
| Sentence + word highlighting | daily | BUILT (word timing is estimated from the sound position, since the voice API reports time, not words; can be a word or two off) |
| Click any sentence to read from there | daily | BUILT (also "Read from here" on a selection) |
| Skip back / forward | daily | BUILT by sentence (← →) and paragraph (Shift+← →), chapter ([ ]). Speechify skips by 10 s or sentence; there is no seeking inside a line in the voice API, so sentence is the smallest step |
| Progress bar, elapsed and remaining time | daily | BUILT (bar moves within the chapter; times are for the whole document, estimated from length and speed) |
| Speed control | daily | BUILT: chip, popover with big readout, words per minute, slider, 0.1 steps, presets; ↑ ↓ and + −. Range is **0.7× to 1.5×** with Claude voices (0.5× to 3× with browser voices). Speechify goes to 4.5×: the platform limit is stated in the popover |
| Voice picker with preview | daily | BUILT: the 4 Claude voices, each with a preview button; other languages are read in a voice for that language |
| 1,000+ voices, premium voices, accents filter | weekly | NO: the platform has 4 voices. Browser voices are used where Claude voices are unavailable |
| Celebrity voices | weekly | NO: not offered by the platform, and not ours to imitate. The 4 Claude voices replace them |
| Voice cloning | rarely | NO: no recording-to-voice service here. Replaced by the 4 voices |
| Auto-scroll | daily | BUILT (pauses for 4 s when you scroll yourself; "Back to the reading" button) |
| Auto Skip Content: Headers, Footers, Footnotes, Citations, Parentheses, Brackets, Braces, URLs | daily for papers | BUILT (8 switches; skipped text stays visible, dimmed and struck through) |
| Enhanced Skipping (AI) | weekly | AI: `set_skip`, or for content the switches can't describe `find_replace` / `delete_paragraphs` / `transform` ("skip the reference list") |
| Change appearance: text size, theme (Device/Basic/Warm + dark), font | weekly | BUILT (size 13 to 34, Device/Basic/Warm/Dark, Serif/Sans/Easy-read, line width, highlight style) |
| Page turn style (Scroll/Curl/Slide), original-PDF view, Apply themes to PDFs | weekly | NO: documents are shown as reflowed text only; the original page image is not rendered. Scroll is the only mode |
| Dark mode | daily | BUILT |
| Focus reading mode | weekly | BUILT (F: hides the sidebar, toolbar and panel, dims everything but the paragraph being read) |
| Table of Contents | weekly | BUILT (Contents tab and Text options) |
| Sleep timer | weekly | BUILT (5/10/15/30/45/60 min, end of chapter) |
| Edit Text | rarely | BUILT (per chapter, undo/redo) |
| Bookmarks | weekly | BUILT (B) |
| Highlights and notes | weekly | BUILT (select → Highlight / Note, H; Notes tab; kept through text edits when the passage survives) |
| Export highlights and notes | rarely | BUILT (.md, also Copy) |
| Download Audio (MP3) / offline voices | weekly | NO: the platform plays the sound itself and never hands it to the page. Text exports as .txt / .md |
| Auto-Hide Player | rarely | NO as a separate switch: Focus mode hides the chrome instead |
| Mix with background music | rarely | NO: the page does not control other apps' audio |
| Adjust Document (crop, columns) | rarely | NO: no page images. Messy PDF text is fixed with "Clean up PDF text" or Edit Text |
| Read only some chapters / pages | weekly | AI: `read_only` (a bar shows the range, "Read everything" clears it) |
| Jump to a place by description ("go to where the storm starts") | weekly | AI: `search_text` + `goto` / `play` |
| Change several settings in one sentence | weekly | AI: `set_speed`, `set_voice`, `set_sleep`, `set_appearance` |
| Find and replace, delete a section | rarely | AI: `find_replace`, `delete_paragraphs`, `replace_paragraphs` |
| Keyboard shortcut customisation | rarely | NO: fixed keys, listed under Keyboard shortcuts |
| Listening statistics, streaks, reading goal | weekly | NO (not built): only per-document progress is kept |
| Daily microlearning | rarely | NO: Speechify's own content |

### AI

| Feature | Use | Decision |
|---|---|---|
| Summarize Text: Short/Medium/Long, Paragraph/Bullet Points, pages | weekly | BUILT (length, mode, this chapter / whole document; citations jump to the passage; Listen; Save to library) |
| Generate Quiz | weekly | BUILT (multiple choice, explanation and citation after each answer, score) |
| "Or ask anything" chat about the file | weekly | BUILT: Ask Claude answers with [chapter.paragraph] citations that jump to the passage |
| Flashcards | rarely | BUILT (flip, next/previous, export CSV for Anki) |
| Simplify for listening | rarely | BUILT (new document, original untouched) |
| Translate and listen | weekly | BUILT (11 languages → new document read in that language); any other language via AI: `transform` with `language` |
| Clean up PDF text | weekly | BUILT (before/after review, undo) |
| Explain a passage | weekly | BUILT (selection → Explain) |
| "Make a 5-minute summary and read that" | weekly | AI: `transform` with `words` and `play` |
| "Quiz me on what I just heard" | weekly | AI: `quiz` |
| "Rewrite chapter 2 in plain English, in place" | rarely | AI: `transform` with `target:"replace"` (one undo step; refused if Claude's output is cut short) |
| Write something new and read it ("a bedtime version of this") | rarely | AI: `new_document` with `play` |
| Keep a note, bookmark or highlight by asking | rarely | AI: `note`, `bookmark`, `highlight` |
| AI Podcasts, Voice typing / dictation, Dubbing, Voice Over studio | rarely | NO: separate Speechify products that need audio generation or the microphone pipeline |
| Browser extension (read any page in place) | daily for some | NO: an artifact cannot run inside other pages. Replaced by Paste Web Article and ⌘V |

### Ask Claude operations (tool `apply`, plus `read_text` and `search_text`)

`play`, `pause`, `stop`, `goto`, `set_speed`, `set_voice`, `set_sleep`, `set_skip`, `set_appearance`, `read_only`, `replace_paragraphs`, `delete_paragraphs`, `find_replace`, `transform`, `new_document`, `quiz`, `flashcards`, `note`, `bookmark`, `highlight`, `rename`, `move_to_folder`, `open_document`.

Every result is checked in code before it is shown (the green/red lines on the answer come from the app, not from Claude). Settings changes, text changes (one undo step), new documents, quizzes and folder moves can be reverted with **Undo** on the answer. Where page tools are unavailable the same operations come back as JSON in one round.

## 3. Counts

BUILT 40 · AI 12 · NO 18.

## 4. What a long-time Speechify user will still miss

1. Speeds above 1.5× (Speechify: up to 4.5×).
2. The voice catalogue: celebrity, premium and cloned voices (here: 4 voices).
3. Importing by web link, Google Drive, Kindle and the browser extension (here: files, folders, paste).
4. Downloading audio and listening offline or on the phone; no sync between devices.
5. Scanning paper with the camera, and the original PDF page view.
