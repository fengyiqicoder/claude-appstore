# QuillBot AI Alt: feature map

Target: QuillBot (quillbot.com web app; the macOS/Windows apps and the extensions wrap the same tools).
Migration tier: A (no data). Nothing to import; the job is same places, same words, same shortcuts.

Sources (2026-11-28, no login, QuillBot not installed): archived copies of quillbot.com/paraphrasing-tool, /hotkeys, /summarize, /ai-content-detector, /ai-humanizer, /citation-generator, /grammar-check and /translate (the live site and the help centre return 403 to automated readers, so the Wayback copies were used; help-centre article bodies could not be read, only their titles: Freeze Words, Compare Modes, Statistics, Tone). QuillBot is not in the local Mobbin library. Anything marked (memory) below comes from general knowledge of the product, not from a page read today.

Decision key
- **BUILT**: hand-built UI, same place and name as QuillBot.
- **AI**: no button; reached by asking Claude (⌘K). The tool operations that make it possible are named.
- **NO**: not possible in an artifact; reason given.

Ask Claude tool operations (see "Ask Claude" at the end): `get_text(part)`, `set_text(part, text)`, `edit_text(part, edits[])`, `set_options({mode, synonyms, freeze, custom, run})`.

## 1. QuillBot's layout map (main window)

| Region | QuillBot | This app |
|---|---|---|
| Top bar | Logo, tool title ("Paraphrasing Tool"), Upgrade to Premium, account | Rail toggle, tool title, New, Upload Doc, Export, My voice, **Ask Claude ⌘K**, More. No account or upgrade (nothing to buy) |
| Left rail | Paraphraser, Grammar Checker, AI Detector, Plagiarism Checker, AI Humanizer, AI Presentation Maker, AI Chat, AI Image Generator, Translate, Summarizer, Citation Generator; apps and help at the bottom | Paraphraser, Grammar Checker, AI Detector, AI Humanizer, Summarizer, Translate, Citation Generator, Co-Writer. Collapses to icons; a scrolling strip on phones |
| Work card, top row | Language picker ("Detect language"), then mode tabs: Standard, Fluency, Humanize, Formal, Academic, then More (Simple, Creative, Expand, Shorten, Custom); Synonyms slider at the right | "Modes:" Standard, Fluency, Humanize, Formal, Academic, Simple, Creative, Expand, Shorten, Custom, My voice; tabs that do not fit go under **More**; Synonyms slider and Freeze Words at the right. Language is detected from the text (spelling variant is in Settings) |
| Work card, left | Input box: "Paste" / sample / upload when empty; bottom: upload, "N words", **Paraphrase** (becomes **Rephrase**) | Same: Try Sample Text, Upload Doc; bottom: delete, AI habits, "N words · N sentences", Paraphrase / Rephrase ⌘↵ |
| Work card, right | Output: changed words in colour, click a word for synonyms, click a sentence to rephrase; bottom: sentence navigator, word count, export, copy; legend: Changed Words, Structural Changes, Longest Unchanged Words | Same, plus version arrows (1 / 3) and Edit, Use as input, Undo / Redo |
| Right icon rail | History, Compare Modes, Statistics, Tone, Settings, Feedback (Hotkeys in the menu) | History, Compare Modes, Statistics, Tone, Settings, Hotkeys |
| Far right | (QuillBot's AI lives in a separate AI Chat tool) | Ask Claude panel, docked right, ⌘K |

Launch view: Paraphraser, Standard mode, empty input with focus (same as QuillBot). The last tool used is reopened on later launches.

## 2. Paraphraser

| Feature | Use | Decision |
|---|---|---|
| Paste / type text, Paraphrase (Cmd+Return) | daily | BUILT |
| Rephrase (run again; new version) | daily | BUILT (each run is kept as a version) |
| Modes: Standard, Fluency, Humanize, Formal, Academic, Simple, Creative, Expand, Shorten | daily | BUILT (all free here; QuillBot charges for all but two) |
| Custom mode (describe the style) | weekly | BUILT |
| Synonyms slider (fewer ↔ more changes) | daily | BUILT (4 steps, ⌥[ ⌥]) |
| Changed Words highlight | daily | BUILT |
| Structural Changes underline | weekly | BUILT (words kept from the original that sit in a new place; a word-order heuristic, not QuillBot's parser) |
| Longest Unchanged Words highlight | weekly | BUILT |
| Click a word → synonyms (thesaurus) | daily | BUILT (also drag across a phrase; 1–9 picks) |
| Click a sentence → rephrase with alternatives | daily | BUILT (⌥ click, or the Rephrase button in the word popover; Shorter / Longer / Formal / Casual / More natural) |
| Sentence navigator, rephrase one sentence (Option+→), undo paraphrase (Option+←), next/previous sentence (Option+↓/↑), copy sentence (Option+C) | weekly | BUILT (hotkeys work when the cursor is not in a text box, so Option+arrow word jumps still work while typing) |
| Copy all (Cmd+C on the result, Copy button) | daily | BUILT |
| Word count, sentence count | daily | BUILT |
| Freeze Words (keep words unchanged) | weekly | BUILT (list, plus select a word in the input → Freeze; frozen words shown in blue; a warning if Claude did not keep one) |
| Upload document (.docx, .txt) | weekly | BUILT (.docx, .txt, .md; drag and drop too) |
| Export (.docx) | weekly | BUILT (.docx, .md, .txt, all versions) |
| History | weekly | BUILT (100 texts, search, delete with undo; on this computer) |
| Compare Modes (several modes side by side) | weekly | BUILT (up to 6 modes at once, "Use this") |
| Statistics (words, sentences, readability, % change) | weekly | BUILT (words, characters, sentences, paragraphs, average sentence length, Flesch reading ease and grade for English, changed / structural / longest unchanged) |
| Tone (how the text sounds) | weekly | BUILT (3–5 tones with shares and one line of advice, from Claude) |
| Settings: Use contractions, Prefer active voice, Paraphrase quotations, English dialect, interface highlights | rarely | BUILT (plus speed, Chinese script, paraphrase on paste) |
| Hotkeys page | rarely | BUILT (QuillBot's list plus this app's) |
| Paste button that reads the clipboard | daily | NO: an artifact cannot read the clipboard on a click. ⌘V anywhere pastes and paraphrases instead |
| Language picker, 20+ languages | weekly | BUILT differently: the language is detected and kept; no picker needed. Dialect and Chinese script are in Settings |
| Paraphrase a selected part only | weekly | AI: `get_text`, `edit_text` ("rewrite only the second paragraph") |
| Divider drag / Auto center (Cmd+\|) | rarely | NO for now: the two panes are fixed at half each |
| Keep all numbers / names exactly, reading level, per-paragraph instructions, tone mixes | long tail | AI: `set_text` (the app counts numbers before and after and shows what is missing) |
| Change settings by asking ("freeze Acme and redo it in Formal") | long tail | AI: `set_options` |
| Feedback / thumbs on a paraphrase | rarely | NO: there is no QuillBot to send feedback to |
| Account, Premium, word limits (125 free words) | — | NO: not needed; no limits other than the person's own Claude plan |
| My voice (write like your own samples) | — | BUILT (kept from the previous version of this app; QuillBot has no equivalent) |

## 3. Grammar Checker

| Feature | Use | Decision |
|---|---|---|
| Paste / type / upload, errors underlined | daily | BUILT (check runs when you press Check grammar or ⌘↵, not while typing: each check is a Claude call) |
| Suggestion cards with the fix and a reason | daily | BUILT (Grammar, Spelling, Punctuation, Word choice, Fluency) |
| Accept one, dismiss one | daily | BUILT (⌘Z undoes) |
| Fix All Errors | daily | BUILT (one undo step) |
| Word count, copy, export | weekly | BUILT |
| Live checking as you type | daily | NO: would call Claude on every pause; a button keeps usage in the person's hands |
| Rewrite / expand / simplify a sentence with AI commands | weekly | AI: `edit_text`, `set_text` |
| Languages and dialects | weekly | BUILT (checked in the text's own language; dialect by asking) |
| Personal dictionary | rarely | AI: say "ignore the name X" → nothing to store; NO persistent dictionary |

## 4. AI Detector

| Feature | Use | Decision |
|---|---|---|
| Paste text, Detect AI, score 0–100% | weekly | BUILT in two honest parts: (1) share of sentences with known AI-writing habits, counted on this computer from 150+ English and Chinese patterns; (2) Claude's estimate with up to four reasons, labelled as an estimate |
| Sentence-level highlights | weekly | BUILT (every habit highlighted in the text and listed by kind) |
| Explainer cards | weekly | BUILT (why each habit reads as AI, one-click Fix, Fix all, Ignore) |
| "Humanize" hand-off | weekly | BUILT (Humanize button sends the text to AI Humanizer and runs it) |
| Check the result as well as the input | weekly | BUILT (Your text / Result switch) |
| A trained detector model with benchmark accuracy | weekly | NO: there is no detector model in an artifact. Claude's estimate is a judgement, said so on screen |
| Downloadable / shareable report | rarely | AI: `get_text` + the reasons can be pasted anywhere; NO report file |
| AI image detector | rarely | NO: different product |

## 5. AI Humanizer

| Feature | Use | Decision |
|---|---|---|
| Paste, Humanize, output on the right | weekly | BUILT (same two panes; uses the Humanize mode) |
| Basic / Advanced | weekly | BUILT (Advanced changes more) |
| History, Statistics, Tone, Settings on the right | weekly | BUILT (shared with the Paraphraser) |
| Word and sentence tools on the output | weekly | BUILT (synonyms, sentence rephrase, undo, versions) |
| Humanize inside ChatGPT / Gemini (extension) | weekly | NO: no browser extension. Global shortcut ⌥⇧R brings the app up from anywhere (installed app) |

## 6. Summarizer

| Feature | Use | Decision |
|---|---|---|
| Modes: Paragraph, Bullet Points, Custom | weekly | BUILT |
| Key Sentences (older mode, still what many people expect) | weekly | BUILT, and it runs on this computer without Claude |
| Summary Length slider (Short ↔ Long) | weekly | BUILT (5 steps; Key Sentences updates as you drag) |
| Word / sentence counts, "N% shorter" | weekly | BUILT |
| Upload, copy, export | weekly | BUILT |
| Paraphrase Summary | weekly | BUILT (moves the summary into the Paraphraser) |
| Keyword chips to steer the summary (memory) | rarely | AI: `set_text` on "output" ("focus the summary on costs") or Custom mode |

## 7. Translate

| Feature | Use | Decision |
|---|---|---|
| Source (Detect language) and target pickers, swap | weekly | BUILT (38 languages and variants) |
| Translate, copy, export | weekly | BUILT (long texts in parts; ⌘↵) |
| Formal / casual tone | rarely | BUILT |
| Paraphrase the translation | rarely | BUILT |
| Synonyms and definitions on a translated word | rarely | AI: `edit_text` ("use a more common word for X"); definitions by asking |
| Romanization (Chinese, Hindi) | rarely | AI: `set_text` on "output" ("add pinyin") |
| Cultural tips | rarely | AI: just ask |

## 8. Citation Generator

| Feature | Use | Decision |
|---|---|---|
| Search by URL / DOI / title and auto-fill from the web | weekly | NO lookup (an artifact cannot fetch pages). BUILT instead: paste a URL, DOI, title or a full reference; Claude fills the form **only from what was pasted**, the form opens marked "check it against the source", and nothing is added until the person saves it |
| Cite manually (form per source type) | weekly | BUILT (website, journal article, book, news article, video, report) |
| Styles: APA, MLA, Chicago, Harvard (QuillBot: 1,000+ styles) | weekly | BUILT for APA 7, MLA 9, Chicago 17 (bibliography + author-date in-text), Harvard; formatted on this computer by fixed rules. Other styles: AI (`get_text` of the list, then ask for "IEEE") gives a chat answer only |
| In-text citation | weekly | BUILT (shown under each entry, copy button) |
| Edit (pencil), delete | weekly | BUILT (delete has undo) |
| Copy one / copy all with italics, export to Word | weekly | BUILT (.docx with hanging indent and italics) |
| List saved automatically | weekly | BUILT (on this computer; two windows merge) |
| Upload PDF and cite it | rarely | NO: no PDF reader here; paste the title page text instead |
| Title capitalisation rules per style | rarely | NO: titles are kept as typed (stated here so nobody assumes otherwise) |
| Multiple lists / projects | rarely | NO: one list |

## 9. Co-Writer (QuillBot Flow)

| Feature | Use | Decision |
|---|---|---|
| A document to write in, with title | weekly | BUILT (one document, saved on this computer) |
| Suggest Text (continue writing) | weekly | BUILT (⌘J, inserts at the cursor, ⌘Z removes) |
| Paraphrase / shorten / expand / fix grammar on a selection | weekly | BUILT |
| Word count, export to Word, copy | weekly | BUILT |
| Research panel (web search), plagiarism, citations side panel | weekly | NO web search or plagiarism (no network). Citations: use the Citation Generator tool |
| Several documents, folders | weekly | NO: one document. A real gap for heavy Flow users |
| Rich text (headings, bold) toolbar | weekly | NO toolbar: plain text with Markdown, which the Word export turns into real headings, lists, bold |
| Outline, templates, "write an intro about X" | long tail | AI: `set_text` / `edit_text` on the document |

## 10. Other QuillBot products

| Feature | Use | Decision |
|---|---|---|
| Plagiarism Checker (scan against the web) | weekly | NO: needs a web index; an artifact has no network. Ask Claude says so and offers paraphrasing or citations instead |
| AI Chat | weekly | AI: the Ask Claude panel answers questions about the text; it is not a general chat |
| AI Image Generator, AI Presentation Maker, PDF tools, image tools | rarely | NO: different products (other apps in this store cover slides, PDF chat, image to text) |
| Chrome / Edge / Safari extensions, Word add-in, mobile keyboards | daily for some | NO: an artifact cannot run inside other apps. Partial stand-in: installed app + global shortcut ⌥⇧R + paste-and-paraphrase |
| Word counter, sentence rewriter, paragraph rewriter landing tools | rarely | BUILT (they are the Paraphraser and Statistics under other names) |
| Teams, admin, billing | rarely | NO: not applicable |

## 11. Shortcuts

| Action | QuillBot (Mac) | Here |
|---|---|---|
| Paraphrase all text | Cmd+Return | ⌘↵ (runs the open tool's main button in every tool) |
| Copy all paraphrased text | Cmd+C | ⌘C with the result focused and nothing selected; ⌘⇧C anywhere |
| Paste | Cmd+V | ⌘V (anywhere: pastes into Your text and paraphrases) |
| Undo | Cmd+Z | ⌘Z / ⌘⇧Z |
| Copy sentence | Option+C | ⌥C |
| Rephrase sentence | Option+→ | ⌥→ |
| Undo paraphrase | Option+← | ⌥← |
| Next / previous sentence | Option+↓ / Option+↑ | ⌥↓ / ⌥↑ |
| Divider auto center | Cmd+\| | not built |
| (Windows) | Ctrl / Alt | Every shortcut takes Ctrl for ⌘; on Windows and Linux every label, tooltip and the Hotkeys list show Ctrl+, Alt+, Shift+ instead of the Mac symbols |
| (added) | | ⌘K Ask Claude and command search; ⌥1–⌥0 modes; ⌥[ ⌥] Synonyms; ⌥M Compare Modes; ⌥N new; ⌘⇧K AI Detector; ⌘⇧H History; ⌘O upload; ⌘S export Word; ⌘J Suggest Text; ? Hotkeys |

## 12. Ask Claude (the other 80%)

Opened with ⌘K or the Ask Claude button, docked on the right. The same box is the command search: typing a built command's name lists it (Enter runs it); anything else is sent to Claude ("Ask Claude to: …").

Document model given to Claude: the open tool's document has an `input` part (what the person typed) and, where there is one, an `output` part (the result they will copy). Claude is told which tool is open, the word counts, the current Paraphraser settings and (for texts up to 12,000 characters) the text itself.

Tools (small and general):
- `get_text(part)` → `{part, words, text}`
- `set_text(part, text)` → replaces the part; returns word counts and `numbers_missing`
- `edit_text(part, edits[{find, replace, all}])` → exact replacements; returns a count per edit (0 = not found)
- `set_options({mode, synonyms, freeze, custom, run})` → Paraphraser settings; `run` presses the open tool's main button and waits

Rules enforced in code, not left to the model:
- One request = one undo step: the panel keeps a snapshot (texts, version list, settings) and "Undo this request" restores it. Result edits also go on the normal undo stack; text-box edits also undo with ⌘Z.
- The summary under each answer is computed by comparing the document before and after: which part changed, word counts, and whether every number that was in the text is still there. If nothing changed it says "Nothing in your text was changed", whatever the model wrote.
- Empty text, unknown parts, identical text and failed applies are rejected with an error the model can read. The citation list is read-only.
- Where the viewer cannot run page tools, the panel falls back to one JSON answer (`{say, part, text}`) and applies it the same way.
- Text from the document is passed as data; Claude's reply and tool text are always shown as text, never as HTML.

Tested requests (stubbed `sample` that calls the real tools; see scratch `t/ask.mjs`): 10-year-old rewrite; keep all numbers and names but shorter (first try drops numbers, tool reports them, second call repairs); each paragraph starts differently; replace a phrase everywhere; pirate tone on the original text; freeze words + Formal + run; translate the result; remove the last sentence; plagiarism check (declined, nothing changed); a false "I fixed it" (contradicted by the summary); empty text and unknown part (rejected); summary into bullets (Summarizer); British spelling (Grammar Checker); add a heading (Co-Writer); sort the bibliography (read-only); translate the translation.

## 13. Counts

91 features listed in sections 2–10: BUILT 60 · AI 12 · NO 19 (counted by the first word of each decision; a few NO rows describe a built stand-in in the same row).

Five things a long-time QuillBot user would still miss:
1. The browser extensions and Word add-in: paraphrasing inside Gmail, Docs or Word without switching windows.
2. Plagiarism Checker against the web.
3. Citation auto-fill from a URL or DOI (here Claude drafts from what you paste and you verify), and the 1,000+ citation styles.
4. Grammar checking as you type (here it runs when you press the button).
5. Multiple Co-Writer documents with a research panel.
