# Anki AI Alt: feature map against Anki desktop

Source: the official Anki manual (docs.ankiweb.net: getting-started, studying, editing, templates, browsing, searching, filtered-decks, deck-options, stats, importing, exporting, preferences, leeches, media, math, syncing, backups), read 2026-11-28. Anki is not in the local Mobbin library. Anki was not installed; nothing here was checked against the running app. Shortcut lists and the exact main-window order come partly from general knowledge of Anki because the manual states only about twenty shortcuts.

Decision per feature: **BUILT** = hand-built UI in the same place with the same name; **AI** = done by asking Claude (panel on the right, ⌘K), with the `apply` operations named; **NO** = not possible or not done, with the reason. Usage is a best estimate: daily / weekly / rarely.

## Layout map

| Anki desktop | Here |
|---|---|
| Top toolbar: Decks · Add · Browse · Stats · Sync | Same five, same order. Sync is greyed out and explains why. Right side: Undo, Redo, Ask Claude, ☰ menu (File / Tools / Help items in one list) |
| Menu bar File, Edit, View, Tools, Help | ☰ menu: Import, Export, Bring your Anki data, Backup and restore, Study Deck, Create Filtered Deck, Check Database, Check Media, Empty Cards, Manage Note Types, Preferences, Practice, Keyboard shortcuts, Command search |
| Decks screen: table Deck / New / Learn / Due, gear per deck, ± for subdecks, "Studied N cards in M today", buttons Get Shared / Create Deck / Import File | Same table, gear menu (Rename, Options, Export, Add Subdeck, Browse, Statistics, Delete), same studied line, Create Deck / Import File. No Get Shared. Extra: "Generate deck with Claude" |
| Deck overview: name, New / Learning / To Review, Study Now, bottom buttons Options / Custom Study / Unbury / Description | Same. Extra bottom button "Practice" (the old Flashcards / Learn / Test / Match modes) |
| Study screen: card in the centre; bottom bar Edit (left), counts + Show Answer (centre), More (right); after the answer Again / Hard / Good / Easy with the next interval above each | Same. Extra: a small Claude button top right (Explain, Mnemonic, Improve) |
| Add window: Type and Deck buttons on top, format toolbar, fields, Tags, bottom History / Close / Add | Same, as a page instead of a window. Extra: "Claude ▾" at the right of the toolbar |
| Browser window: sidebar (Saved Searches, Today, Flags, Card State, Decks, Note Types, Tags), search box, Cards/Notes switch, table, editor below; menus Edit / Notes / Cards / Go | Same regions and menus, as a page |
| Stats window: deck / collection switch, period, graphs | Same graphs on one page, deck picker and 1 month / 3 months / 1 year |
| No built-in assistant | Ask Claude panel docked right, ⌘K |

## Counts

By table row (a row often groups several related commands): BUILT 78 · AI 5 · NO 21 · changed 1. The AI rows are served by 21 `apply` operations plus `search_cards`, `get_notes`, `collection_stats` and `show`; 16 long-tail requests were tested with a stubbed model.

## Decks screen and overview

| Feature | Usage | Decision |
|---|---|---|
| Deck list with New / Learn / Due counts | daily | BUILT |
| Nested decks with `::`, expand and collapse | daily | BUILT |
| Click a deck to open its overview; Study Now | daily | BUILT |
| "Studied N cards in M today" line | daily | BUILT |
| Create Deck, Add Subdeck | weekly | BUILT |
| Gear: Rename, Options, Export, Delete | weekly | BUILT |
| Study Deck quick switcher (`/`) | weekly | BUILT |
| Overview counts; Congratulations screen with limit and buried notes | daily | BUILT |
| Unbury; deck Description | rarely | BUILT |
| Drag a deck onto another to nest it | rarely | NO: use Rename with `::` (same result), or ask Claude (`rename_deck`) |
| Get Shared (AnkiWeb shared decks) | rarely | NO: needs AnkiWeb. Download the .apkg in a browser and import it |
| Default deck hidden when empty | rarely | NO: not done |
| Merge, reparent or mass-rename decks | rarely | AI: `rename_deck`, `move`, `delete_deck`, `create_deck` |

## Studying

| Feature | Usage | Decision |
|---|---|---|
| Show Answer (Space / Enter), Again / Hard / Good / Easy (1-4), Space = Good | daily | BUILT |
| Next interval above each answer button | daily | BUILT |
| Remaining counts New + Learn + Due with the current one underlined | daily | BUILT |
| FSRS scheduling, desired retention, maximum interval | daily | BUILT (ts-fsrs; default parameters) |
| Learning cards come back within the session; day rollover hour | daily | BUILT |
| Undo last answer (⌘Z / Z) | daily | BUILT |
| Edit current note (E) and return | weekly | BUILT |
| More: Flag (⌘1-7), Bury Card (-), Bury Note (=), Forget, Set Due Date, Suspend Card (@), Suspend Note (!), Mark Note (*), Card Info (I), Replay Audio (R / F5), Options (O), Delete Note | weekly | BUILT |
| Bury siblings until the next day | daily | BUILT (one switch for new and review) |
| Type in the answer with red / green comparison | weekly | BUILT |
| Audio autoplay and replay | daily | BUILT (images and audio from the media folder) |
| Leech: tag after repeated lapses | weekly | BUILT (tags `leech` at 8 lapses, then every 4; no auto-suspend) |
| Card Info with review log | weekly | BUILT |
| Imported card templates and styling | daily | BUILT (templates, conditionals, `{{FrontSide}}`, `cloze:`, `type:`, `text:`, `furigana:`; CSS kept inside the card) |
| Learning steps as separate settings, easy bonus, interval modifier | rarely | NO: FSRS decides short-term steps; no SM-2 knobs |
| Auto advance, answer timer, time-box | rarely | NO: not done |
| Record and replay own voice | rarely | NO: no microphone capability |
| MathJax / LaTeX rendering | weekly | NO: `\( \)` shows as text. Kept on export |
| JavaScript in card templates | rarely | NO: removed for safety (kept in the template for export) |
| Explain this card, mnemonic | weekly | BUILT (Claude button, X) |

## Add and edit

| Feature | Usage | Decision |
|---|---|---|
| Add screen with Type and Deck pickers (⌘N, ⌘D), fields, Tags, Add (⌘↩), stays open | daily | BUILT |
| Note types Basic, Basic (and reversed card), Basic (optional reversed card), Basic (type in the answer), Cloze, Image Occlusion | daily | BUILT |
| Cloze deletion ⌘⇧C (new number), ⌘⇧⌥C (same number), hints `::hint` | daily | BUILT |
| Bold, italic, underline, superscript, subscript, lists, remove formatting | weekly | BUILT |
| Attach picture or audio (F3), paste and drop images | weekly | BUILT |
| Duplicate check on the first field with Show Duplicates | weekly | BUILT |
| Tags field with completion; hierarchical tags `a::b` | daily | BUILT |
| History of recently added notes | rarely | BUILT |
| Image occlusion editor (rectangles, Hide All / Hide One) | weekly | BUILT (rectangles only) |
| Sticky fields, per-field font, right-to-left fields, HTML editor (⌘⇧X), text colour, highlight, alignment, MathJax buttons | rarely | NO: not done. HTML pasted or imported is kept |
| Generate cards from notes, PDF, Word or photo | weekly | BUILT (Add → Claude ▾) |
| Cloze suggestions from a paragraph; improve note; fill empty fields; add mnemonic | weekly | BUILT (Add and Browse → Claude ▾, reviewed before applying) |
| Generate a deck on a topic | weekly | BUILT (Decks screen) |

## Note types

| Feature | Usage | Decision |
|---|---|---|
| Manage Note Types: Add (clone), Rename, Delete | rarely | BUILT |
| Fields: add, delete, rename, reorder | rarely | BUILT (custom note types; the six standard ones are fixed, clone to change) |
| Cards: front template, back template, styling, add / remove card type, live preview | rarely | BUILT (custom note types) |
| Change Note Type with field mapping | rarely | BUILT |
| Field options (sort field, description, plain text), card-type deck override, browser appearance, template errors report | rarely | NO: not done |
| Empty Cards | rarely | BUILT |

## Browser

| Feature | Usage | Decision |
|---|---|---|
| Card list with selection (click, shift, ⌘, arrows, Home / End, ⌘A), virtual scrolling | daily | BUILT |
| Cards / Notes switch (⌘⌥T) | weekly | BUILT |
| Columns: Sort Field, Card, Due, Deck, Note, Tags, Interval, Difficulty, Reviews, Lapses, Created, Modified, Question, Answer; click to sort; right-click to choose | weekly | BUILT (no drag to reorder or resize) |
| Row colours for flags, suspended, marked | weekly | BUILT |
| Edit the selected note below the list, saved when you leave a field | daily | BUILT |
| Sidebar: Saved Searches, Today, Flags, Card State, Decks, Note Types, Tags; ⌘-click = and, shift-click = or, alt-click = not; filter box; rename / delete tag | daily | BUILT (no drag and drop of tags or decks) |
| Notes: Add, Create Copy, Add Tags, Remove Tags, Toggle Mark, Change Note Type, Find Duplicates (with Tag Duplicates), Find and Replace (field, regex, match case, selected only), Export Notes, Delete | weekly | BUILT |
| Cards: Change Deck, Set Due Date (n or n-m), Forget, Reposition, Toggle Suspend, Flag, Info | weekly | BUILT |
| Edit: Undo, Redo, Select All, Select Notes, Invert Selection, Create Filtered Deck | weekly | BUILT |
| Go: Search, Note, Card List, Sidebar, Previous / Next / First / Last | weekly | BUILT |
| Preview with front / back and next / previous | weekly | BUILT |
| Clear Unused Tags | rarely | NO: not needed, the tag list is always derived from the notes |
| Grade Now, Restore to Default (per-card FSRS data) | rarely | NO: not done |
| Bulk rewrite, retag by rule, move by rule, reschedule by rule, "fix typos in what I added today" | weekly | AI: `set_field`, `find_replace`, `add_tags`, `remove_tags`, `rename_tag`, `move`, `set_due`, `forget`, `suspend`, `unsuspend`, `bury`, `unbury`, `flag`, `reposition`, `change_note_type`, `delete_notes`, `add_notes` |
| Improve many selected notes at once | weekly | BUILT (Notes → Improve with Claude, tick the changes you want) |

## Searching

| Feature | Usage | Decision |
|---|---|---|
| Words (and), `"phrase"`, `or`, `-`, parentheses, `*` and `_` wildcards | daily | BUILT |
| `deck:` (with children, `deck:current`, wildcards), `tag:` (`tag:none`, children), `note:`, `card:` (name or number) | daily | BUILT |
| `is:new / learn / review / due / suspended / buried`, `flag:n` | daily | BUILT |
| `added:n`, `edited:n`, `rated:n[:ease]`, `introduced:n` | weekly | BUILT |
| `prop:ivl / due / reps / lapses / ease / d / s / r / pos` with `= != < > <= >=` | weekly | BUILT |
| `field:value` (whole field, wildcards), `re:`, `w:`, `nc:`, `nid:`, `cid:`, `mid:`, `did:` | weekly | BUILT |
| `dupe:`, `has-cd:`, `prop:cdn`, `preset:`, `resched:`, `is:due` for filtered decks, `sm:` / `sr:` similarity | rarely | NO: returns no cards |
| "Which cards do I forget most", questions in plain words | weekly | AI: `search_cards`, `collection_stats`, `show` |

## Filtered decks and custom study

| Feature | Usage | Decision |
|---|---|---|
| Custom Study: increase today's new limit, increase today's review limit, review forgotten cards, review ahead, preview new cards, study by state / tag / search | weekly | BUILT (as a one-off session) |
| Reschedule on / off for the session | weekly | BUILT |
| Filtered decks as lasting decks with Rebuild / Empty, two filters, card order options, custom steps | rarely | NO: sessions are one-off; the same search can be saved in the Browser |

## Deck options

| Feature | Usage | Decision |
|---|---|---|
| New cards/day, Maximum reviews/day (per deck, children included) | weekly | BUILT |
| New card order sequential / random | rarely | BUILT |
| Bury siblings | rarely | BUILT |
| FSRS desired retention, maximum interval | rarely | BUILT (one setting for all decks) |
| Restore Defaults | rarely | BUILT |
| Presets shared between decks, per-preset FSRS parameters and optimisation, learning / relearning steps, graduating intervals, leech threshold and action, display order details, timers, auto advance, audio options, easy days, custom scheduling | rarely | NO: not done |
| Set limits on several decks at once | rarely | AI: `deck_options` |

## Statistics

| Feature | Usage | Decision |
|---|---|---|
| Today summary; Future Due; Calendar heat map; Reviews; Card Counts; Review Time; Review Intervals; Card Difficulty; Card Retrievability; Hourly Breakdown; Answer Buttons; Added | weekly | BUILT |
| Deck or whole collection; 1 month / 3 months / 1 year | weekly | BUILT |
| Card Stability graph, True Retention table, search-filtered stats, Save PDF | rarely | NO: not done |
| "How am I doing in deck X this month" | weekly | AI: `collection_stats` |

## Import, export, files

| Feature | Usage | Decision |
|---|---|---|
| Import .apkg and .colpkg (legacy format and the current zstd `collection.anki21b` format both tested; the 21b sample is built to Anki's documented package layout, not exported from Anki itself): decks, notes, note types with templates and CSS, tags, flags, suspended, images, audio, schedule, review history | first day | BUILT |
| Update notes that are already here (same note id), no duplicates on re-import | weekly | BUILT |
| Import text / CSV with separator, HTML, `#notetype`, `#deck`, `#tags` headers, preview | weekly | BUILT (always adds; does not update on first-field match) |
| Export Anki Deck Package / Collection Package with scheduling and media | weekly | BUILT (saved as `.apkg.zip`; remove `.zip` before importing into Anki) |
| Export Notes in Plain Text, Cards in Plain Text, CSV | weekly | BUILT |
| Backup and restore (JSON), automatic backup reminders | weekly | BUILT (manual download; no timed backups) |
| Check Database, Check Media (missing / unused, delete unused, tag missing) | rarely | BUILT |
| Sync with AnkiWeb, media sync | daily | NO: an artifact cannot reach AnkiWeb |
| Add-ons | weekly | NO: no plug-in host |
| Profiles | rarely | NO: one collection per installed app |
| LaTeX image generation, text to speech tags | rarely | NO: not done |

## Preferences and shortcuts

| Feature | Usage | Decision |
|---|---|---|
| Theme, next day starts at, show next review time, show remaining count, autoplay audio | rarely | BUILT |
| Main window D A B T / F, study keys, editor keys, browser keys | daily | BUILT (see the in-app list, `?`) |
| Toggle Mark in the Browser is ⌘K in Anki | rarely | Changed: ⌘⇧K here, because ⌘K opens Claude |
| Command search (F1 or ⌘⇧P) that falls through to "Ask Claude to: …" | weekly | BUILT (not in Anki) |
| Language, video driver, user interface size, distractions, date format, paste options | rarely | NO: not done |

## What a long-time user will still miss

1. Sync with AnkiWeb and phones.
2. Add-ons.
3. MathJax / LaTeX and scripts inside card templates.
4. Lasting filtered decks and option presets with learning steps.
5. Exported files need the `.zip` ending removed by hand.
