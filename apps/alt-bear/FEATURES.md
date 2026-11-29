# Bear AI Alt — feature map of Bear 2 (Mac)

Sources: Mobbin library `ios/0198_bear-ios` (189 screens, 52 flows, read all flow names; looked at the note list, editor, formatting bar, table editing, wiki-link autocomplete, statistics, typography, export menu, sort menu, sidebar, tag menu, themes and import screens), and bear.app/faq: macOS Keyboard Shortcuts, Web Keyboard Shortcuts, Markdown, Search Your Notes, How tags work, Tables, Lists and Todos, Wiki Links, Table of Contents and Backlinks, Archive, Export Notes, Backup and Restore. Backup format details from the Bear community backup script and Obsidian's Bear importer (info.json keys under `net.shinyfrog.bear`).

Mobbin flow names (what people do in Bear): Home, Welcome note, Creating a new note, Adding a tag, Text formats, Editing text style, Adding a table, Adding a list, Adding a link, Hiding a link preview, Adding a checklist, Attaching an image, Image options, Annotating an image, Cropping an image, Resizing an image, Scanning a document, Adding a sketch, Adding a backlink, Note information, Show stats tag, Note action options, Searching in a note, Toggling history navigation, Editing typography, Exporting a note, Pinning a note, Deleting a note, Setting note password, Unlocking a note, Searching Bear, Sorting notes, Changing preview style, Selecting notes, Navigation sidebar, Trash, Emptying trash, Editing a tag title, Pinning a tag, Customise Bear, Switching app theme, Backing up all notes, Importing notes, Settings, General / Privacy / Advanced settings, Switching app icon, Subscribing to Bear Pro, Subscription detail, Support center, Socials.

## Layout map of Bear 2's main window (and ours)

| Region | Bear 2 | Bear AI Alt |
|---|---|---|
| Left: sidebar | Notes, Untagged, Todo, Today, Locked, Archive, Trash; then tags as a tree with TagCons, pinned tags first; disclosure for nested tags | Same order (Locked omitted, see NO); tag tree with our own line icons, counts, pinned tags first; app menu (File / View / Help) and Settings at the sidebar foot |
| Middle: note list | Search field at top (⇧⌘F), section title, new-note button, sort and preview-style menu; cards with title, 2-line preview, thumbnails, date, pin marker; pinned on top | Same; sort menu = sort by modified / created / title, order, pinned on top, thumbnails, preview lines |
| Right: editor | Live Markdown: markup faded but visible; first line = title; inline `#tags`; `[[wiki links]]`; top-right: format (B I U) panel toggle, ⓘ info (Statistics / Table of contents / Backlinks), ⋯ note menu (export, pin, archive, trash) | Same, plus an "Ask Claude" button (✦) in the editor top bar and a docked Ask Claude panel on the right |
| Panels | Formatting bar floats at the right of the editor; info panel is a popover | Same |
| Window | ^1 editor only, ^2 list + editor, ^3 all three; full screen | Same (Alt+1/2/3 on Windows, as in Bear Web); narrow windows (< 700 px) show one pane at a time like Bear on iPhone |

## Feature list (rank: D = daily, W = weekly, R = rarely)

Decision: **BUILT** = hand-built UI in the same place, name and shortcut as Bear. **AI** = done by Ask Claude through the tools listed (`search_notes`, `read_notes`, `list_tags`, `list_wiki_links`, `apply` with ops: `create_note`, `update_note`, `replace_text`, `insert_text`, `replace_lines`, `add_tags`, `remove_tags`, `rename_tag`, `delete_tag`, `set_todos`, `set_flags`, `duplicate_note`, `merge_notes`, `set_tag`). **NO** = not possible in an artifact, with what replaces it.

### Writing and Markdown
| Feature | Rank | Decision |
|---|---|---|
| Live Markdown editor, markup faded but visible | D | BUILT |
| First line is the title (new notes start with an H1) | D | BUILT |
| Headings H1–H6 (⌘1–⌘6, typing `#`) | D | BUILT |
| Bold ⌘B, italic ⌘I, underline ⌘U (`~u~`), strikethrough ⇧⌘U (`~~s~~`), highlight ⇧⌘M (`==m==`) | D | BUILT |
| Inline code ⌥⌘C, code block ^⌘C with language label | W | BUILT |
| Quote ⇧⌘T | W | BUILT |
| Bulleted ⌘L / numbered ⇧⌘L lists, auto-continue, Return twice ends list, ⇧⏎ ends list, Tab / ⇧Tab nesting | D | BUILT |
| Todos ⌘T, click the box to toggle, toggle with ⌘. | D | BUILT |
| Line separator ⌥⌘S | W | BUILT |
| Links ⌘K (with selection), open link ⇧⌘K | W | BUILT |
| Wiki links `[[Title]]`, `[[Title/Heading]]`, `[[Title\|alias]]`, ⌘D, autocomplete on `[[` | D | BUILT |
| Click a wiki link to open the note; link to a missing note creates it | D | BUILT |
| Renaming a note's title updates wiki links to it | W | BUILT |
| Footnotes ⇧⌘E (`[^1]`) | R | BUILT (insert + styling) |
| Tables ⌥⌘T: grid editing, Tab between cells, add row ^⌘↓, add column ^⌘→, delete row ^⌘⌫, delete column ^⇧⌘⌫, table menu (add/delete/alignment/copy as Markdown, CSV) | W | BUILT |
| Images by paste / drop / insert file ⇧⌘V; shown inline | W | BUILT |
| File attachments (PDF, etc.) shown as file chips, save back to disk | W | BUILT |
| Dates ⇧⌘7 / ⇧⌘8 / ⇧⌘9 / ⇧⌘0 | R | BUILT |
| Move line up/down ⌥⌘↑/↓, shift line right/left ⌥⌘→/← | W | BUILT |
| Undo / redo (⌘Z / ⇧⌘Z), Bear-like granularity | D | BUILT |
| Search in note ⌘F, search and replace ⌥⌘F | W | BUILT |
| Paste rich text as Markdown | W | BUILT (headings, bold, italic, links, lists, code) |
| Zoom ⌘+ / ⌘− / ⌘0 | R | BUILT |
| Callouts, math formulas, Mermaid diagrams | R | NO (rendered as plain Markdown text; source kept intact) |
| Header / list folding ⌘' | R | NO (not built in this version; text is never hidden) |
| Image annotate, crop, resize | R | NO (no image editor; image stays as the original file) |
| Sketch, document scanning, OCR search (`@ocr`) | R | NO (needs camera / pen / on-device OCR; replace: drop an image and ask Claude about it in a later version) |
| Link previews (cards for URLs) | R | NO (artifacts cannot fetch other sites) |
| Typewriter mode | R | NO |
| Read-only mode | R | NO (use Archive to keep a note out of the way) |
| Spell check toggle | R | BUILT (Settings) |

### Organising
| Feature | Rank | Decision |
|---|---|---|
| Tags written inline: `#tag`, `#multi word tag#`, `#nested/tag`, `\#` escape | D | BUILT |
| Tag autocomplete while typing `#` | D | BUILT |
| Sidebar tag tree with counts, expand/collapse nested tags | D | BUILT |
| Rename tag (Edit Tag), which also nests / merges | W | BUILT |
| Delete tag (removes it from all notes, keeps notes) | R | BUILT |
| Pin tag | R | BUILT |
| Tag icons (TagCons): automatic for common names + picker | R | BUILT (our own icon set) |
| Remove tag X from selected notes | R | BUILT (note context menu in a tag) |
| Sections: Notes, Untagged, Todo, Today, Archive, Trash | D | BUILT |
| Pin note ⇧⌘P (pinned on top of the list) | W | BUILT |
| Archive / unarchive (hidden from Notes, tags and search) | W | BUILT |
| Trash, restore ⇧⌘R, delete forever, empty trash ⇧⌘⌫ | W | BUILT |
| Duplicate note | R | BUILT |
| Multi-select notes (⌘-click, ⇧-click, ⌘A) and act on all | W | BUILT |
| New note in the current tag gets that tag | D | BUILT |
| Note history back / forward ⌘[ / ⌘] | W | BUILT |
| Quick Open ⌘O (notes + commands, falls through to Ask Claude) | W | BUILT |
| Tag as workspace | R | NO (select the tag in the sidebar instead) |
| Bulk tag / untag notes by meaning ("tag every recipe") | — | AI: `search_notes`, `read_notes`, `add_tags` |
| Merge two tags (#todo and #to-do) | R | BUILT (rename onto existing) and AI: `rename_tag` |
| Bulk archive / trash / pin by rule ("archive notes not edited since 2022") | — | AI: `search_notes` (`@date(<2022)`), `set_flags` |
| Merge several notes into one | R | AI: `merge_notes` |
| Split a note into several | R | AI: `read_notes`, `create_note`, `replace_lines` |

### Search
| Feature | Rank | Decision |
|---|---|---|
| Search note list ⇧⌘F with words, `"phrases"`, `-word`, `OR` | D | BUILT |
| `#tag`, `!#tag`, `-#tag`, `#*/tag` | W | BUILT |
| `@tagged @untagged @today @ctoday @yesterday @lastXdays @createdXdays @images @files @attachments @task @todo @done @code @title @pinned @untitled @empty @wikilinks @backlinks @date(...) @cdate(...)`, `-@special` | W | BUILT |
| `@locked`, `@readonly`, `@ocr` | R | NO (no locked / read-only notes, no OCR) — accepted and match nothing |
| Search term highlighted in the opened note | D | BUILT |
| Questions across all notes with links to source notes | — | AI: `search_notes`, `read_notes`, answer with `[[links]]` |

### Note information
| Feature | Rank | Decision |
|---|---|---|
| Statistics: words, characters, paragraphs, read time, modified, created (⇧⌘I) | W | BUILT |
| Table of contents, click to jump (⇧⌘A) | W | BUILT |
| Backlinks: linked and unlinked mentions (⇧⌘B) | W | BUILT |
| Copy link to note ⌥⇧⌘L, copy note identifier ⌥⇧⌘I | R | BUILT (copies `[[Title]]` and the id) |

### Look and feel
| Feature | Rank | Decision |
|---|---|---|
| Themes, one for light and one for dark appearance | W | BUILT (our own palettes: Ember, Paper, Charcoal, Midnight, Contrast, Sepia) |
| Typography: font, size, line height, line width, paragraph spacing | R | BUILT |
| Hide sidebar / note list ^1 ^2 ^3, full screen ^⌘F | W | BUILT |
| App icon switching | R | NO (the installed app's icon is set by the store) |

### Import, export, backup
| Feature | Rank | Decision |
|---|---|---|
| Export note: Markdown, TextBundle, HTML, PDF, TXT | W | BUILT |
| Export several / all notes ⇧⌘S (zip of Markdown or TextBundles) | R | BUILT |
| Export RTF, DOCX, JPG, ePub, Bear Note | R | NO (use Markdown, HTML or PDF; Word opens the HTML) |
| Backup all notes (.bear2bk) | R | BUILT (saved as `.bear2bk.zip` because downloads only allow zip; rename to `.bear2bk`) |
| Restore backup | R | BUILT (merges by note id; never deletes your other notes) |
| Import notes ⇧⌘O: .bear2bk, zip, .textbundle, .md/.markdown/.txt, folders, Obsidian vaults | W | BUILT |
| Print ⌘P | R | BUILT in the installed app (system print); in the browser it offers PDF export |

### AI generation (new, Bear 2 has none)
| Feature | Decision |
|---|---|
| Summarize note, continue writing, rewrite / shorter / longer / change tone, fix grammar, translate selection | BUILT: review card with Replace / Insert / Copy / Discard, one undo step |
| Suggest tags and title | BUILT: chips you click to apply |
| Outline from a topic → new note | BUILT (Ask Claude quick action) |
| Turn meeting notes into todos at the top | AI: `read_notes`, `insert_text` |
| Fix broken wiki links | AI: `list_wiki_links`, `replace_text` |
| Clean up formatting, convert list ↔ table, sort lines | AI: `read_notes`, `replace_lines` / `update_note` |

### Not possible here (NO) and what replaces it
| Bear feature | Why | Replacement |
|---|---|---|
| iCloud sync across devices | artifacts have no shared cloud storage | one-click backup file; open the same installed app on this computer |
| Note encryption, Face ID / Touch ID, Locked section, app lock | no access to the keychain or biometrics | keep sensitive notes out, or archive them |
| iPhone, iPad, Apple Watch apps, widgets, Siri, Shortcuts, share extension, web clipper | not part of a web artifact | the page works at phone width (one pane at a time) |
| Bear Pro subscription | — | everything here is free |
| x-callback-url API, CLI | no URL scheme handlers | Ask Claude does the automation |
| Open note in a separate window ⌥⌘N, ⌘\ main window | single window | Focus mode (^1) |

## Counts

Rows above: BUILT 62, AI 9 (each names its tool operations; tag merge is both), NO 17 (11 in the feature tables + 6 platform items). Every AI row was exercised with a stubbed `sample` returning tool calls (15 scenarios).

## The 5 things a long-time Bear user will still miss

1. iCloud sync with the iPhone / iPad apps.
2. Locked (encrypted) notes with Touch ID.
3. Header and list folding, callouts, math and Mermaid rendering.
4. Image editing (crop, annotate, resize) and sketches.
5. RTF / DOCX / ePub export and link-preview cards.
