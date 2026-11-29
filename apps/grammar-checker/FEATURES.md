# Grammarly AI Alt: feature map

Target: the Grammarly editor (web and desktop). Researched 2026-11-28 from the local Mobbin library,
`web/0094_grammarly-web-*` (229 screens, 64 flows): flow names read in full, 25 screens viewed (documents home,
editor, suggestion card, goals, performance, generative AI tab, AI text and plagiarism tab, formatting bar,
counter menu, left menu, editor settings, dictionary and style rules pages). The earlier free-tier audit
(`FREE_AUDIT.md`) covers Grammarly Free, QuillBot Free and LanguageTool Free feature by feature.

Decision key: **BUILT** = hand-built UI in the same place, with the same name and shortcut where Grammarly has one.
**AI** = done by asking Claude (⌘K); the tool operations that make it possible are named.
**NO** = not possible in an artifact, or not built, with the reason.

Ask Claude tools: `read_document`, `find_text`, `apply_edits` (ops: `replace_text`, `set_line`, `insert_lines`,
`delete_lines`, `move_lines`, `replace_selection`, `insert_at_cursor`, `set_document`, `set_title`, `transform`),
`suggestions` (list / accept / dismiss), `update_settings` (goals, language, dictionary, style rules, snippets).

## Layout map

| Region | Grammarly | This app |
|---|---|---|
| Launch view | Documents home: left nav (Documents, Version history, Trash, Account, Apps, Get Pro, Support, Sign out), "Documents" heading, Upload file, New document, search, cards grouped by day; each card has date, title, three lines of text, suggestion count, download, delete | Same view on launch: left nav (Documents, Trash, Dictionary and style, Use in any app, Editor settings, Keyboard shortcuts), same heading, buttons, search, day groups and cards |
| Top left of editor | Home/menu button opening the left menu: My Grammarly; DOCUMENT (New document, Upload file, Download as .docx, Print, Version history); EDIT (Undo, Redo, Cut, Copy, Paste, Select all); Editor settings; ACCOUNT (Language preference, Subscription, Sign out); Support | Menu button, same order: My documents; DOCUMENT (New document, Upload file, Download as .docx / .md / .txt, Performance report, sample text); EDIT (Undo, Redo, Select all, Copy all text); Editor settings; Dictionary and style guide; Goals; Bring your Grammarly data; Quick fix; Use in any app; Keyboard shortcuts |
| Top bar | Document title, "Saved", Goals, "N Overall score", hide-assistant chevron | Same, plus an Ask Claude button (⌘K) |
| Centre | Editor column with coloured underlines | Same |
| Right panel | Three tabs: Review suggestions · Write with generative AI · Check for AI text & plagiarism | Three tabs: Review suggestions · Write with generative AI · Check for AI text & citations |
| Review tab | "Review suggestions N", five bars (Correctness, Clarity, Engagement, Delivery, Style guide), collapsed cards that open to "Category · Title", the change in context, Accept, Dismiss, more | Same grouping and card anatomy; a bar acts as a filter; Accept all for the visible kind; tone detector box |
| Generative AI tab | Prompt list (Rewrite, Evaluate, Ideate, Write) and a "Tell us to…" box at the bottom; answers as a thread; voice settings | Ask Claude: same prompt groups, "Tell Claude to…" box at the bottom, thread with a change card (summary, Revert, Show changes). Sub-tabs Rewrite (one-click rewrites, 9 paraphrase options, 3 versions) and Compose (ideas, summarize, translate, reply to a message, compose from a prompt) |
| Third tab | Plagiarism and AI text check, citation style picker, copy reference | AI text check, a plain note on why plagiarism isn't possible, citations (APA, MLA, Chicago, Harvard) |
| Bottom of editor | Formatting bar (B, I, U, H1, H2, link, numbered, bulleted, clear) and word counter with a menu (words, characters, reading time, speaking time, readability score) | Formatting bar (B, I, H1, H2, link, numbered, bulleted, clear) writing Markdown markers, check status, language, dictate, read aloud, Check now, counter with the same menu |
| Dialogs | Set goals (Domain, Intent, Audience, Formality), Performance, Editor settings (four switches) | Same dialogs and the same four switches, plus the existing checking options |

## Features

Usage: D = daily, W = weekly, R = rarely.

### Documents
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Documents home with cards | D | BUILT | Launch view, ⌘⇧D |
| New document | D | BUILT | ⌥⌘N, button on home, menu |
| Open a document from its card | D | BUILT | |
| Search documents | W | BUILT | Title and body |
| Rename a document | W | BUILT | Title in the top bar; AI: `set_title` |
| Autosave with "Saved" label | D | BUILT | Local storage, per computer |
| Upload file (.docx, .odt, .rtf, .txt) | W | BUILT | Also .md and .html; drag and drop |
| Download as .docx | W | BUILT | ⌘S, menu, card button |
| Download as .md / .txt | R | BUILT | Menu |
| Delete a document to Trash | W | BUILT | Card button, Undo in the toast |
| Trash: restore, delete forever, empty | R | BUILT | Asks before deleting forever |
| Version history | R | NO | Not built: storage budget of the artifact; every Ask Claude change can be reverted and ⌘Z works |
| Print | R | NO | `window.print()` is blocked in artifacts; download .docx or the PDF report |
| Sync across devices, account, sign in/out | D | NO | No server; documents stay on this computer |
| Share / invite / team | R | NO | No server |

### Checking and suggestions
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Live underlines as you type | D | BUILT | Claude check per changed paragraph, instant offline rules |
| Correctness, Clarity, Engagement, Delivery | D | BUILT | Four colours, same names |
| Style guide category | W | BUILT | Fifth bar; rules from the style guide |
| Click an underline to open its card | D | BUILT | Popover in narrow windows |
| Card: explanation, change in context | D | BUILT | |
| Accept / Dismiss | D | BUILT | Buttons, ⌥↵ / ⌥⇧↵, Enter / Delete on a card |
| Next / previous suggestion | D | BUILT | F8 / ⇧F8 |
| Accept all of a kind | W | BUILT | Filter by bar, then Accept all; AI: `suggestions accept` |
| Dismiss all of a kind | R | AI | `suggestions dismiss` with a category |
| Ignore all (same text everywhere) | W | BUILT | |
| Add to dictionary from a spelling card | W | BUILT | |
| Overall score | D | BUILT | Top bar ring |
| Tone detector | D | BUILT | "Tone detected" box in Review, Adjust tone |
| Synonyms on double-click | W | BUILT | |
| Full-sentence rewrites | W | BUILT | Clarity cards and the Rewrite sub-tab |
| Set goals (Domain, Intent, Audience, Formality) | W | BUILT | Same dialog; AI: `update_settings goals` |
| Language and dialect | W | BUILT | 45 choices; AI: `update_settings language` |
| Check now | W | BUILT | ⌘↵ |
| Report a suggestion / give feedback | R | NO | No server to send it to |
| Suggestion management (switch rule types on and off) | R | AI | "never flag passive voice": `update_settings style_rules_add`, or dismiss a kind with `suggestions` |
| Plagiarism check | W | NO | Needs a web and paper index; no network from an artifact |
| Inline checking inside other apps and websites | D | NO | An artifact can't read other apps' text. Closest: Quick fix window with a global shortcut (⌥⇧G) |

### Performance
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Performance dialog (score, counts, readability, vocabulary) | W | BUILT | ⌘⇧I |
| Download PDF report | R | BUILT | |
| Counter menu (words, characters, reading time, speaking time, readability) | D | BUILT | Bottom right |
| Selection word count | W | BUILT | |
| Analytics over time, weekly stats | R | NO | No account history |

### Editing and formatting
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Undo / redo | D | BUILT | ⌘Z / ⌘⇧Z, menu |
| Bold, italic | W | BUILT | ⌘B / ⌘I; Markdown markers, exported as real bold and italic in .docx |
| Heading 1, Heading 2 | W | BUILT | |
| Numbered and bulleted lists, lists continue on Enter | W | BUILT | |
| Link | R | BUILT | Markdown link |
| Clear formatting | R | BUILT | |
| Underline | R | NO | Plain-text editor; Markdown has no underline |
| Rich text shown as formatted (WYSIWYG) | W | NO | The editor is plain text with Markdown markers so every underline stays exact |
| Find and replace | W | AI | `find_text`, `apply_edits replace_text` (plain or regex, whole word, case) |
| Change case, title-case headings | R | AI | `transform` uppercase / lowercase / title_case / sentence_case |
| Curly or straight quotes | R | AI | `transform` smart_quotes / straight_quotes |
| Clean up spaces and blank lines | R | AI | `transform` collapse_spaces / remove_blank_lines / single_blank_lines |
| Sort, dedupe, number or bullet lines | R | AI | `transform` sort_lines / dedupe_lines / number_lines / bullet_lines |
| Move, delete or insert paragraphs | R | AI | `move_lines`, `delete_lines`, `insert_lines` |
| Reformat dates, numbers, units | R | AI | `replace_text` with regex |
| Strip Markdown | R | AI | `transform` strip_markdown |

### Generative AI
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Prompt list (Improve it, Identify any gaps, ideas, drafts) | W | BUILT | Ask Claude start screen and Compose ideas |
| "Tell us to…" free prompt | W | BUILT | Ask Claude box, ⌘K |
| Compose from a prompt | W | BUILT | Compose sub-tab (review, then insert) or Ask Claude (`insert_at_cursor`, `set_document`) |
| Rewrite: shorten, expand, formal, friendly, confident | W | BUILT | Rewrite sub-tab with diff and Replace; AI: `set_line`, `replace_selection` |
| Paraphrase in 9 ways, 3 versions | W | BUILT | Grammarly-style names: Paraphrase it, Sound fluent, Sound formal, Sound academic, Simplify it, Make it more descriptive, Make it concise, Make it more detailed, Sound more human |
| Reply to a pasted message | W | BUILT | Compose sub-tab; AI: `insert_at_cursor` |
| Summarize | W | BUILT | Compose sub-tab; AI: `insert_lines` |
| Translate | W | BUILT | Compose sub-tab; AI: `set_line`, `set_document` |
| Voice and tone profile | R | BUILT | Voice field in Goals; AI: `update_settings goals.voice` |
| Insert / replace / copy a generated answer | W | BUILT | |
| "Increase the impact of your text" strategic suggestions | R | AI | Ask for ideas, then "apply the second idea": `apply_edits` |
| AI text check | W | BUILT | Third tab; an estimate, stated as such |
| Humanize | R | BUILT | Paraphrase option "Sound more human" |
| Reader reactions, AI grader | R | BUILT | Compose ideas |
| Citation finder | R | BUILT | Compose ideas (no web access; sources must be verified) |
| Citations (APA, MLA, Chicago, Harvard) | W | BUILT | Third tab |
| Monthly prompt allowance display | R | NO | No quota here beyond the person's own Claude usage |

### Customize
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Personal dictionary (add, remove, import, export) | W | BUILT | Settings; AI: `update_settings dictionary_add / dictionary_remove` |
| Style rules (original, replacement, note) | W | BUILT | Settings; AI: `update_settings style_rules_add / style_rules_remove` |
| Paste-in import of a Grammarly dictionary and style rules | once | BUILT | First-launch banner, menu "Bring your Grammarly data…" |
| Snippets | W | BUILT | Trigger + Tab; AI: `update_settings snippets_add` |
| Editor settings: auto-jump to next suggestion | R | BUILT | |
| Editor settings: don't check text inside quotes | R | BUILT | |
| Editor settings: increase text font size | R | BUILT | |
| Editor settings: colorblind mode | R | BUILT | Dashed, dotted, double and wavy underlines |
| Hide assistant | W | BUILT | Chevron in the top bar |
| Brand tones, team style guides, preference sets, groups | R | NO | Team features need a server |
| Custom dictionary per team, collections, logo upload | R | NO | Team features |
| Account, password, email, two-factor, subscription | R | NO | No account |

### Apps
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Desktop app with a floating window | D | BUILT | Install as app; Quick fix floats on top, ⌥⇧G from any app, menu bar item |
| Browser extension, Office and Docs add-ins | D | NO | An artifact can't inject into other apps |
| Mobile keyboard | D | NO | Same reason |
| Dictation, read aloud | W | BUILT | ⌘⇧E, ⌘⇧U (not in Grammarly; kept from the earlier version) |

## Counts

BUILT 64 · AI 11 · NO 16 (91 features listed).

## Ask Claude requests tested with a stubbed `sample` (document checked after each)

1. Replace every "utilize" with "use" (`replace_text`, whole word)
2. Title-case the headings (`find_text`, `transform title_case` on lines)
3. Sort a list alphabetically (`transform sort_lines` on lines)
4. Turn bullets into a numbered list (`transform number_lines`)
5. Add a summary under the title (`read_document`, `insert_lines`)
6. Translate one paragraph (`set_line`)
7. Move a section to the top and delete the sign-off (`delete_lines`, `move_lines`)
8. Straight quotes to curly quotes (`transform smart_quotes`)
9. Clean up double spaces (`transform collapse_spaces`)
10. Reformat dates with a regex (`replace_text` regex with groups)
11. Accept all correctness suggestions (`suggestions list`, `suggestions accept`)
12. Rewrite the selected sentence (`replace_selection`)
13. Reply to a pasted message (`insert_at_cursor`)
14. Draft a thank-you note into an empty document and name it (`set_document`, `set_title`)
15. Change goals, language, dictionary, style rules and snippets in one request (`update_settings`)
16. Dismiss the clarity suggestions (`suggestions dismiss`)
17. Impossible request (fonts and colours): says so, offers the closest thing, changes nothing
18. Claude claims "Done" but every op failed: the page says "No changes were made" and lists what failed
19. A question about the text (`find_text`), nothing changed
20. View without tools: JSON plan fallback with the same ops

## What a long-time Grammarly user will still miss

1. Checking inside other apps and web pages as they type (here: copy, ⌥⇧G, paste, copy back).
2. Plagiarism check.
3. Documents and settings following them across devices (everything is local to one computer).
4. A true rich-text editor: formatting here is Markdown markers in plain text, and there is no underline.
5. Version history, and team features (shared style guides, brand tones, analytics).
