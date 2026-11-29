# Photomath AI Alt: feature map

Target: **Photomath** (Google), the camera math solver. It is a phone app; this alternative runs on Mac and Windows inside Claude.
Research sources (2026-11-28, no install, no login): photomath.com, the Photomath Help Center on support.google.com/photomath ("Overview of Photomath", "Scan and edit your Math problem", "Use Math keyboard to input a problem", "Photomath Plus features & math areas", "Supported / Unsupported Math Content"), and the App Store listing. Photomath is not in the local Mobbin library.

Decision key: **BUILT** = hand-built UI · **AI** = reachable by asking Claude (tool operations named) · **NO** = not possible in an artifact (reason given).
Usage rank is our estimate for a normal student: daily / weekly / rarely.

## 1. Photomath's layout map (phone) and how this app maps it

| Photomath | Where | This app (desktop) |
|---|---|---|
| Camera viewfinder with a resizable scan frame; round shutter button | Home screen, centre | **Scan** tab, the default screen: paste / drop / choose an image, then a resizable red frame over it and a round shutter button |
| Calculator icon next to the shutter | Home screen, bottom | **Calculator** tab (⌘2) and a Calculator button beside the shutter |
| Calculator screen: expression on top, live result under it, math keyboard at the bottom, chips for key groups, arrow keys and ↵ in the top row, "Show Solution" | Second screen | Same order: typeset input, live `= result`, chips (+ − × ÷ · f(x) log · sin cos · ∫ dx lim · abc), ← → ↵ ⌫, number pad on the right, red **Show solution** |
| Solution screen: the problem with a pen (edit) icon; one card per solving method with the result and a red "Show solving steps" button; graph card | After a scan | Problem card with pen / bookmark / share / more; one card per method with **Solution** and red **Show solving steps**; Graph card |
| Steps screen: steps revealed one after another, each step expandable for "explain" sub-steps | After "Show solving steps" | Steps expand inside the method card: **Next step** (→), **Show all steps**, chevron per step for the why, **Explain more** / **Explain it more simply** |
| Menu → History and Bookmarks (notebook) | Top-left menu | Left sidebar: search, **History** / **Bookmarks** tabs |
| Photomath Plus: animated tutorials, hints, deeper "why" explanations, textbook solutions | Paid | Every step has the why for free; hints = **Hint only**; deeper explanations and everything else = **Ask Claude** panel on the right (⌘K) |
| (none) | | Extra, kept from the earlier version: three-way answer verification, practice problems, mistake notebook with spaced review |

Default view on launch: Scan (Photomath opens on the camera). Text is a third tab for typed word problems, which Photomath only takes through the camera.

## 2. Features

### Capture
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Point the camera at a problem (live viewfinder) | daily | **NO** | The artifact capability list for this account has no camera permission (`getUserMedia` is not granted to artifacts here), so no webcam. Replaced by the three rows below |
| Paste a screenshot (⌘V) | daily | BUILT | Anywhere in the app; switches to Scan |
| Drop an image / choose a file | daily | BUILT | PNG, JPEG, GIF, WebP; up to 4 images per problem |
| Resize the scan frame to one problem | daily | BUILT | Drag corners, drag the frame, draw a new frame, arrow keys (Shift = resize); only the framed part is sent |
| Shutter → solution | daily | BUILT | Round red button, ⌘↩ |
| Handwritten problems | weekly | BUILT | Read by Claude from the image; the reading is shown and can be corrected |
| Word problems from a photo | weekly | BUILT | Same path; Photomath limits these to Plus and English |
| Typed word problems | weekly | BUILT | Text tab with LaTeX symbol palette and live preview (not in Photomath) |
| Scan several problems on one page at once | rarely | AI | Ask Claude: "solve the second one too" → `new_problem` |
| Flash / torch, camera zoom | rarely | NO | No camera |

### Calculator (math keyboard)
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Typeset input as you type (fractions, powers, roots stack) | daily | BUILT | Own structured editor, caret inside every box, click to place the caret |
| Numbers, + − × ÷, =, parentheses | daily | BUILT | Number pad always visible; physical keyboard works (`/` makes a fraction, `^` a power, `*` → ×) |
| Fractions, powers, square and nth roots, absolute value | daily | BUILT | |
| Variables x, y and the whole alphabet, Greek | daily | BUILT | abc chip |
| Inequalities < > ≤ ≥ ≠ | weekly | BUILT | typing `<=` gives ≤ |
| Trig and inverse trig, hyperbolic, degrees | weekly | BUILT | typing `sin` becomes the function |
| log, log with base, ln, e, 10ˣ | weekly | BUILT | |
| Limits, derivatives, integrals (definite and indefinite), sums | weekly | BUILT | |
| Matrices (2×2, 3×3) and determinant | rarely | BUILT | Larger sizes: paste LaTeX, or Text tab |
| Systems of equations with the ↵ new-line key | weekly | BUILT | ↵ key or ⇧↩ |
| Arrow keys to move through the expression | daily | BUILT | ← → keys on screen and on the keyboard, ↑ ↓ between numerator and denominator |
| Live result under the expression for plain arithmetic | daily | BUILT | Computed locally with math.js, never by Claude |
| "Show Solution" | daily | BUILT | Enter |
| Hold a key for alternative functions | weekly | BUILT (differently) | No long-press on a desktop; the alternates are separate keys in the chips |
| Mixed numbers key | rarely | AI | Type `2+1/3`, or ask: "solve 2 1/3 + 1 5/6" → `new_problem` |
| Undo / redo while typing | daily | BUILT | ⌘Z / ⇧⌘Z |
| Paste LaTeX or plain math into the calculator | weekly | BUILT | |

### Solution
| Feature | Use | Decision | Notes |
|---|---|---|---|
| Solution card with the typeset problem and result | daily | BUILT | KaTeX (MathML output, no web fonts) |
| "Show solving steps" | daily | BUILT | |
| Step-by-step, one step at a time | daily | BUILT | Next step / → and ←, Show all steps, Hide steps; each new step slides in |
| Expand a step to see why (Photomath "Explain steps", partly Plus) | daily | BUILT | Chevron on each step; every step has a why |
| Deeper third-level explanation of one step (Plus) | weekly | AI | "Explain more" button or ask → `explain_step` (rewrites the step's explanation, undoable) |
| Multiple solving methods | weekly | BUILT | Other standard methods appear as their own cards; "Show solving steps" solves by that method and compares its answer with the main one |
| A method Photomath does not offer | weekly | AI | "solve it with the quadratic formula instead" → `add_method` (answer cross-checked) |
| Edit the scanned problem (pen icon) | daily | BUILT | Opens in the Calculator when it is pure math, otherwise in Text |
| Interactive graph | weekly | BUILT | Pan, zoom, trace; add your own functions |
| Graph details: roots, y-intercept, minimum / maximum, intersections | weekly | BUILT | Found numerically in the visible window; click one to mark it |
| Graph details: domain, range, asymptotes | rarely | AI | Ask: answered in chat; extra curves via `plot` |
| Animated tutorials with voice-over (Plus, 400+ whiteboard animations) | weekly | NO / AI | No pre-made animation library. Steps animate in one at a time; a spoken or simpler walk-through is `explain_step` |
| Hints instead of the answer (Plus) | weekly | BUILT | "Hint only" on every input screen; Socratic thread, "Am I on track?", "Show full solution" |
| Share a solution | rarely | BUILT | Copy as Markdown, copy the answer, save as .md |
| Textbook solutions (Plus: pick a book, page, problem) | weekly for Plus users | NO | Needs Photomath's licensed textbook database. Scan or type the problem instead |
| Word and geometry "matched solutions" written by teachers (Plus) | weekly | BUILT (differently) | Solved directly by the same verified pipeline; there is no human-written library |
| Report an incorrect solution | rarely | BUILT (differently) | "Re-solve carefully" and the disagreement warning replace the report form |

### History
| Feature | Use | Decision | Notes |
|---|---|---|---|
| History of solved problems | daily | BUILT | Sidebar, newest first, search |
| Bookmarks | weekly | BUILT | Bookmark icon on the solution (⌘D); Bookmarks tab |
| Re-open a past problem in the calculator | weekly | BUILT | Pen icon |
| Delete a history item | weekly | BUILT | × on the row, with Undo |
| Clear all history | rarely | NO | Not built: rows are deleted one by one (each with Undo) |
| Sync history across devices with a Google account | rarely | NO | No accounts in an artifact; a JSON backup can be exported and imported from the mistake notebook |

### Settings and account
| Feature | Use | Decision | Notes |
|---|---|---|---|
| App language | rarely | BUILT | English and Simplified Chinese follow the system language; explanations follow it too |
| Decimal separator / division sign preferences | rarely | NO | Not built |
| Photomath Plus subscription, family sharing, restore purchase | rarely | NO | Nothing to buy |
| Works offline for basic arithmetic | rarely | BUILT (part) | Live calculator result and graphs work without Claude; solving needs Claude |

### Beyond Photomath (kept from the previous version)
| Feature | Decision | Notes |
|---|---|---|
| Answer verification: self-check by substitution, independent second solve, calculator re-computation, other-method cross-check | BUILT | Badge on the solution card; red warning and "Re-solve carefully" when they disagree |
| Physics and chemistry problems | BUILT | Options → subject |
| Practice problems with answer checking | BUILT | "Practice similar" (⌘J); more on request via `add_practice` |
| Mistake notebook with spaced review (1, 3, 7, 14, 30 days), export Markdown / PDF / JSON | BUILT | Sidebar, ⌘B |

### Ask Claude (the long tail)
Opened with ⌘K / Ctrl+K or the Ask Claude button; docked on the right. It acts on the open problem through three page tools: `read_problem`, `calculate`, and `apply_changes` with these typed operations:

| Operation | Typical request |
|---|---|
| `explain_step` | "explain step 3 like I'm 12", "explain step 2 in more detail" |
| `add_method` | "solve it with the quadratic formula instead", "is there a faster way? show it" |
| `add_practice` | "give me 5 similar problems, harder", "make a quiz from this" |
| `plot` | "plot y = 2x − 4 on the same graph" |
| `new_problem` | "what if the 6 were a 10?", "solve x² − 7x + 10 = 0" (goes through the full verified pipeline) |
| `save_mistake` | "check my own work in this photo" → feedback in chat, then saved to the mistake notebook |
| `set_bookmark`, `rename` | "bookmark this and call it Test 3 revision" |
| `show_steps` | "show me only the first three steps" |
| `remove` | "remove the practice problems", "remove that method" |

Everything one request changed is one undo step, listed under the reply by the app (not by Claude) with **Undo these changes**. Typing in the Ask box also searches the built-in commands; anything else falls through to "Ask Claude to: …".

## 3. Counts
BUILT 45 · AI 5 · NO 8.
- AI (each names its tool operation above): several problems on one page (`new_problem`), mixed-number entry (`new_problem`), deeper explanation of a step (`explain_step`), a method not offered (`add_method`), domain / range / asymptotes (chat answer, `plot`).
- NO: live camera viewfinder, flash and camera zoom, the animated-tutorial library with voice-over, textbook solutions, cross-device history sync, clear-all-history, separator preferences, subscription management.
- Beyond the table, Ask Claude also covers requests Photomath has no feature for: more practice (`add_practice`), checking the student's own handwritten work from a photo (`save_mistake`), what-if variations (`new_problem`), `set_bookmark`, `rename`, `show_steps`, `remove`.
