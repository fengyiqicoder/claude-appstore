# DeepL AI Alt: feature map

Target product: DeepL Translator (web translator at deepl.com/translator and the Mac / Windows desktop app), including DeepL Write.

Sources (2026-11-28): deepl.com/en/translator (page structure), deepl.com/en/features and the feature pages for alternatives, glossary, document translation, deepl.com/en/macos-app, and search summaries of DeepL help-centre articles ("Select alternatives", "Use the formality feature", "Use DeepL Write", "Use DeepL shortcuts for desktop apps", "Use the screen capturing feature"). The help centre itself refuses automated reading, so its articles were read only through search results; details that could not be confirmed are marked "(unconfirmed)". DeepL is not in the local Mobbin library. Nothing was downloaded or installed and no account was used.

Decision key: **BUILT** = hand-built UI in the same place as the original. **AI** = done by asking Claude (⌘K), with the operations that make it possible. **NO** = not possible inside an artifact, with the reason.

## Layout map of the original

| Region | DeepL | This app |
|---|---|---|
| Top | Row of mode tabs: "Translate text", "Translate files", then DeepL Write (older layout: third tab; current site also lists "Translate speech", "Use API", "Use in AI apps") | Tabs "Translate text / Translate files / Write" in the same order; History, Saved, Ask Claude and a More menu on the right |
| Card header | Source language dropdown ("Detect language"), swap button, target language dropdown; on the right "Editing tools": Formality, and "Customizations": Glossaries, Style rules, Style profiles | Same order: source, swap, target, then Formality ("Automatic / Formal tone / Informal tone"), Glossary, Style rules |
| Center | Two panes side by side. Left "Source text" with placeholder "Type to translate", clear (×) top right. Right "Translation results", editable | Same. Result pane is editable; click a word for alternatives |
| Under source pane | Listen, (microphone), character counter | Listen, detected language/status, character counter |
| Under result pane | Listen, copy, share, save (bookmark), thumbs up/down | Listen, status, Explain, Save, Share, Copy |
| Below the card | "Alternatives" for short texts; "Dictionary" for a single word | Same two sections, plus the explanation when "Explain" is pressed |
| Side | History and Saved translations open as a side panel | Right-hand drawer: History, Saved, Glossary, Ask Claude |
| Language dropdown | Search field, recently used, grid of all languages | Same |
| Files tab | Drop zone "Drag and drop to translate PDF, Word (.docx), PowerPoint (.pptx)", browse button, target language, download | Same, with more file types |
| Write tab | Two panes: your text, improved text; language; "Styles" (writing styles and tones); "Show changes" toggle; click a word → "Rephrase word" / "Rephrase sentence" | Same |
| Desktop app | Small window on top of other apps after ⌘C C; menu-bar icon; ⌥ shortcuts configurable | Float-on-top window and global shortcut Option+Shift+T |

## Features

Usage rank is an estimate of how often an ordinary user touches the feature.

### Translate text

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Translate as you type | daily | BUILT | Debounced 0.65 s; paste and ⌘↩ translate at once; Stop; nothing is wiped when a run fails |
| Detect language | daily | BUILT | Instant local guess, then Claude's own detection; label shows "English (detected)" |
| Source / target language dropdown with search and recently used | daily | BUILT | 38 target languages incl. English US/UK, Portuguese BR/PT, Chinese simplified/traditional. DeepL lists 100+; others via Ask Claude |
| Target flips when source = target | daily | BUILT | As the original: typing German with German as target switches the target to the previous language |
| Swap languages (and texts) | daily | BUILT | Undoable |
| Copy translation | daily | BUILT | Button and ⌘⇧C |
| Click a word → alternatives, rest of sentence adapts | daily | BUILT | Dropdown at the word; arrows + Enter; one undo step |
| "Always translate X as Y" after picking an alternative | weekly | BUILT | Offer in the toast adds a glossary entry |
| Sentence alternatives under a short translation | weekly | BUILT | "Alternatives" section, click to use |
| Dictionary for a single word / short phrase | weekly | BUILT | Part of speech, translations, example pairs |
| Edit the translation by hand | weekly | BUILT | Result pane is editable |
| Formality: Automatic / Formal / Informal | weekly | BUILT | Works for every target language (DeepL: Pro, some languages) |
| Glossary applied to translations | weekly | BUILT | Active glossaries for the language pair; status shows how many terms were applied |
| Glossary management: create, rename, language pair, add / edit / delete entries, search, activate | weekly | BUILT | Several glossaries, no entry limit (DeepL free: 1 glossary, 10 entries) |
| Glossary import from CSV / TSV, export to CSV | rarely | BUILT | Tier A migration. 2 columns (source, target); DeepL's 4-column export (source, target, source lang, target lang) sets the pair |
| Style rules (standing instructions) | weekly | BUILT | Free-text rules applied to every translation (DeepL: Pro "Style rules") |
| Listen to source / translation | weekly | BUILT | Platform text-to-speech; browser speech as fallback |
| Character counter | daily | BUILT | 100,000 characters per text (DeepL free: 1,500–5,000). Longer texts are translated in parts; over the limit a notice says so |
| Clear text (×) | daily | BUILT | Undoable |
| History | weekly | BUILT | 300 newest, search, reopen, delete, clear with undo. Stored on this computer only |
| Saved translations | weekly | BUILT | Bookmark under the result; list, search, reopen, delete, export CSV |
| Share | rarely | BUILT (reduced) | Copy source + translation, save as .txt. No share link: an artifact has no public URL per translation |
| Explain the translation word by word | weekly | BUILT | Not in DeepL; kept from the earlier version of this app |
| Translation model choice (classic / next-gen) | rarely | BUILT | More menu: Fast / Thorough |
| Translate into a language DeepL does not list | rarely | AI | `set_translation` (Claude writes it) |
| Keep product names / code / placeholders untranslated | weekly | AI | `set_translation`, or `set_style_rules` to make it permanent |
| Rewrite the translation in a register (legal notice, marketing, plain language) | weekly | AI | `set_translation`, `retranslate {instructions}` |
| Shorten / expand / summarise the translation | weekly | AI | `set_translation` |
| Explain why a word was chosen, compare two options | weekly | AI | Answer in chat; reads `selected_text` |
| Bulk glossary edits ("never translate these 12 names") | rarely | AI | `add_glossary_entries`, `remove_glossary_entries` |
| Custom instructions for one run ("address the reader as du") | weekly | AI | `retranslate {instructions}`, `set_formality` |
| Find and replace in the translation | rarely | AI | `replace_in_translation` |
| Style profiles (several named rule sets) | rarely | AI | One rule set is built; switching sets: `set_style_rules` |
| Thumbs up / down feedback to DeepL | rarely | NO | Goes to DeepL's servers |
| Voice input (microphone) | weekly | NO | Speech recognition is not available to artifacts |
| Translate speech / DeepL Voice (meetings, conversations) | rarely | NO | Needs live audio capture |
| Image / photo translation | weekly | NO (here) | Not built; the store's Image to Text app reads images |
| Share link to a translation | rarely | NO | No per-translation URL |
| Glossary generator from translation memories (.tmx), shared team glossaries, merging and priority | rarely | NO | Team / server features. CSV import covers the personal case |
| Account, team administration, SSO, usage limits | rarely | NO | No account: runs on the person's Claude plan |
| API, CAT-tool plug-ins, browser extension, Word / Outlook / Google add-ins | weekly | NO | Outside the app window |

### Translate files

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Drop or browse a file, pick target language, translate, download | weekly | BUILT | Progress, Stop, Resume; finished parts are kept |
| Word .docx | weekly | BUILT | Same .docx back. Kept: page layout, styles, tables, images, headers, footers, footnotes, comments, hyperlinks, bold/italic and other run formatting. Not kept exactly: where a formatted phrase could not be matched in the translation the paragraph takes its first run's formatting; text may reflow because lengths change; tracked deletions are left untranslated |
| PowerPoint .pptx | weekly | BUILT | Same .pptx back. Kept: slides, layouts, images, shapes, text formatting, speaker notes, SmartArt text. Not kept: text is not re-fitted, so longer translations can overflow a box; text inside charts and embedded objects is not translated |
| Excel .xlsx | rarely | BUILT | Same .xlsx back. Kept: all sheets, formulas, numbers, formats. Text cells (shared and inline strings) are translated. Not translated: sheet names, text produced by formulas, charts, comments |
| PDF with a text layer | weekly | BUILT (reduced) | Comes back as an editable .docx: same page count, headings (by font size) and paragraphs. Not kept: original layout, columns, fonts, images, tables as tables. First 300 pages |
| Scanned PDF, images (OCR) | rarely | NO | No OCR here; the app says so when a PDF has no text |
| .txt | weekly | BUILT | Same .txt back, paragraph breaks kept |
| .md Markdown | rarely | BUILT | Same .md back; headings, lists, links, tables kept; fenced code blocks left untouched |
| .srt / .vtt subtitles | rarely | BUILT | Cue numbers and timings kept exactly; the translated file is saved inside a .zip because the platform cannot save .srt / .vtt directly |
| Formality, glossary, style rules applied to files | weekly | BUILT | Same settings as for text |
| .html, .xlf / XLIFF, .xml, .json, .idml, .odt, .rtf, .po/.strings | rarely | NO (not built) | Paste the content on the text tab, or ask Claude there; structured-format safety was not built |
| Edit the file translation side by side | rarely | NO (not built) | DeepL Pro feature; download and edit in the document's own app |
| Files over 60 MB, password-protected files | rarely | NO | Read in the page's memory; encryption is not handled |

### Write (DeepL Write)

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Improve text as you type (grammar, spelling, punctuation, phrasing) | daily | BUILT | Two panes, debounced, Stop |
| Language: detect or pick | daily | BUILT | Any language Claude writes |
| Styles: Simple, Business, Academic, Casual | weekly | BUILT | "Styles" dropdown |
| Tones: Enthusiastic, Friendly, Confident, Diplomatic | weekly | BUILT | Same dropdown; one style or tone at a time |
| Corrections only | weekly | BUILT | Toggle |
| Show changes | daily | BUILT | Insertions highlighted green, removals struck through; change count |
| Click a word → "Rephrase word" / "Rephrase sentence" | daily | BUILT | Same dropdown as the original |
| Edit the improved text by hand, copy, listen | daily | BUILT | Plus "Use this text" to move the result to the left pane |
| Rewrite for an audience, as an e-mail, shorter / longer, different person | weekly | AI | `set_improved_text`, `improve {instructions}`, `set_write_style` |
| Explain the changes | weekly | AI | Answer in chat from the two texts |
| Write in Word / Outlook / Gmail, browser extension | weekly | NO | Outside the app window |

### Desktop app

| Feature | Use | Decision | Notes |
|---|---|---|---|
| Small window that floats on top of other apps | daily | BUILT | More → "Float on top" (needs the overlay permission) |
| Global shortcut to bring the translator up | daily | BUILT (different key) | Option+Shift+T, then paste; the window opens with the source field selected |
| ⌘C C: translate the selection of any app | daily | NO | An artifact cannot watch the clipboard or other apps' selections; paste (⌘V) translates immediately instead |
| Insert the translation back into the other app | weekly | NO | No access to other apps; Copy, then paste |
| Translate where you write (⌘⇧C C), quick-action icon | weekly | NO | Same reason |
| Screen capture translation (⇧⌘2) | rarely | NO | No screen capture or OCR |
| Menu-bar icon, launch at login, per-app block list | rarely | NO | Not offered to artifacts without extra permissions |

## Counts

BUILT 43 · AI 11 · NO 18.

## What a long-time DeepL user will still miss

1. ⌘C C from any app and "Insert" back into it. Here: Option+Shift+T, ⌘V, Copy.
2. PDFs that come back as PDFs with the original layout (here: an editable .docx with the text structure).
3. Voice input, speech translation and image / screenshot translation.
4. The integrations: browser extension, Word / Outlook / Google Workspace add-ins, API.
5. Per-word hover highlighting between source and translation, and side-by-side editing of translated files.

## Ask Claude (⌘K)

Right-hand panel. Tools given to Claude: `read_panes` (state of both tabs, languages, formality, style rules, glossaries, selected text) and `apply_changes` (a batch of typed operations: `set_translation`, `replace_in_translation`, `retranslate`, `set_source`, `set_languages`, `set_formality`, `set_style_rules`, `add_glossary_entries`, `remove_glossary_entries`, `save_translation`, `switch_tab`, `set_write_text`, `set_improved_text`, `replace_in_improved_text`, `set_write_style`, `improve`). Each request is one undo step; the "What changed" list is computed by comparing the panes before and after, not taken from Claude's words. Where page tools are unavailable the same operations come back as JSON in one round. The input doubles as a command palette: built commands that match what is typed are listed first, the last row is always "Ask Claude to: …".
