# Econ4Everyone interactives: per-page accessibility findings and fixes

See accessibility-audit-summary.md for the overview. Each page lists the original audit findings (FAIL = clear WCAG 2.1 AA failure; RISK = likely issue; PASS = checked and fine), followed by a "Fixes applied (accessibility-fixes branch)" section.

---

# candy-market: keyboard click-through audit (WCAG 2.1 AA)

**Flow:** Part 1: four classroom cards, each with Yes/No toggle buttons (`aria-pressed`) and a "Why?" textarea. "Check my answers" stays disabled until all 4 verdicts are chosen and all 4 reasons are filled in (>3 chars). The answer key then appears, followed by Continue. Part 2: three discussion textareas, each with a "Show key idea" disclosure, then Continue. Part 3: a takeaway textarea, then "Finish activity", which shows the "Well done." screen.

**Keyboard-only completion:** YES. I completed it with Tab, Enter and Space only, taking wrong answers on classrooms 2 and 4. There are no traps. Scripts: `walk-candy-market.mjs`, raw log `out/candy-market.json`.

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| RISK | 3.3.2 / 4.1.2 | `#btnCheck` "Check my answers" is disabled until every field is complete | A disabled button is skipped by Tab, so keyboard and screen-reader users never hear that it exists or why it is unavailable. The requirement of more than 3 characters per reason isn't stated. | Keep it enabled. On activation, list what's missing in a `role=alert` message, or add a visible "Choose Yes/No and write a reason for all 4 classrooms" line tied to it with `aria-describedby`. |
| RISK | 1.1.1 / 1.3.1 | Answer-key cards (`.answer-card.correct/.incorrect`) | Correctness is shown by colour and a ✓/✗ icon that is `aria-hidden`. Correct cards carry no text that says so: "Classroom 1. Sale happens ✓". Only wrong cards add "(you said no)". The "✓" in "Sale happens ✓" marks the outcome, not whether you were right, so the two meanings can be confused. | Prefix each title with text: "Correct:" or "Not quite (you said no):". |
| RISK | 4.1.3 | `#answerCards aria-live=polite` | The live region sits inside `#answerKey`, which is `display:none` until the same click that fills it. A region that is hidden or just created is often not announced. Focus moves to `#answerKeyLabel` ("Answer key", tabindex -1), so the cards are reachable by reading onward. | Keep the focus move. Either put the live region in the DOM visibly ahead of time, or rely on focus and drop `aria-live`. |
| PASS | 2.4.3 | Section changes (Continue, Finish) | Focus moved to the new section's `h2` ("What the classrooms tell us", "The principle behind the classrooms", "Well done."). After Check, focus went to the "Answer key" label. Focus never fell to `<body>`. | n/a |
| PASS | 2.4.7 | Buttons and textareas | Focused: `outline 3px solid #007396` with offset 2px. Unfocused: none. Textarea border also changes. | n/a |
| PASS | 4.1.2 | Verdict buttons, "Show key idea" | `aria-pressed` toggles correctly. The disclosure sets `aria-expanded=true`, its text changes to "Hide key idea" and focus stays on it. The aria-labels "Classroom 1, yes" include the visible "Yes". | n/a |
| PASS | 1.4.11 / 1.4.1 | Controls | Verdict button border #737373 on white is 4.7:1. Selected states use a filled background as well as `aria-pressed`. The progress bar is `aria-hidden`, with the "Part n of 3" text as the equivalent. | n/a |
| PASS | axe | All states (verdicts set, answer key, sections 1–3, final) | 0 violations in every state. | n/a |
| PASS | 1.4.10 | Final state at 320×640 | `scrollWidth` 320, no overflow. | n/a |
| PASS | 2.2.1 | n/a | Nothing is timed. The only timer is a 50 ms focus delay. | n/a |
| n/a | 1.1.1 charts | n/a | There are no charts. All SVGs are decorative icons with `aria-hidden`. | n/a |

## Fixes applied (accessibility-fixes branch)

Verified with `verify-candy-market.mjs` (keyboard only): axe 0 violations in every state, 320px reflow OK in every state (`scrollWidth` 320), no console errors, activity completes end to end.

| Finding | Fix | Verified |
|---|---|---|
| RISK 3.3.2/4.1.2: "Check my answers" disabled with no explanation | `disabled` replaced with `aria-disabled` (still focusable, same dimmed look, text darkened to #595959). Added a visible instruction `#checkReq` tied with `aria-describedby`. Activating it early writes "Not ready yet. Please choose Yes or No for classrooms 2, 3 and 4, and write a reason for…" into a visible live region `#checkMsg`, cleared and re-set so repeats are announced. Empty reasons get `aria-invalid` and `aria-describedby`. | yes: focus stays on the button, message announced on each press, invalid fields marked, cleared once ready |
| RISK 1.1.1/1.3.1: correct/incorrect shown by colour and an `aria-hidden` icon | Each card title starts with sr-only "Correct." or "Not quite." | yes: e.g. "Not quite. Classroom 4. Market shuts down ✗ (you said yes)" |
| RISK 4.1.3: `#answerCards` live region inside a hidden parent | `aria-live` removed. Focus already moves to "Answer key". | yes |
| (pattern) programmatic-focus targets had `outline:none` | `[tabindex="-1"]:focus` now gets a 3px lake outline. | yes: h2 and "Answer key" focus show an outline |

---

# closed-for-the-holiday: keyboard click-through audit (WCAG 2.1 AA)

**Flow:** Step 1: fill 6 blank cells in a cost table (answers 171/111/180/351/300/111), then "Check my table". Step 2: choose a prediction ($0/$777/$111) and give a reason, then "Lock in my prediction". This unlocks a 7-day calendar of toggle buttons. Closing all 7 days reveals Step 3: five short-run/long-run items, each with two buttons. Then three questions with "Show answer", a closing note and "Start over".

**Keyboard-only completion:** YES. I completed it with Tab, Shift+Tab, Enter, Space and typing, covering the wrong-cell, empty-lock, wrong-prediction and wrong-sort paths. There are no traps. Scripts: `walk-closed-for-the-holiday.mjs`, raw log `out/closed-for-the-holiday.json`.

Already known and confirmed: the day-button aria-labels omit visible text (axe `label-content-name-mismatch`, 7 nodes, present in every state after unlock), and the locked card's opacity .55 causes contrast failures (axe `color-contrast`, 12 nodes, before lock).

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 1.4.10 | Day calendar `.days` at 320×640 (shows only after Step 1) | `scrollWidth` 361 > 320. Offender is `button#day-3.day` (right edge 361 px). The 4-column grid's day buttons can't shrink below their content. This wasn't caught by the opening-screen scan because the section is hidden then. | At ≤400px use `grid-template-columns: repeat(auto-fill, minmax(64px, 1fr))` or 2–3 columns, and add `min-width: 0` on `.day`. |
| FAIL | 2.4.3 | Buttons that disable themselves: `#check-btn` (all correct), `#lock-btn`, both buttons in each short-run/long-run row (`#si-N .seg button`) after a right answer, `#btn-0..2` "Show answer" | After Enter, `document.activeElement` is `BODY` in every case. In Chrome the next Tab continues from the right place, but screen-reader focus and context are lost. For "Show answer" the model answer that appears (`#ans-N`) is neither announced nor focused. | Move focus to the new content (`tabindex=-1` on the feedback, summary or answer box) before disabling, or use `aria-disabled="true"` and keep focus. |
| FAIL | 2.4.3 | "Start over" `#reset-btn` | Its own section (`#q-section`) becomes hidden. Focus goes to `BODY`, and the **next Tab also lands on `BODY`**: the navigation start point is past the end of the content, so keyboard users are dumped out of the page. | After reset, call `.focus()` on the `h1` (with `tabindex=-1`) or on the first table input. |
| RISK | 4.1.3 | Error `#lock-hint` ("Pick an amount and add a quick reason before locking in.") | It has `role=status aria-live=polite`, but its text never changes. Only `display` toggles via `.show`, which is announced unreliably. A second failed attempt changes nothing, so nothing is re-announced. | Clear the text, then set it on each failed attempt, or use `role=alert` with injected text. |
| RISK | 4.1.3 | `#closing` (two paragraphs, `role=status`) and `#score-bar` "3 / 3 questions completed" | `#closing` is long static prose shown by toggling a class, which may be read in full or not at all. The score bar has no live region. | Drop `role=status` from `#closing`. Put a short live message ("All 3 questions completed") in a status region. |
| RISK | 4.1.2 | Locked calendar `#cal-card.locked-off` | It uses only `pointer-events:none` and opacity .55. The day buttons, "Close the whole week" and "Open the whole week" stay in the tab order, and **Enter toggled `#day-0` while the card was "locked"**. Mouse users can't operate them but keyboard users can, and screen readers don't announce them as unavailable. | Add the `inert` attribute to `#cal-card` while it is locked (or `disabled` on its buttons). |
| RISK | 4.1.2 | Day toggle buttons | `aria-pressed=true` means "open", so a screen reader says "Dec 25. Open with 3 workers. Click to switch, toggle button, pressed". Both the "pressed" semantics and "Click" are confusing. | Drop `aria-pressed` and use a label like "Dec 25, open, 3 workers, 21 Fluxurons, $291. Press to close." |
| RISK | 1.3.1 | Question textareas `#ta-0..2` | Their names are only "Question 1 response". The question text (`.q-text`) isn't associated with them. | Add `aria-describedby` pointing at the `.q-text` id, or wrap the question in a `<label>`. |
| PASS | 4.1.3 | `#table-fb`, `#table-note`, `#locked-summary`, `#week-status` (sr-only), `#cal-note`, `#sfb-N`, `#sort-note` | All are `role=status`. `#week-status` read "6 of 7 days open. Fixed costs $777, variable costs $1080, total costs $1857, 126 Fluxurons made." Wrong sort answer: "Not quite. Think about the contracts. Do they allow this right now?" | n/a |
| PASS | 3.3.1 | Wrong table cell | Gets `aria-invalid=true`, a 3px maroon border and a text hint: "0 of 6 correct. Total cost is the fixed and variable costs together." The hint names the column but not the cell. Adding `aria-describedby` from the cell to the hint would help. | n/a |
| PASS | 1.4.1 / 1.4.11 | Day bars (`.d-bar`, `aria-hidden`), sort-button states | All bar information is repeated in text (per-day bill, week totals). The right answer gets a ✓ plus text feedback. The wrong answer gets a 4px border plus text. | n/a |
| PASS | 2.4.7 | All controls | `outline 3px solid #007396` on `:focus-visible`, confirmed different from the unfocused state. | n/a |
| PASS | 2.1.1 | Table scroller | `.tbl-wrap` has `tabindex=0 role=region` and a name. | n/a |
| PASS | 2.2.1 | n/a | Nothing is time-based. | n/a |

## Fixes applied (accessibility-fixes branch)

Verified with `verify-closed-for-the-holiday.mjs` (keyboard only, including wrong-cell, empty-lock, wrong-prediction and wrong-sort paths, plus Start over): axe 0 violations in every state, 320px reflow OK in every state, no console errors, activity completes end to end and restarts.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 1.4.10: day grid 361px wide at 320px | `.day{min-width:0;overflow-wrap:anywhere}`, the 700px breakpoint uses `minmax(0,1fr)`, and ≤480px uses 2 columns. | yes: `scrollWidth` 320 with calendar, sort and questions shown |
| FAIL 2.4.3: focus lost on `#check-btn` | On success, focus moves to `#table-note` (`tabindex=-1`, no longer `role=status`). | yes |
| FAIL 2.4.3: focus lost on `#lock-btn` | Focus moves to `#locked-summary` (`tabindex=-1`). The next Tab reaches Dec 25. | yes |
| FAIL 2.4.3: focus lost on sort buttons | Spent buttons use `aria-disabled` instead of `disabled`, so focus stays on the chosen button. The right answer gets sr-only "(correct)". After the last item, focus moves to `#sort-note`. | yes |
| FAIL 2.4.3: focus lost on "Show answer" | Focus moves to `#ans-N` (`tabindex=-1`). | yes |
| FAIL 2.4.3: Start over left focus on body | Focus moves to the `h1` (`tabindex=-1`, white outline on the maroon hero). The next Tab reaches the table. | yes |
| Pattern 2: status regions were inside `display:none` | `#table-fb`, `#lock-hint` and `#sfb-N` are now always rendered and empty (`:empty` collapses the margin), with text set through a clear-then-set `announce()`. | yes: a repeated wrong check is re-announced |
| RISK 4.1.3: `#lock-hint` static text | Starts empty and the message is written on each failure. `aria-describedby` added from `#reasoning` and the option group, and `aria-invalid` set on a too-short reason. | yes |
| RISK 4.1.3: `#closing` `role=status`, score not announced | `role` removed from `#closing`. A global sr-only `#sr-status` announces "All 3 questions completed." | yes |
| RISK 4.1.2: locked calendar operable by keyboard | `inert` added while locked (removed on lock-in, re-added on reset), plus visible text "Locked. Lock in your prediction above to use this step." | yes: Tab skips it while locked |
| Known 1.4.3: locked card opacity .55 | Opacity replaced with `filter: grayscale(1)`, so all text keeps its contrast. | yes: the previous 12 `color-contrast` nodes are gone |
| Known 2.5.3 and RISK 4.1.2: day aria-labels and confusing `aria-pressed` | `aria-label` and `aria-pressed` removed, so the name is the visible text ("Dec 25 Open, 3 workers 21 Fluxurons $291"). Totals are still announced by `#week-status`. | yes: `label-content-name-mismatch` gone |
| RISK 1.3.1: question textareas | `aria-labelledby` points at `qnum-N` and `qtext-N`. | yes |
| 3.3.1 extra | Wrong cells get `aria-describedby="table-fb"`. | yes |

---

# community-pantry-scarcity: keyboard click-through audit (WCAG 2.1 AA)

**Flow:** Step 1: three prediction textareas (each ≥8 chars), then "Lock in my prediction". This reveals Step 2: two range sliders (A: $0–$1,250 in $250 steps, B: 0–6 shifts), a gap banner, 6 tiles and 4 stakeholder-lens buttons. Step 3: priority chips, a reason, then "Lock in this plan". Step 4: a single "advance" button reveals events, hidden costs, a comparison table, 4 voices, a revisit and a closing. Then two batches of term quizzes (one option button per answer). Then 2 questions with "Show answer" and "Start over".

**Keyboard-only completion:** YES. I completed it with Tab, Shift+Tab, Enter, Space, arrows, Home/End and typing, covering empty-lock errors on both lock buttons and a wrong answer on every term card. There are no traps. Scripts: `walk-community-pantry-scarcity.mjs`, `pantry-320.mjs`, `shot-pantry.mjs`. Raw log: `out/community-pantry-scarcity.json`.

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.7 | Range sliders `#slider-a`, `#slider-b` | `input[type=range]{outline:none}` comes later in the CSS than `input:focus-visible{outline…}` with equal specificity, so it wins. Computed styles are identical focused and unfocused, and screenshots of the focused and unfocused states (`shots/pantry-slider-a-*.png`) look the same. | Add `input[type=range]:focus-visible{outline:3px solid var(--focus);outline-offset:4px}`, or a ring on the thumb. |
| FAIL | 4.1.3 | Error messages `#predict-hint`, `#plan-hint` | Shown via `.show` with no live region or role, while focus stays on the button. Pressing "Lock in…" with empty fields gives a screen-reader user no feedback. The text is "Add at least a short answer to each of the three prompts before locking in." / "Pick whose well-being weighed most and add a quick reason before locking in." | Add `role="alert"` and inject the text on each failure, or move focus to the first empty field with `aria-describedby` pointing at the hint. |
| FAIL | 4.1.3 | Slider results: `#gap-banner` (e.g. "Gap closed on paper … $0"), `#wall-a/#wall-b` ("You have hit the wall…"), the tiles, `#lens-progress` ("4 of 4 viewpoints visited") | None sits in a live region. Moving a slider changes the gap and the tiles silently. The "wall" message appears silently at End. | Put a concise sr-only `role=status` summary next to the sliders: "Gap remaining $1,250. 370 families served…". Make the wall messages `role=status`. |
| FAIL | 2.4.3 | Buttons that disable themselves: `#predict-btn`, `#plan-btn` (which also disables the sliders, chips and textarea), `#advance-btn` at "Name what you just saw" and "Show the last three terms", every wrong `.opt-btn` (disabled when chosen), every right `.opt-btn` (all disabled), `#btn-0/1` "Show answer" | After Enter, `activeElement` is `BODY` in every case. The model answers (`#ans-N`) and term definitions (`.term-reveal`) appear without announcement or focus. | Move focus to the new content or feedback (`tabindex=-1`) before disabling, or use `aria-disabled`. For a wrong `.opt-btn`, keep it focusable with `aria-disabled`. |
| FAIL | 2.4.3 | "Start over" `.reset-btn` | Focus goes to `BODY` and the **next Tab also lands on `BODY`**, leaving the user off the end of the page. | After `resetAll()`, focus the `h1` (`tabindex=-1`) or `#p-a`. |
| FAIL | 1.3.1 | Comparison `table.cmp`, "Shaded cells show the best plan on each measure" | "Best" is conveyed only by a light-goldenrod background and bold text (`td.best`). There is nothing programmatic: no text, no `aria-label`, no visually hidden "(best)". Headers have no `scope`, the two-row grouped header uses `colspan`, plan names are `<td>`, and there is no caption. | Append `<span class="sr-only"> (best)</span>` to best cells. Use `<th scope="row">` for plan names, `scope="col"/"colgroup"` for headers, and add a `<caption>`. |
| RISK | 4.1.2 / 1.3.1 | `#slider-a` value | `aria-valuenow` is 0–5, so a screen reader says "3" while the screen shows "$750". The label explains the "steps of 250 dollars", but the user has to do the arithmetic. There's no `aria-valuetext`. | Set `aria-valuetext` to "$750 a month moved to rent" on input. For B, "4 of 12 weekly paid shifts cut". |
| RISK | 4.1.3 | Step 4 flow, `#advance-btn` | Each press inserts content (events, tables, voices) *before* the button. There's no live region and focus stays on the button, whose label changes ("Next event" → "Look beneath the numbers"…). A screen-reader user hears only the new label and has to navigate backwards to find what was added. | Move focus to each new `.flow-item` heading (`tabindex=-1`), or announce "Added: Month 2, Boxes arrive half full". |
| RISK | 2.1.1 | `.table-wrap` (comparison table) at 320px | It scrolls horizontally (`scrollWidth` 680 vs `clientWidth` 294) but has no `tabindex`, role or name. axe at 320px reports `scrollable-region-focusable`. Chromium's default focusable scrollers made it reachable in my test, but Safari won't. | `tabindex="0" role="region" aria-label="Plan comparison, scrolls sideways"`, matching the closed-for-the-holiday pattern. |
| RISK | 2.4.7 | Textareas (`#p-a`, `#reasoning`, `#ta-N`) | `:focus-visible` covers only `button, input`. Textareas get a 1px border change from #737373 to #007396 plus a 3px glow of rgba(0,115,150,.3), which is about 1.5:1 against white. Visible but faint (`shots/pantry-textarea-focused.png`). | Add `textarea:focus-visible` to the outline rule. |
| RISK | 1.3.1 | Question textareas `#ta-0/1` | They are named only "Question 1 response", with no association to the question text. | `aria-describedby` pointing at `.q-text`. |
| PASS | 4.1.3 | Term-card feedback `.term-fb aria-live=polite` | Wrong: "Not quite. Volunteer reliability fell as more shifts were cut, so that was a limit, not an abundance." Right: "Yes." Wrong options also get a line-through and maroon text, and right options a ✓, so colour isn't the only cue. | n/a |
| PASS | 4.1.2 | Lens tabs and chips | Both use `aria-pressed`, which updated correctly ("A volunteer pressed=true"). | n/a |
| PASS | 1.1.1 | SVGs | Only decorative icons, all `aria-hidden`. There are no charts. The tiles and banner are text. | n/a |
| NOTE | axe | All states | 0 violations, except one transient `color-contrast` hit on `.panel-sub` at 4.17:1, caused by the 0.25s fade-in animation. At rest the colour is #737373, which is 4.74:1 and passes. | n/a |
| PASS | 1.4.10 | Final state at 320×640 | Document `scrollWidth` 320. The table scrolls inside its wrapper. | n/a |
| PASS | 2.2.1 | n/a | Nothing is timed. | n/a |

## Fixes applied (accessibility-fixes branch)

Verified with `verify-community-pantry-scarcity.mjs` (keyboard only, both empty-lock errors, a wrong answer on every term, Start over) and `pantry-320.mjs`: axe 0 violations in every state, including the comparison table at 320px; 320px reflow OK in every state; no console errors; activity completes end to end.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.7: no slider focus indicator | Added `input[type=range]:focus-visible{outline:3px solid;outline-offset:6px}`. | yes: computed styles differ, screenshot `shots/fixed-pantry-slider-focused.png` |
| FAIL 4.1.3: `#predict-hint` and `#plan-hint` | Now live regions (`role=status`), empty until an error, with text written on each failure. `aria-describedby` added from the fields and the chip group, and `aria-invalid` set on short fields. | yes |
| FAIL 4.1.3: slider results, wall messages, lens progress | Added a global sr-only `#sr-status`. Each slider move announces e.g. "Gap closed on paper. Families served 313, box variety 52, 4 workers losing a shift." plus the wall text at the limit. A lens tab announces the lens text and "n of 4 viewpoints visited". | yes |
| RISK 4.1.2: slider value meaningless | `aria-valuetext`: "$750 a month moved to rent", "4 of 12 weekly paid shifts cut". | yes |
| FAIL 2.4.3: prediction and plan lock | Focus moves to `#predict-summary` / `#plan-summary` (`tabindex=-1`). The next Tab reaches the slider or the advance button. | yes |
| FAIL 2.4.3 and RISK 4.1.3: advance flow | Each press moves focus to the new item (its `.panel-title` if it has one, otherwise the card). The next Tab reaches the button. This includes the steps where the button disables itself. | yes: never `BODY` |
| FAIL 2.4.3: term option buttons | `aria-disabled` replaces `disabled`, so a wrong pick keeps focus. Spent options get sr-only "(not quite)" or "(correct)". A right answer moves focus to the definition that appears. Status messages announce when the next batch or the questions become available. | yes |
| FAIL 2.4.3: Show answer and Start over | Focus moves to `#ans-N` / the `h1`, and "All 2 questions completed." is announced. | yes |
| FAIL 1.3.1: comparison table | Added an sr-only caption, `scope=col`/`colgroup`, plan names as `<th scope=row>` (styled like before), and sr-only "(best)" in shaded cells. | yes |
| RISK 2.1.1: table scroller at 320px | `.table-wrap` gets `tabindex=0`, `role=region`, `aria-label` and a focus outline, plus `position:relative` so the sr-only text doesn't widen the page. | yes: axe at 320px clean, `scrollWidth` 320 |
| RISK 2.4.7: faint textarea focus | Textareas added to the 3px outline rule. | yes |
| RISK 1.3.1: question textareas | `aria-labelledby` points at the number and text. | yes |

---

# crackle-and-glow: keyboard click-through audit (WCAG 2.1 AA)

**Flow:** One range slider (marketing hours 0–5, with candle hours = 5 − m) updates two stat cards and a combined-net-benefit banner. A reason textarea, then "Lock in this plan", which enables "See how every split compares". That reveals a 6-row comparison table and a note. Six questions follow, each with "Show answer", then "Start over". Best split: 2 candle / 3 marketing = $230.

**Keyboard-only completion:** YES. I completed it with Tab, Shift+Tab, Enter, arrows, Home and typing, covering the empty-reason error and a sub-optimal locked split (4/1). There are no traps. Scripts: `walk-crackle-and-glow.mjs`, raw log `out/crackle-and-glow.json`.

Already known and confirmed: overflow at 320px. In the final state `scrollWidth` is 338, and the offender is `div.split-label.mkt` (right edge 338).

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 | "Lock in this plan" `#lock-btn` disables itself and enables `#reveal-btn`, which sits *before* it in the DOM | After Enter, focus is on `BODY`. The next Tab goes to `textarea#ta-0` (Question 1), **skipping the newly enabled "See how every split compares"**. I could only reach it with Shift+Tab. A keyboard user moving forward misses the comparison step entirely. | On lock, call `.focus()` on `#reveal-btn`, or swap the DOM order so reveal comes after lock. |
| FAIL | 2.4.3 / 4.1.3 | "See how every split compares" `#reveal-btn` disables itself | Focus goes to `BODY`. The result message isn't in a live region and isn't focused: "You locked in 4 hrs candle-making and 1 hrs marketing ($90 combined). The best possible split is actually 2 hrs candle-making and 3 hrs marketing ($230 combined), a difference of $140…" | Make `#compare-note` `tabindex=-1` and focus it, or give it `role=status`, before disabling the button. |
| FAIL | 2.4.3 | "Show answer" `#btn-0..5` disable themselves | `activeElement` is `BODY` after every one. `#ans-N` isn't announced. | Focus `#ans-N` (`tabindex=-1`), or use `aria-disabled` and keep focus. |
| FAIL | 2.4.3 | "Start over" `.reset-btn` (`#score-bar` hides itself) | Focus goes to `BODY` and the **next Tab is also `BODY`**, off the end of the page. | Focus the `h1` or `#hour-slider` after `resetAll()`. |
| RISK | 4.1.3 | `#lock-hint` ("Add a quick reason before locking in, even one sentence.") | It is `role=alert` with static text, shown by toggling `display`. Alerts are usually announced when they become visible, but a second failure isn't re-announced. | Re-inject the text on each failure. |
| RISK | 4.1.3 | `#locked-summary` ("Locked in. 4 hrs candle-making and 1 hrs marketing…") and `#score-bar` "6 / 6 questions completed" | No live region on either. | `role=status`. |
| RISK | 1.3.1 | Question textareas `#ta-0..5` | They are named only "Question N response", with no association to the question or hint text. | `aria-describedby` pointing at the `.q-text` and `.q-hint` ids. |
| RISK | minor | `aria-valuetext` reads "1 hours marketing, 4 hours candle-making" | Grammar ("1 hours"), and Total benefit/cost aren't included. Acceptable. | Pluralise correctly. |
| PASS | 4.1.3 | `#combined-banner role=status` | Updates on every arrow key ("Combined net benefit for the week $230"). The banner's colour classes good/ok/bad are backed by the number, with a "−" sign for negatives. | n/a |
| PASS | 4.1.2 | `#hour-slider` | Name "Marketing hours (0 to 5)", with `aria-valuetext` "3 hours marketing, 2 hours candle-making". Arrow keys and Home work. | n/a |
| PASS | 2.4.7 | Slider, textareas, buttons | `outline 3px solid #002A3A` on `:focus-visible`, confirmed different from the unfocused state. | n/a |
| PASS | 1.1.1 / 1.4.1 / 1.4.11 | Split bar `.split-bar` (`aria-hidden`), comparison table | Bar information is repeated in text ("Candle-making: 4 hrs"). The table marks rows with text badges "Best" and "Yours", and negatives use a "−" sign, so colour isn't the only cue. | n/a |
| PASS | axe | Slider moved, comparison shown, final | 0 violations. | n/a |
| PASS | 2.2.1 | n/a | Nothing is timed. | n/a |

## Fixes applied (accessibility-fixes branch)

Verified with `verify-crackle-and-glow.mjs` (keyboard only, including the early reveal, empty-lock error and Start over): axe 0 violations in every state, 320px reflow OK in every state, including initial, no console errors, activity completes end to end.

| Finding | Fix | Verified |
|---|---|---|
| Known 1.4.10: `.split-label.mkt` overflow at 320px | Root cause: the ≤580px media query came before the base `.split-labels`/`.stat-cards` rules, so it never applied. I re-declared those two rules in a later media block. Also `white-space:nowrap` on the banner number so "−$130" doesn't break. | yes: `scrollWidth` 320 |
| FAIL 2.4.3: lock skipped the comparison button | Focus moves to `#locked-summary` (`tabindex=-1`). The next Tab is "See how every split compares". | yes |
| FAIL 2.4.3/4.1.3: reveal dropped focus | Focus moves to the `#tbl-header` heading (`tabindex=-1`, `aria-describedby="compare-note"`). The table scroller gets `tabindex=0 role=region`. | yes |
| Pattern 3: reveal button disabled until lock | Switched to `aria-disabled`, with visible text "Lock in a plan with a reason to see how every split compares." (`aria-describedby`). An early press announces "Lock in a plan with a reason first." | yes |
| FAIL 2.4.3: Show answer and Start over | Focus moves to `#ans-N` / the `h1`. "All 6 questions completed." is announced via the new `#sr-status`. Start over restores the reveal button state. | yes |
| RISK 4.1.3: `#lock-hint` static alert | Starts empty and the message is re-set on each failure. `aria-describedby` and `aria-invalid` added on `#reasoning`. | yes |
| RISK 1.3.1: question textareas | `aria-labelledby` points at the number and text, `aria-describedby` at the hint. | yes |
| Minor: "1 hours" | Value text pluralised ("1 hour marketing, 4 hours candle-making"). | yes |

---

# craft-fair: WCAG 2.1 AA click-through audit (keyboard only)

**Flow:** You set one price with `#price-slider` ($10–$55), and the seller/buyer tables and stat cards update. You write a reason in `#reasoning` and press "Lock in" (needs at least 8 characters). Then "NOW, open this market as a graph" reveals an SVG bar chart, an exploring slider and a note comparing your price with $32. After that come 5 open questions, each with a "Show answer" button, and a "Start over" button.

**Completed keyboard-only:** Yes, on both paths: a wrong price ($40) and the right price ($32). There is no keyboard trap. Shift+Tab out of the graph leaves the page cleanly because every earlier control is disabled by then. Script: `../walk-craft-fair.mjs`. Log: `../out-rk3/craft-fair.log`.

**Axe re-run** in 6 states (slider moved, empty-lock error, locked, graph revealed on the wrong path, all answers shown, graph revealed on the right path): **clean in every state.** The opening screen was already known to be clean.

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| RISK | 4.1.3 | `#locked-summary` (role=status) "Locked in. $40 per board. "…"" | The region has `hidden` removed and its innerHTML set in the same tick. A live region that only now enters the accessibility tree is often not announced. At the same moment focus moves to `#reveal-btn`, so a screen reader user may never hear that the lock worked. | Keep `#locked-summary` always rendered (empty, not `hidden`) and set its text after it is in the tree. Or add "Price locked at $X" to the reveal button's `aria-describedby`. |
| RISK | 4.1.3 / 3.3.1 | `#lock-hint` (role=alert) "Add a quick reason before locking in. Even one sentence is enough." | Announced the first time, when `hidden` is removed. Pressing Lock again, or with a 3-character reason ("abc"), changes nothing in the DOM, so there is no second announcement. The textarea has no `aria-describedby` and no `aria-invalid`. The 8-character minimum is never stated. | On each failed attempt, clear and re-set the alert text. Set `aria-invalid="true"` and `aria-describedby="lock-hint"` on `#reasoning`. |
| RISK | 4.1.3 | `#compare-note` (the result: "You locked in $40… The market clearing price is $32…" or "You found it…") | It is not a live region. Focus moves to `#graph-wrap` (region, tabindex=-1), so a screen reader announces only the region name. The note sits after the long reading guide, chart and slider, and the user has to find it by browsing. | Point `aria-describedby` on `#graph-wrap` at `compare-note`, or move the note to the top of the region. |
| PASS | 2.4.3 | After Lock, focus goes to `#reveal-btn`. After Reveal, to `#graph-wrap`. After each "Show answer", to `#ans-N`. After "Start over", to `#price-slider`. | Observed. Focus never fell to `<body>` and was never left on a disabled control. | n/a |
| PASS | 2.4.7 | Every native control shows a 3px `#007396` outline on `:focus-visible`. The unfocused state has no outline. | The programmatic targets (`#graph-wrap`, `#ans-N`, tabindex=-1) show no outline. They are not operable components, so this is acceptable. | n/a |
| PASS | 4.1.2 / 1.3.1 | Both sliders have `aria-label` and a dynamic `aria-valuetext`, e.g. "$32, 4 buyers willing, 4 sellers willing, 4 boards sold". Tables have captions and `th scope`. The question textareas use `aria-labelledby` and `aria-describedby`. | Home, End, PageUp and the arrow keys all work. Stat cards and `#explore-caption` are not live, but the slider's valuetext carries the same counts. | n/a |
| PASS | 1.1.1 / 1.4.1 | `svg#graph` has role=img and a generic `aria-label`. Willing vs not-willing bars use colour vs grey with an outline. | The equivalent data, including willing status as text ("✓ Willing" / "Not at this price"), is in the tables. The price lines carry text labels ("Clearing: $32", "Yours: $40", "Exploring: $32"). | Optional: add the locked and clearing prices to the SVG's name. |
| PASS | 1.4.11 | Bars `#007396` and `#800000` on white. Grey bars `#D9D9D9` with a `#737373` stroke (4.7:1). Gold line with black casing. Slider track `#737373`, thumb border `#800000`. | All meet 3:1 or better against the adjacent colours. | n/a |
| PASS (note) | 1.4.10 | Final state at 320×640: `documentElement.scrollWidth` = 320. | `svg#graph` (520px) scrolls inside `.graph-scroll` (251px wide), which has role=region, a name and tabindex=0. Graphs are exempt from reflow. | n/a |
| n/a | 2.2.1 | Nothing in the page is time-based. | | |

## Fixes applied (accessibility-fixes branch)

I re-checked every item keyboard-only with `walk-craft-fair.mjs`, with motion on and with reduced motion. In both runs, axe and the 320px reflow check (scrollWidth 320) passed in all 6 states, and there were no console errors.

| Finding | Fix | Verified |
|---|---|---|
| RISK 4.1.3 `#locked-summary` probably not announced | Added an always-present, initially empty `#sr-status` (sr-only, role=status, polite) plus an `announce()` helper that clears the text, then sets it after 100ms. Lock now announces "Locked in. $40 per board." I removed role=status from the visual summary to avoid a double read. | yes. The live log shows the text written to `#sr-status`, and focus still goes to `#reveal-btn`. |
| RISK 4.1.3 / 3.3.1 `#lock-hint` not re-announced and not linked | I removed role=alert from the hint. Each failed lock now calls `announce(hint text)`. `#reasoning` gets `aria-invalid="true"` and `aria-describedby="lock-hint"` while invalid. Both are cleared on a successful lock and on reset. | yes. All three failed attempts (empty, empty again, "abc") re-announced the hint. The accessibility tree shows the textbox as invalid=true with the hint as its description. |
| RISK 4.1.3 `#compare-note` not announced on reveal | Added `aria-describedby="compare-note"` to `#graph-wrap`, which already receives focus. | yes. The accessibility tree shows the region's description as "You locked in $50. At that price…". |
| Consistency (focus pattern) | `[tabindex="-1"]:focus { outline: none }` became `:focus:not(:focus-visible)`, so the programmatic targets (`#graph-wrap`, `#ans-N`) show the outline for keyboard users. | yes |

Not changed: the 8-character minimum for the reason. The existing message ("Add a quick reason… Even one sentence is enough.") already states the requirement in plain terms.

---

# empiricism-education-and-earnings: WCAG 2.1 AA click-through audit (keyboard only)

**Flow:** The page has 3 parts, one visible at a time.
- **Part 1:** a CSS bar chart, then textarea `#q1`. "Lock in my answer" stays disabled until `#q1` has more than 5 characters.
- **Part 2:** textarea `#q2`, an optional hints panel with 4 accordion cards, and a "Show key idea" toggle. "Continue" stays disabled until `#q2` has more than 5 characters.
- **Part 3:** a 4-option check-for-understanding (CFU) question, answered once and then locked. Then 3 optional checkboxes and an optional textarea. "Finish activity" then shows the "Well done" section.

**Completed keyboard-only:** Yes, on both paths: a wrong CFU answer (option 1) and, after reloading, the correct one. There is no trap. Script: `../walk-empiricism-education-and-earnings.mjs`. Log: `../out-rk3/empiricism-education-and-earnings.log`.

**Axe re-run** in 8 states (Part 2, hints open, hint cards open, key idea open, Part 3, CFU wrong, CFU right, done).
- **No real violations.** Axe did flag color-contrast right after opening the hints panel, the hint cards and the key idea: `#b4b4b4`, `#979797` and `#d8d8d8` text.
- These came from the 0.2–0.3s `fadeIn` opacity animation. Re-running axe after waiting 1s with everything open was **clean**.

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 | CFU options `#cfuOptions .cfu-option`: all 4 get `disabled = true` inside the click handler. | Keyboard Enter or Space on an option sends `document.activeElement` to **BODY**, on both the wrong and the right path. Chrome keeps the sequential-focus starting point, so the next Tab reaches the first checkbox. Screen reader focus and context are still lost. | After answering, move focus to `#cfuFeedback` (add tabindex=-1). Or use `aria-disabled="true"` instead of `disabled` so focus stays on the chosen option. |
| RISK | 4.1.3 | `#cfuFeedback` (role=status, aria-live=polite): "Not quite. The core issue is that a third variable…" / "Exactly. Both book ownership and income…" | It is correctly a live region. But it is `display:none` until `.visible` is added in the same tick its text is set. Some screen reader and browser combinations skip a region that appears and fills at once. Combined with the focus loss above, this needs a screen reader check. | Keep the region displayed but empty (hide only its padding/border while empty), or set the text one tick after `.visible` is added. |
| RISK | 3.3.2 | "Lock in my answer" (`#btnPart1`) and "Continue" (`#btnPart2`) stay disabled until the textarea has more than 5 characters. | Nothing says why they are disabled. A disabled button is skipped in Tab order, so after typing "abc" Tab left the page (focus went to BODY). Users may not realise more text is needed. | State the requirement in the hint text, or keep the buttons enabled and show a text error when the field is too short. |
| RISK | 4.1.2 | `.cfu-option`: the "Your answer", "Correct answer" and "Your answer. Correct." tags are inserted as text inside the buttons. | Good: the state is in text, not colour alone. But the buttons are disabled, so screen reader users must browse to hear them, and the feedback lives in a separate region. | Fine once the focus fix is in. Optionally link the chosen option to the feedback with `aria-describedby="cfuFeedback"`. |
| PASS | 2.4.3 | Section changes ("Lock in", "Continue", "Finish") move focus to the new `h2` (tabindex=-1). | Observed focus on `#h2-1`, `#h2-2` and `#h2-3`. The outgoing section is set to `display:none`, and focus is never left on it. | n/a |
| PASS | 4.1.2 | The hints toggle and the 4 hint cards use `aria-expanded` and `aria-controls`. "Show key idea" toggles `aria-expanded`. The labels change ("Hide hints" / "Hide key idea"). | Enter and Space both work. Focus stays on the toggle. | n/a |
| PASS | 1.1.1 | The CSS bar chart `.bar-chart` has role=img with `aria-labelledby="chartTitle chartDesc"`, and the description gives both values. | The values are also shown as visible text. Bars (`#737373`, `#800000`) on white meet 3:1. | n/a |
| PASS | 1.3.1 / 3.3.2 | Textareas have `<label for>` and `aria-describedby` hints. The checkboxes are native, wrapped in labels, inside a role=group with a name. | | n/a |
| PASS | 1.4.10 | Final state at 320×640: scrollWidth = 320, with no element overflowing. | | n/a |
| n/a | 2.2.1 | Nothing in the page is time-based. The `fadeIn` animations are about 0.3s and are turned off under reduced motion. | | |

## Fixes applied (accessibility-fixes branch)

I re-checked every item keyboard-only with `walk-empiricism-education-and-earnings.mjs`, with motion on and with reduced motion. Axe passed in all 8 states, and the 320px reflow check (scrollWidth 320) passed in every state. There were no console errors. The axe step now waits for the 0.3s fade-ins to finish, so the transient contrast flags no longer appear.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.3: CFU options disabled, focus lost to body | Spent options now get `aria-disabled="true"` instead of `disabled`. The existing `cfuDone` guard ignores further presses. The CSS hover and disabled rules were extended to `[aria-disabled="true"]`, so the look is unchanged. | yes. Focus stays on the chosen option ("Your answer…" / "Your answer. Correct…") on both paths. Pressing it again does nothing. |
| RISK 4.1.3: `#cfuFeedback` filled while display:none | Added an always-present `#sr-status` (sr-only, polite) plus an `announce()` helper (clear, then set after 100ms). The feedback text is announced through it. role and aria-live were removed from the visual box. | yes. The live log shows "Not quite. The core issue…" and "Exactly. Both book ownership…". |
| RISK 3.3.2: buttons disabled until valid, with no explanation | Added a visible note "Write your answer above to unlock this button." (`#req1`, `#req2`) next to "Lock in my answer" and "Continue". Each note is linked to its button via `aria-describedby` and hidden once the button unlocks. | yes. The accessibility tree shows the button's description. The note is visible while the button is disabled and hidden after valid text. |
| RISK 4.1.2: CFU state tags | Covered by the focus fix. The "Your answer" / "Correct answer" text tags were already in the button names. | yes |
| Consistency (focus pattern) | `h2:focus { outline: none }` became `h2:focus:not(:focus-visible)`, so the section headings that receive focus show the outline for keyboard users. | yes |

Trade-off: because the spent options stay focusable (aria-disabled), keyboard users now tab through the 4 answered options before reaching the checkboxes.

---

# fluxuron-factory-diminishing-returns: WCAG 2.1 AA click-through audit (keyboard only)

**Flow:**
- **Sort:** sort 4 resources as Fixed or Variable (Variable, Fixed, Variable, Fixed). That reveals Part 1.
- **Part 1:** a 10-second timed build. "Start" enables a build button you press repeatedly.
- **Part 2:** pick a prediction card (aria-pressed), give a reason of at least 8 characters, then Lock.
- **Part 3:** hire workers 1–7. Each shift animates a bin and appends a table row.
- **Part 4:** 8 questions revealed one after another: open questions with "Show answer", and multiple choice where you retry until right.
- **Closing:** a summary card, a final table and "Start over".

**Completed keyboard-only:** Yes, end to end, including wrong sorts, a lock with nothing filled in, wrong multiple-choice answers and "Start over". The build button worked with Space: 69 presses gave 21 Fluxurons. There is no trap. It was run twice, with motion on and with `prefers-reduced-motion: reduce`. Script: `../walk-fluxuron-factory-diminishing-returns.mjs [reduce]`. Logs: `../out-rk3/fluxuron-factory-diminishing-returns{,-reduce}.log`.

**Axe re-run** in 8 states (sorted, built, predicted, 7 hired, Q1 answered, closing, and so on): **clean in every state.**

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 | `#hire-btn` "Hire worker N and run a one-minute shift", with motion on (the default) | `hireAndRun()` disables the button for the roughly 110ms-per-slot animation. Focus fell to **BODY** after **every** hire (1–7). Getting back to the button took 6 Tabs each time, and focus restarted at the prediction cards. With reduced motion, focus stayed on the button for hires 1–6. | Use `aria-disabled` plus the existing `animating` guard instead of `disabled`. Or call `btn.focus()` after re-enabling it. |
| FAIL | 2.4.3 | `#start-btn` "Start my 10 seconds" | It disables itself on activation, and focus went to **BODY** while the 10-second clock was already running. The user must find the build button by Tab while time runs out. | Move focus to `#build-btn` inside `startBuild()`. |
| FAIL | 2.4.3 | `#build-btn` at time-up ("Time's up") | It is disabled at 0.0s, and focus went to **BODY**. The result and the newly shown Part 2 get no focus. | Focus `#build-result` (tabindex=-1) or the Part 2 heading. |
| FAIL | 2.4.3 | Sort buttons `.sort-row .sort-btn` after a correct choice | `.sort-row.done .sort-btns {display:none}`, so focus is left on a **now-hidden** button ("Variable [NOT VISIBLE]"), then BODY. Seen on all 4 rows. | Make `.sort-row` tabindex=-1 and focus it, or focus the next row's first button. |
| FAIL | 2.4.3 | `#pred-lock` "Lock in my prediction" | It disables itself, leaving focus on the disabled button (then BODY). Part 3 appears with no focus or heading move. | Focus the `#part3` heading (tabindex=-1) after locking. |
| FAIL | 2.4.3 | Open-question "Show answer" buttons (Q1, Q6, Q7), and the "Start over" `#restart-btn` | "Show answer" left focus on the disabled "Answer shown" button, then BODY after about 200ms. The model answer gets no focus. For "Start over", `init()` hides `.closing`, so focus went to BODY and **the next Tab also stayed on BODY** (left the document). | "Show answer": focus the `.answer-box` (tabindex=-1). "Start over": focus the "Scenario" label, the first sort button or `h1` after `init()`. |
| RISK | 4.1.3 | `#pred-hint` (role=status, aria-live=polite): "Pick a prediction above and add a quick reason before locking in." | The text is static, and only a `.show` class flips `display`. No text changes, so it is likely **not announced**. A second failed attempt changes nothing at all. The error is not tied to the textarea or cards (no `aria-invalid` or `aria-describedby`). | Empty the region while hidden and set the text on each failed attempt. Add `aria-describedby="pred-hint"` to `#pred-reason`. |
| RISK | 4.1.3 | `#short-run-box` (role=status) "You've sorted all four… we call this time frame the short run…" | Same pattern: static text shown by class only. Likely not announced. Part 1 also appears without notice. | Inject the text when you show it, or move focus to it. |
| RISK | 4.1.3 | Correct sort result (`.sort-tag` "✓ Fixed/Variable", `.sort-expl`) | Only the wrong-answer `.sort-msg` (role=status) gets text ("Not quite. Ask yourself, could you change how much of this you have right now?"). A correct sort announces nothing and loses focus (see above). | Write e.g. "Correct, Variable. You decide how many workers to hire." into the row's `.sort-msg`. |
| RISK | 4.1.3 | `.mc-feedback` (role=status), `#build-result` (role=status), `#pred-summary` (role=status) | Each is `display:none` and becomes visible in the same tick its text is set. Wrong answers in Q2 options 0 and 2 produce the **identical** string, so a re-announcement is unlikely. Needs a screen reader check. | Keep the regions displayed but empty. Prefix repeat messages with the option, e.g. "'It stayed the same': Not quite…". |
| RISK | 4.1.2 / 1.3.1 | Multiple-choice `.mc-opt.wrong` / `.mc-opt.right` | The wrong state is only a 4px maroon border. The right state's ✓ is CSS `content: "\2713" / ""` with empty alt text. Neither state is exposed: no aria-pressed, describedby or name change, and the buttons stay focusable and "clickable" but do nothing. The feedback text does start with "Not quite" or "Right". | Add visually-hidden text ("Incorrect, " / "Correct, ") to the button, or set `aria-disabled="true"` plus `aria-describedby` pointing to the feedback. |
| RISK | 4.1.3 | `#closing` (summary, final table, "Start over") | It appears after Q8 with no live region and no focus move. | Focus its `h3` (tabindex=-1). |
| RISK | 2.2.1 | Part 1 has a fixed 10-second limit (`startBuild`, `setInterval`). It cannot be turned off, adjusted or extended. | It does not gate progress (Part 2 unlocks at any score), and it is arguably "essential" to the experience. Motor-impaired and screen reader users still get a much worse result. With focus lost at Start, about 1 second went to finding the button. | Offer an untimed mode or a "more time" option, or state that the count does not matter. |
| PASS | 4.1.3 | `#hire-status` (sr-only, role=status, polite) | Announced on every hire: "Worker 7 hired. Total 30 Fluxurons per minute. Extra from the newest worker, −3." `#timer` is role=timer, which is implicitly not live, so there is no chatter. | n/a |
| PASS | 1.1.1 / 1.4.1 / 1.4.11 | `#bin` and the legend are `aria-hidden`, and the data is in the stat boxes, the table and `#hire-status`. Bin slots differ by fill, border colour and border style (solid vs dashed), not hue alone. | Control borders `#737373` on white (4.7:1). Slot borders meet 3:1. The final table bands carry text labels. | n/a |
| PASS | 4.1.2 | Prediction cards use `aria-pressed` (observed true/false). Textareas have `aria-label`. The sort rows are role=group named by the resource. | | n/a |
| PASS | 2.4.7 | 3px `#007396` `:focus-visible` outline on every control reached. | | n/a |
| PASS (note) | 1.4.10 | Final state at 320×640: page scrollWidth = 320. | The final table (440px) scrolls inside `.final-scroll` (role=region, named, tabindex=0). Data tables are allowed to scroll in two dimensions. | n/a |

## Fixes applied (accessibility-fixes branch)

I re-checked every item keyboard-only with `walk-fluxuron-factory-diminishing-returns.mjs`. Two runs:
- Motion on, with the default 10-second limit.
- Reduced motion, with "No time limit" and the "I'm done building" button.

In both runs, axe and the 320px reflow check (scrollWidth 320) passed in all 8 states, and there were no console errors. The activity runs end to end, and "Start over" works.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.3: Hire button lost focus during animation | While animating, the button gets `aria-disabled="true"` instead of `disabled`. The existing `animating` guard ignores presses, and the CSS styles `[aria-disabled]` like the old disabled state. After worker 7, the button is disabled and focus moves to the Part 4 heading (`#part4-title`, tabindex=-1). | yes. Focus stayed on Hire for workers 1–6 in both motion modes, then moved to "Make sense of it". |
| FAIL 2.4.3: Start disabled itself, focus to body | `startBuild()` focuses `#build-btn`. | yes |
| FAIL 2.4.3: build button disabled at time-up | `finishBuild()` focuses `#build-result` (tabindex=-1). I removed its role=status, since focus now reads it. | yes |
| FAIL 2.4.3: sort buttons hidden while focused | A correct sort moves focus to the next unsorted row's first button. After the 4th row it focuses `#short-run-box` (tabindex=-1; its role=status was removed). | yes |
| FAIL 2.4.3: prediction Lock | Focus moves to the Part 3 heading (`#part3-title`, tabindex=-1). | yes |
| FAIL 2.4.3: Show answer (Q1, Q6, Q7) | Focus moves to the revealed `.answer-box` (tabindex=-1). | yes |
| FAIL 2.4.3: Start over left focus on a hidden button | After `init()`, focus goes to the first "Fixed" sort button. | yes. The next Tab reaches "Variable". |
| RISK 4.1.3: `#pred-hint` static text | Added an always-present `#sr-status` (sr-only, polite) plus an `announce()` helper (clear, then set after 100ms). Each failed lock announces the hint. `#pred-reason` gets `aria-invalid` when the reason is too short, and `aria-describedby="pred-hint"` was added to the textarea and the card group. The success summary is announced too. role/aria-live were removed from the hint and summary. | yes. Repeated failures re-announced. The accessibility tree shows invalid=true with the hint as the description. |
| RISK 4.1.3: short-run box | It now receives focus (see above). | yes |
| RISK 4.1.3: correct sort silent | Announces e.g. "Correct. Variable. You decide how many workers to hire." The wrong-sort message is also announced via the helper, and `.sort-msg` is no longer a live region. | yes. Wrong messages are re-announced on repeat. |
| RISK 4.1.3: MC feedback, build result, prediction summary | The MC feedback is announced via the helper. Correct answers add a cue: "Question N is below." or "The summary is below." I removed role=status from `.mc-feedback`. The build result and summary are handled above. | yes. The two identical Q2 wrong messages were each announced. |
| RISK 4.1.2 / 1.3.1: MC wrong/right state not exposed | Wrong and right options now start with sr-only "Not quite. " / "Correct. ". A wrong option gets `aria-disabled="true"`, and all options get it once solved. | yes. The button names read "Not quite. It stayed the same" and "Correct. It got bigger…". |
| RISK 4.1.3: closing appears silently | Covered by the Q8 announcement cue "The summary is below." Focus stays on the answered option, so the feedback isn't cut off, and the closing card follows next in Tab order. | yes |
| RISK 2.2.1: fixed 10-second limit | Added a "Time limit" radio group before Start, with options "10 seconds" (default, checked), "Give me more time (30 seconds)" and "No time limit". The Start label follows the choice ("Start my 30 seconds" / "Start building"). No-limit mode shows "No limit" in the timer and an "I'm done building" button. The result sentence uses the actual seconds. The radios are locked during the run and reset on Start over. The default experience is unchanged. | yes. The 10-second default still gives "in 10 seconds". No-limit kept running past 12s, and "I'm done building" ended it with "You built 4 Fluxurons in 12 seconds". The layout fits at 320px. |

Deliberately not changed:
- After a correct MC answer, focus stays on the answered option rather than jumping to the next question. Jumping would interrupt the feedback announcement. The new question follows in DOM order and is named in the announcement.
- The intro sentence "You have 10 seconds." is unchanged, because it is teaching content. The new radio group sits directly below it.

---

# lemonade-stand-sellers-problem — WCAG 2.1 AA keyboard click-through

**Flow:** Part 1: pick a price (aria-pressed buttons) and write a reason, then lock it in. Part 2: sort 8 items into "Buy once" or "Keep buying", then answer 4 cost MC questions. Part 3: set 5 range sliders, lock them, then "Run the afternoon", which animates dot crowds and shows result stats. Parts 4 and 5: textareas with "Show answer" reveals, a closing card, and "Start over".

**Keyboard-only completion:** Yes. Every step was done with Tab, Shift+Tab, Enter, Space, arrow keys and typing, with no traps. I tried both wrong and right paths: lock with nothing, lock with a short reason, a wrong sort (twice), a wrong MC answer, and locking guesses with no sliders moved.
Script: `walk-lemonade-stand-sellers-problem.mjs`, plus `probe-lemonade.mjs` for focus recovery. Output: `out-lemonade.txt`.

Confirmed again: axe scans are clean in every state (after lock, sort done, MC done, results, Part 5, closing). At 320px in the final state, scrollWidth is 320 with no overflow.

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 | Sort rows (`.sort-row.done .sort-btns {display:none}`). The correct sort button you just pressed is hidden. | After Enter on the correct button, `document.activeElement` is `<body>` (all 8 rows). The next Tab still goes to the next row, but a screen reader gets no feedback for the correct sort: `sort-tag` is not live. | After a correct sort, move focus to the next row's first button. Put the "Buy once" / "Keep buying" tag in the existing live `sort-msg`. |
| RISK (high) | 2.4.3 | `#guess-lock` "Lock in my guesses" disables itself and enables `#run-btn`, which comes **before** it in the DOM. | After the lock, focus is on `<body>` (within 500ms). The next **Tab goes to `<body>`/end of page**. Only Shift+Tab reaches "Run the afternoon". Nothing announces that Run is now enabled. | After locking, call `focus()` on `#run-btn`, or put Run after Lock in the DOM. |
| RISK | 2.4.3 | Self-disabling buttons: `#gut-lock`, `#run-btn`, every "Show answer"/"Show sample ideas" (`.reveal-btn`), and "Start over". | Focus drops to `<body>` after activation in every case. The sequential start point is kept, so Tab continues. After "Start over", focus is on `<body>` with the page scrolled to the top. | Move focus to the newly revealed content (part heading, answer box or results) with `tabindex="-1"`. After restart, focus the Part 1 heading. |
| RISK | 4.1.3 | `#gut-hint` and `#guess-hint` ("Pick a price above and add a quick reason before locking in." / "Move all five sliders to make a guess for each price."). | These are role=status, but the text is **static** and only `display:none` toggles. On a repeat error (short reason after an earlier error) nothing changes in the DOM, so nothing is announced again. | Clear the live region's text, then set it on each failed attempt, and keep the region itself always rendered. |
| RISK | 4.1.3 | Status regions that are `display:none` until content arrives: `#gut-summary` ("Locked in. $1.00 per cup..."), `.sort-msg` ("Not quite. Think about how it gets used..."), `.mc-feedback` ("Right. The $12.00 startup cost..." / "Not quite..."), `#results-note` ("At the start, you picked $1.00 per cup... that price left you with $6.00. Two prices left you with money, and the best was $1.00 per cup."). | Each live region is hidden and is shown and filled in the same tick, so screen readers often don't announce it. Pressing a wrong sort a second time sets identical text, so it is not announced again. `#results-note` sits inside `.results-wrap`, which only appears on Run. | Keep the role=status containers always displayed (empty when idle). Set text after the container is in the accessibility tree, and clear it before setting the same text again. Check with NVDA/VoiceOver. |
| RISK | 4.1.2 | Price cards after lock-in (`.price-card.frozen`). | They stay focusable (`tabIndex=0`, not disabled, no aria-disabled), still say "pressed / not pressed", and Enter silently does nothing. | Set `disabled` or `aria-disabled="true"` on the price cards once locked, as the wardrobe page does. |
| RISK | 1.3.1 / 1.4.1 | MC options already chosen wrong (`.mc-opt.wrong`). | The only marker is `border: 4px solid #800000`. There is no text or icon and no aria state. The button can still be focused and Enter does nothing. The feedback text is replaced by later attempts. | Add a visually hidden "(incorrect)" suffix or `aria-disabled="true"` plus a ✗ icon. |
| FAIL | 1.4.11 | Focus ring on "Start over" (`#restart-btn`) inside `.closing` (bg `#002A3A`). | The outline is `#007396` with a 2px offset against the dark-lake background: **2.80:1**, below 3:1. Every other focus ring is on white at 5.39:1. | Inside `.closing`, set `:focus-visible { outline-color: #fff }`, or use a goldenrod outline. |
| RISK | 1.3.1 / 4.1.2 | Sliders `#g-0.25` … `#g-3`. | The accessible name comes from aria-label ("Guess for $0.25 per cup"), which replaces the fuller visible `<label>`. The value is a bare "0"–"60" with no aria-valuetext. Untouched sliders show "?" on screen but read "0" (the `.guess-val` is aria-hidden). A guess of 0 cannot be registered without moving off 0 and back, because no `input` event fires. | Remove the aria-label so the `<label>` is used. Add `aria-valuetext="N people"` (or "not set" before the first move). Count `change`/`keydown` as touched. |
| RISK | 1.3.1 | Part 4/5 textareas (`aria-label="Question 1 response"`). | The question text is not part of the name or description. | Add `aria-describedby` pointing at the `.q-text` id. |
| PASS | 1.1.1 / 1.4.1 | Dot crowds (`.crowd aria-hidden`). | Every figure is in text ("Cups sold 50 / Money in $12.50 / … −$19.50"). Gain/loss uses a − sign as well as colour. The best price has the text badge "Most money left over." Bought and not-bought dots differ by fill, and the border contrast is 4.74:1. | — |
| PASS | 2.1.1 / 2.1.2 / 2.4.7 | All controls. | Native buttons, textarea and ranges, no traps. The focus ring is 3px `#007396` at 5.39:1 on white. | — |
| PASS | 2.2.1 | Dot animation. | About 1.1s at 22ms per dot, no user action needed, skipped when prefers-reduced-motion is set. | — |

## Fixes applied (accessibility-fixes branch)

Verified with the updated `walk-lemonade-stand-sellers-problem.mjs`, run keyboard-only end to end (output in `out-lemonade-fixed.txt`). axe is clean in all 7 states checked, scrollWidth is 320 at 320px in every state, and there were no console errors.

Shared mechanism: a new always-present, visually hidden `#sr-status` (role=status, polite) region. An `announce()` helper clears it, then sets the text after 100ms. All status messages now go through it, and `role=status` was removed from the old hidden-until-shown containers.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.3 sort row buttons hidden, focus to body | After a correct sort, focus goes to the next unsorted row's first button. After the last row, focus goes to `#cost-reveal` (region "Your costs", tabindex=-1). The announcement says "Correct. Lemons: Keep buying as I sell." | yes: focus lands on the next row's "Buy once", then `#cost-reveal` |
| RISK 2.4.3 "Lock in my guesses" → Run comes before it | `lockGuesses()` now focuses `#run-btn`. A new visible note `#guess-req` ("Set all five sliders, then lock in your guesses. That unlocks 'Run the afternoon.'") is linked to both buttons with aria-describedby (3.3.2). | yes |
| RISK 2.4.3 self-disabling buttons | Lock price → `#p2-title` (h2, tabindex=-1). Run → `#results-wrap` (region "Afternoon results"). Show answer / Show sample ideas → the revealed `.answer-box`. Start over → `#p1-title`. | yes, every case checked; never `<body>` |
| FAIL 1.4.11 Start over ring 2.80:1 | `.closing :focus-visible { outline-color: white }`, about 15:1 on #002A3A | yes: outline is rgb(255,255,255) |
| RISK 4.1.3 static hints `#gut-hint` / `#guess-hint` | On each failed attempt the text is written to `#sr-status`, so repeats are announced again. `#gut-reason` gets aria-invalid plus aria-describedby to the hint. Untouched sliders get aria-invalid. | yes: same text set again after clearing |
| RISK 4.1.3 hidden status containers (gut-summary, sort-msg, mc-feedback, results-note) | role=status removed. Their messages are announced through `#sr-status`, with "Part N is now open below." added when a part unlocks. | yes: results text plus "Part 4 is now open below." |
| RISK 4.1.2 price cards stay operable-looking after lock | `aria-disabled="true"` on all cards at lock | yes |
| RISK 1.3.1/1.4.1 wrong MC option border-only | A wrong option gets aria-disabled, a sr-only "(not quite)" and a visible ✗ (`.mc-opt.wrong::before`). The right option gets a sr-only "(correct)". Once solved, every option is aria-disabled. | yes |
| RISK sliders name / "?" vs "0" / can't guess 0 | The aria-label was removed, so the visible `<label>` is the name. `aria-valuetext` is "Not set yet", then "N people" / "1 person". Arrow, Home, End, Page keys, pointerdown and change now count as touched, so Home at 0 registers a guess of 0. | yes: Home at 0 gives "0 people" and the display shows 0 |
| RISK 1.3.1 Part 4/5 textareas | aria-labelledby is the question number plus question text, and aria-describedby is the hint | yes |

Not changed: the dot animation timing (not an issue) and all teaching text. The only new visible text is the one-line `#guess-req` instruction. The ✗ glyph was added on wrong MC options.

---

# one-more-fluxuron — WCAG 2.1 AA keyboard click-through

**Flow:** Step 1 starts with a production table. You pick the first worker with diminishing returns (aria-pressed buttons), then press Check. Then "Show Total cost", "Show Total revenue", a profit textarea and "Show Profit" each add columns. Step 2 asks Yes/No for each of 6 workers, with feedback and a growing MR/MC table, then "See the pattern". Step 3 shows a summary table. Five Questions each have a "Show answer" reveal, then a score bar and "Start over".

**Keyboard-only completion:** Yes. I took the wrong-answer path on purpose (worker 2 for DMR, and "No" on worker 2 in Step 2), then completed everything and reset. No traps.
Script: `walk-one-more-fluxuron.mjs`. Output: `out-fluxuron.txt`.

Confirmed again: axe is clean in every state (after DMR, Step 2, during decisions, Step 3 + questions, all answers). At 320px, scrollWidth is 320. Tables scroll inside a focusable `.tbl-scroll` region, which is allowed for data tables.

This page manages focus well. It moves to the next button, the Step 2 heading, each "Worker N of 6" heading, the pattern callout, each answer box, and the Step 1 heading on reset. I never saw focus lost to `<body>`.

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| RISK | 4.1.3 | `#dmr-feedback` ("Not quite. Worker 2 adds six Fluxurons, which is more than the five that worker 1 added..."). | It is a polite live region, and in the same handler focus moves to `#cost-btn` ("Show the Total cost column"). The focus announcement may cut off the queued feedback. | Instead, focus the feedback container (it already has `tabindex="-1"`), or delay the focus move. Confirm with NVDA/VoiceOver. |
| RISK | 4.1.3 | `#dec-feedback` ("Right. Each of these Fluxurons sells for $21 and costs $12…" / "Not quite. …"). | The live region is filled, then focus moves to `#dec-next`, which is **inside** that live region. Some screen readers read only the button. | Put the feedback in its own live region outside the "Next worker" button row, or focus the feedback div. |
| RISK | 4.1.3 | `#score-bar` role=status ("5 of 5 answers viewed"). | `#score-num` already holds "5 of 5" in the markup. On completion, only `display` changes and the same text is set, so there is no DOM text change to announce. Focus has gone to the last answer box, so it is mostly harmless. | Start `#score-num` empty and set the text after `.visible` is applied. |
| RISK | 1.3.1 | Question textareas (`aria-label="Question N response"`). | The question text is not in the accessible name or description. | Add `aria-describedby` pointing at the `.q-text`. |
| PASS | 1.4.1 | Right/wrong feedback. | It starts with the text "Right." or "Not quite." The coloured left border is extra. The table "Peak profit" row has a text badge, negative profit has a − sign, and MR/MC rows have a "Worth it / Not worth it" text column. The chip highlight (`.chip-key`, goldenrod) for worker 4 is backed by the feedback sentence. | — |
| PASS | 4.1.3 | `#dmr-hint` "Pick a worker first." | role=alert, the text is set on each attempt, and it was observed. | — |
| PASS | 2.4.7 / 1.4.11 | Focus rings. | 3px `#007396` on white at 5.39:1. Answer boxes on dark-lake use a white inset outline at 15:1. Headings and callouts with `tabindex=-1` show a ring after keyboard use. | — |
| PASS | 1.1.1 | No SVG charts. | All data is in captioned tables with `scope` headers. | — |
| PASS | 2.2.1 | No timing. | — | — |

## Fixes applied (accessibility-fixes branch)

Verified with the updated `walk-one-more-fluxuron.mjs`, run keyboard-only end to end including reset (output in `out-fluxuron-fixed.txt`). axe is clean in all 6 states, scrollWidth is 320 at 320px in every state, and there were no console errors.

Shared mechanism: a new always-present `#sr-status` (visually-hidden, role=status) region with a clear-then-set `announce()` helper (100ms delay).

| Finding | Fix | Verified |
|---|---|---|
| RISK 4.1.3 `#dmr-feedback` live and focus moved at the same moment | The live role was removed. Focus now goes to `#dmr-feedback` itself (tabindex=-1, existing lake ring on white), so it is read in full. The next Tab reaches "Show the Total cost column". The "Pick a worker first." hint is announced through `#sr-status` (re-announced on repeat). The old `role=alert` on an `:empty{display:none}` element was removed. `#dmr-btn` is described by `#dmr-hint`. | yes |
| RISK 4.1.3 `#dec-feedback` contained the focused Next button | The Next button moved to a separate `#dec-next-row`, and the live role was removed. Focus now goes to `#dec-feedback` (tabindex=-1), and the next Tab reaches "Next worker" / "See the pattern". | yes, for all 6 decisions |
| (same pattern) profit feedback and pivot live regions while focus jumped to the Step 2 heading | Live roles removed. Focus goes to `#profit-feedback`, then the pivot note and Step 2 follow in order. | yes: Tab after it reaches "Yes, produce this set" |
| Column reveals were silent | "Total cost/revenue column added to the production record." is announced after focus moves to the next control | yes |
| RISK 4.1.3 score bar "5 of 5" preset | `#score-num` now starts empty and role=status was removed. On completion it is set, and "All 5 answers viewed. A Start over button is below." is announced. Reset clears it. | yes |
| RISK 1.3.1 question textareas | aria-labelledby is the question heading plus the question text | yes |

Not changed: focus handling that already worked (headings, pattern callout, answer boxes, reset), and all teaching text and visuals.

---

# optimize-your-wardrobe — WCAG 2.1 AA keyboard click-through

**Flow:** Part 1: choose Wardrobe A or B (aria-pressed), say why, and lock in. Part 2 shows a value table, then numeric Q1–Q3 with Check. A wrong answer gives a hint, and a second wrong answer shows the solution and fills in the answer. Q4 has a textarea and "Show answer", which reveals a comparison card and a "Your preference" callout. Part 3 has a socks range slider with a live budget status, a Show answer, and a numeric App 2 check that reveals the Indifference note and Part 4.

**Keyboard-only completion:** Yes. Paths tried: lock with nothing; Q1 empty, then wrong, then right; Q2 wrong twice (solution path); Q3 right with "$180" (the $ is stripped and accepted); Q5 wrong, then right; slider stepped 0→6 with arrows, plus End/Home/PageUp. No traps.
Script: `walk-optimize-your-wardrobe.mjs`. Output: `out-wardrobe.txt`.

Confirmed again: axe is clean in every state (Part 2, after Q1, Part 3, slider over budget, final). At 320px in the final state, scrollWidth is 320.

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 | Check buttons (`.check-btn`) when an answer is completed (correct, or the 2nd-wrong solution path), on Q1, Q2, Q3 and App 2. Also the Application 1 "Show answer". | The button disables itself and becomes "Done", and `activeElement` is `<body>` (checked at +300ms). After App 2 succeeds, the Indifference callout and Part 4 appear, and **the next Tab goes to `<body>`/end of page**. A keyboard or screen reader user gets no pointer to the new content. | Move focus to the feedback div (`tabindex="-1"`) or to the next question's input. After App 2, focus `#h2-p4` with the existing `focusHeading()`. |
| RISK | 3.3.1 / 1.4.1 | Q1 has two inputs (Wardrobe A / Wardrobe B). | With A=90 and B=100, the feedback is "Not quite. Add up the prices in each wardrobe…". It never says **which** box is wrong. The wrong box gets a 3px maroon border (`input.bad`) and the right box a dark-lake fill. `aria-invalid="true"` tells screen readers which one, but sighted users only have the styling. | Name the field in the feedback, e.g. "Wardrobe A isn't right yet", or add a text/icon marker beside each input. |
| RISK | 3.3.1 / 1.3.1 | Inputs marked `aria-invalid` have no `aria-describedby`. | Tabbing back into the field says "invalid entry" but not the hint. | Point `aria-describedby` at the card's `.feedback` id. |
| RISK | 4.1.3 | `.feedback` role=status divs (for example "Correct. $30 + $50 + $100 = $180…", "Not quite. Use what each item is worth…", "Enter a number in each box, then check again."). | The region starts out `hidden`, and `hidden=false` plus the text are set in the same tick, so the first message may not be announced. An identical repeat message is cleared and set synchronously, so it may not be read again. The same pattern applies to `#predict-hint` (hidden, static text). | Keep the status containers rendered (empty) from page load. Clear the text, then set it in a `requestAnimationFrame`/`setTimeout`. |
| RISK | 4.1.3 / 2.4.3 | `#pred-note` ("You chose Wardrobe A, but Wardrobe B gives you more satisfaction…") and `#ind-note` (Indifference). | Neither is live. Focus goes to `#compare` (a generic div with no role or name) for pred-note, and to `<body>` for ind-note. The personalised feedback is only found by reading on. | Give `#compare` `role="region"` + `aria-labelledby`, or focus pred-note. Make ind-note reachable through the focus fix above. |
| PASS | 4.1.2 / 4.1.3 | Socks slider `#socks`. | Labelled "Pairs of socks". `aria-valuetext` is "6 pairs of socks". `#socks-status` (polite) announces "$20 left in your budget." … "You've spent the whole $100." … "Over budget by $5. You can't afford this combination." The meter is aria-hidden and its information is in text. Over budget is shown in text, not only by maroon colour. The text says "Drag the fader", but the arrow keys work. | — |
| PASS | 1.4.1 | Choice selected state (✓ + fill + aria-pressed), `.feedback.good` (✓ + sr-only "Correct."), "Best use of $100" text tag. | — | — |
| PASS | 2.4.7 / 1.4.11 | Focus rings 3px `#007396` on white at 5.39:1. Input and button borders `#737373` at 4.74:1. `h2:focus`/`#compare:focus` have no outline, but they are programmatic focus targets, not controls. | — | — |
| PASS | 2.2.1 | No timing. | — | — |

## Fixes applied (accessibility-fixes branch)

Verified with the updated `walk-optimize-your-wardrobe.mjs`, run keyboard-only end to end through Part 4 (output in `out-wardrobe-fixed.txt`). axe is clean in all 5 states, scrollWidth is 320 at 320px in every state, and there were no console errors.

Shared mechanism: a new always-present `#sr-status` (sr-only, role=status) region with a clear-then-set `announce()` helper. It is cleared when focus moves to a final message, so stale "Not quite" text isn't left behind.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.3 Check buttons / Application 1 Show answer leave focus on body | `finishCheck()` focuses the card's `.feedback` (tabindex=-1), and the revealed Indifference note and Part 4 follow it in reading order. Show answer buttons focus the revealed `.answer`. Q4 now focuses the model answer `#a4`, followed by the comparison and the "Your preference" note. Before, focus skipped straight to `#compare` and past the model answer. | yes: Q1/Q2/Q3/Q5 → feedback, Tab → next question input; a4 and a-f1 focused |
| RISK 3.3.1/1.4.1 Q1 doesn't say which box is wrong | For multi-box cards the hint now names the box: "Not quite. Check Wardrobe A. Add up the prices…" | yes |
| RISK 3.3.1 aria-invalid without description | Every answer input is aria-describedby its card's feedback (`q1-feedback` and so on). Empty inputs now get aria-invalid too. | yes |
| RISK 4.1.3 hidden `.feedback` / `#predict-hint` status regions | role=status removed. "Not quite…" and "Enter a number…" messages, and the predict hint, are announced through `#sr-status` and re-announced on repeat. Correct and solution messages are read by focusing the feedback. `#predict-why` gets aria-invalid plus describedby to the hint, and `#lock-btn` is described by the prompt (3.3.2). | yes |
| RISK 4.1.3/2.4.3 `#compare` generic div, notes not reachable | `#compare` is now role=region "Consumer surplus comparison". Both notes are reached in reading order right after the focused content. | yes |
| (consistency) `h2:focus` / `#compare:focus` outline:none | Changed to `:focus:not(:focus-visible)`, so the Part 2 heading shows the lake ring after keyboard use | yes: outline is solid 3px rgb(0,115,150) |

Not changed: the "Drag the fader" instruction wording (teaching content, and the arrow keys work), plus the slider and its live status, which already passed.

---

# practice-consumer-surplus — keyboard click-through audit (WCAG 2.1 AA)

**Flow:** A warm-up price slider (`#ex-slider`, $1 to $11) updates a 5-row table, a total, and a note. Then 5 free-text numeric problems (`#in-0`..`#in-4`, each with Check answer; Enter in the input also checks). After 2 wrong tries a "Show the full solution" link appears. Then a reflection textarea with "Lock in my answer" (30 or more characters) that reveals a model answer. A score bar shows "N / 5" and has a Start over button. There are no charts; the only SVG is an aria-hidden icon in Start over.

**Keyboard-only completion:** YES. The slider (Arrow/Home/End/PageUp keys), all 5 problems (non-number, wrong, specific-wrong, 2nd-wrong leading to Show solution, and correct paths), the reflection (too-short and valid paths) and Start over were all driven with Tab, Shift+Tab, typing, Enter and Space. No keyboard trap. Script: `walk-practice-consumer-surplus.mjs`; raw log: `reports/raw-practice-consumer-surplus.log`.

Confirmed: the opening-screen axe scan is clean. axe was re-run after using the slider, after problem 1 correct and problem 2 solution, at the final state (5/5, reflection locked) and after Start over. **0 violations in every state.**

## Findings

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 Focus Order | Correct answer submitted with Enter in `#in-N`: the input disables itself while it has focus | `activeElement` stays `input#in-0 (disabled)`. The next Tab goes to **BODY**; a second Tab reaches `#in-1`. Users lose their place, and screen readers may say nothing. | After `input.disabled = true`, move focus with `fb.tabIndex=-1; fb.focus()` to the feedback, or to the next problem's input. |
| FAIL | 2.4.3 Focus Order | "Show the full solution" (`#sol-N`) hides itself (removes `.show`, giving display:none) while focused | After Enter, `activeElement` = `button#sol-0` with `offsetParent === null`, so focus is on an invisible element. The input and Check button are also disabled. | Move focus to `#fb-N` (add tabindex=-1) after revealing the solution. |
| RISK | 2.4.3 | "Check answer" (`#check-N`) and "Lock in my answer" (`#lock-btn`) disable themselves while focused | Focus stays on the disabled button. Tab does recover to the next control, but screen readers can lose context. For Lock, the revealed model answer comes **before** the next Tab stop and is never focused. | After locking, focus `#reflection-answer` (tabindex=-1). After a correct check, focus the feedback. |
| RISK | 4.1.3 Status Messages | Reflection model answer `#reflection-answer` appears after locking | It is not in a live region and focus is not moved to it. The only cue is the disabled button. | Focus the answer box, or give it role=region with a label and focus it. |
| RISK | 4.1.3 | `#lock-hint` ("Write at least a couple of sentences before locking in.") | It is `role=status aria-live=polite`, but its text is static from page load and only toggled from display:none to block. Live regions announce reliably on text changes, not on visibility changes. A second too-short attempt gives no change and no announcement. | Leave the hint empty, set `textContent` when validation fails (clear it first so repeats re-announce), and link it to the textarea with `aria-describedby`. |
| RISK | 4.1.3 | Slider total `#ex-total` ("Total consumer surplus $N") | It is not live. The live `#ex-note` only says who doesn't buy (for example "Carlos, Dana, Eli would pay less than this price…"), never the total. A screen-reader user moving the slider hears "$6" plus the note, but not the total, which is the main point of the explorer. | Include the total in the `#ex-note` text, for example "Total consumer surplus is $6. Carlos, Dana…". |
| RISK | 3.3.2 / 1.3.1 | Reflection textarea `#reflection` | It is named only by `aria-label="Reflection response"`. The prompt paragraph and the 30-character requirement (`#lock-hint`) are not programmatically associated. | Add `aria-describedby="lock-sub-id lock-hint"`. |
| PASS | 2.1.1 / 2.1.2 | All controls | Native range, text inputs, buttons. Enter and Space work and there is no trap. | n/a |
| PASS | 4.1.2 / 1.3.1 | Slider | `<label for>` "Price of a latte". `aria-valuetext` is updated to "$N" on every key press (checked with ArrowRight/Left, Home, End, PageUp). | n/a |
| PASS | 4.1.3 | Problem feedback `#fb-N` | `role=status aria-live=polite`. Text checked: "Enter a number Type your answer as a number of dollars, such as 12."; "Try again Not quite. Hint. …"; "Try again It looks like you counted Dana as -$1…"; "Correct …"; "Solution (the answer is $9) …". Score `#score-num` "5 / 5" is also live. | n/a |
| PASS | 1.4.1 | Correct and incorrect states | Text labels "Correct", "Try again" and "Solution" sit alongside the colour (dark-lake background for correct). Table "Buys?" column uses Yes/No text. | n/a |
| PASS | 2.4.7 | Focus indicator | Every Tab stop has a 3px solid #007396 outline (`:focus-visible`). `.money-input:focus-within` also adds an outline. | n/a |
| PASS | 1.4.11 | Non-text contrast | Slider track #737373 on white is 4.74:1. Focused input border #007396 is 5.39:1. The resting input border uses #737373 (4.74:1). | n/a |
| PASS | 1.4.10 | Reflow at 320×640 (final state) | `scrollWidth` = 320, with no overflowing elements and no inner horizontal scrollers. | n/a |
| PASS | 2.2.1 | Timing | Nothing is time-based. | n/a |
| PASS | 2.4.3 | Start over | Focus stays on the Start over button, which remains present. The score resets to "0 / 5", which is announced through the live region. | n/a |

## Fixes applied (accessibility-fixes branch)

Verification: re-ran `walk-practice-consumer-surplus.mjs` keyboard-only end to end. axe was clean in all 6 states, reflow at 320px passed in 4 states, there were no console or page errors, and focus never landed on `<body>`. Log: `reports/final-run-practice-consumer-surplus.txt`.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.3: correct answer via Enter left focus on the disabled input, so the next Tab went to body | `checkAnswer` now focuses `#fb-N` (feedback, `tabindex="-1"`) on a correct answer | yes: focus goes to `div#fb-0` with a 3px outline, and Tab then reaches `#in-1` |
| FAIL 2.4.3: "Show the full solution" hid itself while focused | `showSolution` focuses `#fb-N` | yes: focus goes to `div#fb-1` "Solution (the answer is $9)…" |
| RISK 2.4.3: Check / Lock buttons disable themselves | Check: focus moves to the feedback (above). Lock: focus moves to `#reflection-answer` (`tabindex="-1"`). Start over: focus moves to `h1#page-title` (`tabindex="-1"`) | yes |
| RISK 4.1.3: model answer not announced | It now receives focus | yes |
| RISK 4.1.3: `#lock-hint` static text, toggled by display | Hint starts empty and is always rendered (`:empty{margin:0}`, so no visual change). Text is written with a clear-then-set `announce()` (100 ms delay) on each failure. `aria-invalid` is set on the textarea | yes: text appears and is re-set on a repeat failure; aria-invalid=true |
| RISK 4.1.3: slider total not announced | `#ex-note` (live) now starts with a sr-only "Total consumer surplus $N." (the visible note text is unchanged) | yes: "Total consumer surplus $6. Carlos, Dana, Eli would pay less…" |
| Pattern 2: `#fb-N` was a live region inside a display:none box | Removed role/aria-live from `#fb-N`. Wrong, non-number and "solution now available" messages go through an always-present sr-only `#sr-live` (role=status) via `announce()`. Correct and solution results are read on focus. Inputs have `aria-describedby="fb-N"`, and `aria-invalid` is set for non-numeric input | yes: `#sr-live` "Try again. It looks like you counted Dana as -$1…"; aria-invalid true, then cleared |
| RISK 3.3.2/1.3.1: reflection textarea not tied to its prompt | `aria-labelledby="reflection-head"`, `aria-describedby="reflection-sub lock-hint"` | yes (axe clean) |

---

# sellers-problem-review — keyboard click-through audit (WCAG 2.1 AA)

**Flow:** A recap of 3 Fluxuron questions (textarea, then "Show the model response", which needs 8 or more characters; the next card unlocks after each), then "Continue to the mug studio". In the mug studio: hire 6 workers one by one, then pick the first diminishing-returns worker (aria-pressed buttons) and Check. Next, "Show the cost columns", then the "Make one more?" ladder (Make set / Stop here), then the revenue trap (pick Dev/Iris/same, Lock in, then a textarea and Show model response). Finally the summary: 4 textareas, "Build my summary card", then Download PDF, Copy card and Start over. The whole page re-renders through `innerHTML` and restores focus via `data-fk`. There are no charts; data is given in captioned tables.

**Keyboard-only completion:** YES, the whole flow end to end, including the empty-submit error paths (recap, DMR check with no pick, trap lock with no pick, trap textarea, summary build), a wrong DMR pick (Worker 3), a "stopped too soon" ladder path (13 mugs), Dev chosen in the trap, Copy, PDF and Start over. No trap. Script: `walk-sellers-problem-review.mjs` (`CLIP=1` grants clipboard permission). Raw logs: `reports/raw-sellers-problem-review.log` (clipboard granted) and `reports/raw-sellers-problem-review.clipdenied.log`.

Confirmed: the opening axe scan is clean. axe was re-run in 9 states (each recap reveal, 6 hired, DMR done, ladder stopped, trap done, summary built, final, after restart). **0 violations in every state.**

## Findings

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 Focus Order | Hire button (`[data-fk="hire"]`) after the **6th** hire | The button is re-rendered as disabled ("All six workers hired"). `renderAll()` skips refocusing disabled elements, so `activeElement` = **BODY**. The next Tab lands on the table wrapper above, and the new "Spot the turning point" card is below. | When `m.hired` reaches 6, set `focusAfter` to the new "Spot the turning point" h3 (tabindex=-1) or its first pick button. |
| RISK (conditional FAIL) | 2.4.3 | "Copy card" (`[data-fk="sum-copy"]`) when `navigator.clipboard.writeText` is rejected (the legacy path, likely inside a Coursera iframe without `allow="clipboard-write"`) | With clipboard permission denied (default headless), focus went to **BODY**: `legacy()` focuses a temporary textarea via `.select()` and then removes it. With permission granted, focus stayed on "Copy card". | Save `document.activeElement` before `legacy()` and restore it afterwards. |
| RISK | 4.1.3 Status Messages | Ladder "Make mugs X through Y" (`[data-fk="ladder-make"]`) | Each Make re-renders a new "Made. Extra cost $N, price $5" row, and the next set's "Extra cost of each mug $N". No live message is sent (`#live` still holds the stale "Worker 6 hired…"). Focus stays on the button, whose name changes to "Make mugs 4 through 7", so the new extra cost (the deciding number) is not announced. | Set `liveMsg` to something like "Mugs 1 through 3 made. Next: mugs 4 through 7, extra cost $3 each, price $5." |
| RISK | 3.3.1 / 1.3.1 | Validation hints `#hint-<textarea-id>` ("Add a quick answer first, even one sentence.") | They are `role=alert` and text is set on failure, so they are announced. They are not tied to the field (no `aria-describedby`, no `aria-invalid`). For the summary, 4 identical alerts fire at once and focus stays on "Build my summary card", so it is not clear which field is empty. | Add `aria-describedby="hint-id"` and `aria-invalid="true"` on empty fields, and move focus to the first empty textarea. |
| RISK | 1.4.1 Use of Color | `td.key` in the "Marginal product vs. marginal cost" tables (peak MP, lowest MC cells) | Marked only by a goldenrod tint and bold, and the highlight is not explained in text. (The `chip.key` highlight is described in text, "Starting with worker 4…", so it passes.) | Add visually-hidden text "(highest)" / "(lowest)" in the key cells, or a legend sentence. |
| RISK | 4.1.2 | Progress tracker done marker `<span aria-label="done"> ✓</span>` | `aria-label` on a generic span is prohibited and ignored by many screen readers, which will read "check mark" or nothing. Active step correctly uses `aria-current="step"`. | Use `<span class="visually-hidden">done</span><span aria-hidden="true">✓</span>`. |
| RISK (minor) | 3.3.2 | `#copy-status` PDF message: "…Use "Copy my summary" instead." | No control has that name; the button is "Copy card". | Change the text to "Use Copy card instead." |
| PASS | 2.4.3 | All other step changes | Focus is moved to the new content: model responses `#ans-rc-N` / `#ans-trap` (tabindex=-1 region "Model response"), `#mug-head` after Continue, `#fb-dmr`, `#ladder-head`, `#fb-ladder`, `#fb-trap`, `#compare-panel`, and `#main-title` after Start over. | n/a |
| PASS | 4.1.3 | Hire messages | `#live` (aria-live=polite) says "Worker 3 hired. This worker added 6 mugs, and 13 mugs are made in all." Stage label `#stage-label` is live ("Apply it to Iris's mug studio", "Build your summary", "Summary complete"). Copy/PDF `#copy-status` is live. Feedback blocks are not live but receive focus. | n/a |
| PASS | 1.4.1 | Right/wrong feedback | Text "Correct." / "Not quite." / "This stops too soon." / "That is the profit-maximizing quantity". The trap uses "Higher" text flags. Decision table uses Yes/No text. Ladder results use "Peak profit" / "Yours" badges and a − sign for negative profit. | n/a |
| PASS | 4.1.2 | Pick buttons | `aria-pressed` updates correctly (Worker 3=true, others false). Groups have `role=group` + aria-label. | n/a |
| PASS | 2.4.7 | Focus indicator | 3px solid #007396 outline on all 10 final Tab stops and on programmatically focused tabindex=-1 targets. | n/a |
| PASS | 1.4.11 | Non-text contrast | Enabled textarea border #737373 on white is 4.74:1. Reveal button border #800000 is 10.95:1. Pick button resting border #737373 is 4.74:1. (The #D9D9D9 borders appear only on disabled controls, which are exempt, and on decorative table wrappers.) | n/a |
| PASS | 1.4.10 | Reflow at 320×640 (final) | `scrollWidth` = 320. Four wide tables scroll inside `.tbl-wrap` (role=region, tabindex=0, aria-label), which is an allowed exception for data tables. | n/a |
| PASS | 2.2.1 | Timing | Nothing is time-based (the 3 s timeout only revokes the PDF blob URL). | n/a |

## Fixes applied (accessibility-fixes branch)

Verification: re-ran `walk-sellers-problem-review.mjs` keyboard-only end to end, with clipboard denied and with it granted (`CLIP=1`). axe was clean in all 9 states. Reflow at 320px passed after the hint, the summary hints and the final state (only the labelled `.tbl-wrap` regions scroll). There were no console errors and no focus loss. Log: `reports/final-run-sellers-problem-review.txt`.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.3: focus lost to body after the 6th hire | On the 6th hire, `focusAfter = 'dmr-head'` (new `h3#dmr-head tabindex="-1"` "Spot the turning point") | yes: focus goes to `h3#dmr-head`, and Tab then reaches "Worker 2" |
| RISK 2.4.3: Copy fallback lost focus | `legacy()` saves `document.activeElement` and restores it after removing the temporary textarea | yes: clipboard denied leaves focus on "Copy card" (was BODY) |
| RISK 4.1.3: ladder "Make" not announced | Sets `liveMsg`, for example "Mugs 1 through 3 made. Next, mugs 4 through 7. Extra cost of each mug $3, price of each mug $5." | yes |
| RISK 3.3.1/1.3.1: hints not tied to fields; 4 simultaneous alerts | Textareas get `aria-describedby="<prompt-id> hint-<id>"` and `aria-invalid` while empty (cleared on input). Hints use clear-then-set `announce()`. `.lock-hint:empty` is now `margin:0` instead of `display:none`, so the live regions are rendered from the start. Summary hints are no longer `role=alert`. A single `#live` message ("4 prompts still need an answer: Production, Costs, …") is sent and focus moves to the first empty prompt. Pick groups get `aria-describedby` for their hint | yes |
| RISK 1.4.1: `td.key` highlight only | Added visually-hidden " (highest)" / " (lowest)" | yes: "+10 (highest) \| $6 (lowest)" |
| RISK 4.1.2: tracker `<span aria-label="done">` | Now `<span class="visually-hidden">, done</span><span aria-hidden="true"> ✓</span>` | yes |
| RISK 3.3.2: "Copy my summary" text | Changed to "Copy card" in both PDF status messages. Status messages now use `announce()`, so repeats are re-announced | yes |
| Consistency | `[tabindex="-1"]:focus{outline:none}` changed to `:focus:not(:focus-visible)` | yes: all programmatic focus targets show the outline |

---

# survival-in-the-wilderness — keyboard click-through audit (WCAG 2.1 AA)

**Flow:** The user picks Option 1 or Option 2 (two large `aria-pressed` toggle buttons), types a reason (8 or more characters), and presses "Lock in this plan". This disables the options, textarea and lock button, enables "Reveal the full math", and fills the `#locked-summary` status. Reveal shows a comparison of 16 vs 32 goods plus a personalised note. Then come 4 open-response questions, each with "Show answer", which reveals a model answer. After all 4, a "4 / 4" score bar and Start over appear. There are no charts; the SVGs are aria-hidden icons, and the coloured "dots" are aria-hidden with text labels next to them.

**Keyboard-only completion:** YES. Paths covered: empty lock (error), option 1 picked with Space then switched to option 2 with Enter, too-short reason (error), valid lock, reveal, all 4 Show answer buttons (Enter and Space, including one with an empty textarea), and Start over. No keyboard trap. Script: `walk-survival-in-the-wilderness.mjs`; raw log: `reports/raw-survival-in-the-wilderness.log`.

Confirmed: the opening axe scan is clean. axe was re-run after selecting, after locking, after reveal, at the final state and after reset: **0 real violations.** One `color-contrast` hit on `#lock-btn` (2.85:1, bg #ba8e8e) appears only in the first ~150 ms after Start over. It is a mid-transition artifact (`transition: background 0.15s`), clean after 600 ms, and not a real failure.

**Note on aria-live:** the brief says this page has no aria-live regions. That is true literally, but it does use implicit live regions: `#lock-hint` is `role=alert` and `#locked-summary` is `role=status`. Answer and comparison feedback is delivered by **moving focus** to it (`#compare-wrap`, `#ans-N`).

## Findings

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| RISK | 2.4.7 Focus Visible | Programmatic focus targets `#compare-wrap` (role=region "Comparison of the two plans") and `#ans-0..3` (model answers) | CSS `[tabindex="-1"]:focus { outline: none; }`. Measured outline=none when focused after a keyboard activation (`:focus-visible` = true). Sighted keyboard users get no cue that focus has jumped; the next Tab continues from there. These are containers, not controls, so this is not strictly a 2.4.7 failure. | Replace with `[tabindex="-1"]:focus:not(:focus-visible){outline:none}`, or give the boxes a visible focus ring. |
| RISK | 4.1.3 Status Messages | `#lock-hint` "Pick an option above and add a quick reason before locking in." (`role=alert`) | The text is static from page load and only switched from display:none to block via `.show`. A second failed attempt changes nothing in the DOM, so there is **no re-announcement**. The same generic message is used for "no option" and "reason too short", so the specific error is not identified (3.3.1). | Set or clear `textContent` on each failure, with separate messages ("Pick an option first." / "Add a reason of at least a few words."), and add `aria-describedby` on the textarea. |
| RISK | 4.1.3 | Score `#score-num` "4 / 4" | The score bar appears after the last Show answer but is not live. Focus goes to the last model answer, so completion is not announced. This is low impact because the score is just "all done". | Add `role="status"` to `#score-num`, or include "All 4 questions completed" in a live region. |
| RISK | 4.1.2 / 2.4.6 | Option buttons `#opt1-card` / `#opt2-card` | The accessible name is the **entire card text**, including the 4-row specialty table, so each is about 60 words long. Selection is exposed correctly via `aria-pressed` (checked: true/false toggles). | Give each button `aria-labelledby` pointing to the opt-label and title spans, and `aria-describedby` pointing to the body text. |
| PASS | 2.4.3 Focus Order | Lock and Reveal | After lock, focus moves to "Reveal the full math" (newly enabled). After Reveal (which disables itself), focus goes to `#compare-wrap`. After Show answer (which disables itself), focus goes to `#ans-N`. After Start over, focus goes to `#opt1-card`. Focus is never lost to body. | n/a |
| PASS | 4.1.3 | Lock confirmation `#locked-summary` (`role=status`) | It is filled when locking: "Locked in. Option 2, Specialize and Trade. Your reason was "…"." | n/a |
| PASS | 4.1.3 | Comparison note / model answers | Not live, but focus is moved into the container. `#compare-note`: "You picked Option 2, and the numbers back you up. Specializing and trading produces 32 goods instead of 16…". Whether a screen reader reads the content or only the "Comparison of the two plans, region" name on focus should be confirmed with a real screen reader. | n/a |
| PASS | 1.4.1 | Selected option | Lake border and a 2px ring, plus a check badge (`display:flex` only when selected), plus `aria-pressed`. "Higher output" text badge on Option 2. Goods shown with text "Food ×2". | n/a |
| PASS | 1.4.11 | Non-text contrast | Unselected option border #737373 on white is 4.74:1. Selected border #007396 is 5.39:1. | n/a |
| PASS | 1.3.1 / 3.3.2 | Labels | `#reasoning` is labelled by `<label for>`. `#ta-N` are labelled by the question `<label for>`, with `aria-describedby` pointing to the hint. | n/a |
| PASS | 2.4.7 | Interactive controls | All 13 initial and 5 final Tab stops show a 3px #007396 outline. | n/a |
| PASS | 1.4.10 | Reflow at 320×640 (final) | `scrollWidth` = 320, with no overflow. | n/a |
| PASS | 2.2.1 | Timing | Nothing is time-based. | n/a |

## Fixes applied (accessibility-fixes branch)

Verification: re-ran `walk-survival-in-the-wilderness.mjs` keyboard-only end to end. axe was clean in all states, including immediately after Start over. Reflow at 320px passed with the hint shown and at the final state. There were no console errors and no focus loss. Log: `reports/final-run-survival-in-the-wilderness.txt`.

| Finding | Fix | Verified |
|---|---|---|
| RISK 2.4.7: `[tabindex="-1"]:focus{outline:none}` | Changed to `[tabindex="-1"]:focus:not(:focus-visible){outline:none}` | yes: `#compare-wrap` and `#ans-N` show a 3px #007396 outline after keyboard activation |
| RISK 4.1.3/3.3.1: static `#lock-hint`, one generic message | Hint starts empty and is always rendered (`:empty{margin:0}`). Each failure writes text via clear-then-set `announce()`. Messages are now distinct: "Pick an option above before locking in." / "Add a quick reason, at least a few words, before locking in." / both combined. `#reasoning` has `aria-describedby="lock-hint"` and `aria-invalid` | yes: repeat failure is re-set; "Add a quick reason…" shown when an option is picked; aria-invalid=true |
| Pattern 2: `#locked-summary` (role=status) was display:none when its text was set | `.show` is added first, and the text is filled 100 ms later | yes: "Locked in. Option 2, Specialize and Trade. Your reason was …" |
| Pattern 3: "Reveal the full math" is disabled until valid with no stated requirement | Added visible `#reveal-note` "Pick an option and lock in your plan to unlock "Reveal the full math."" (13px, #737373, right-aligned), linked with `aria-describedby`. Hidden after lock, shown again on Start over | yes |
| RISK 4.1.3: "4 / 4" score not announced | Always-present sr-only `#sr-live` gets "All 4 of 4 questions completed." | yes |
| Comparison read on focus | `#compare-wrap` gets `aria-describedby="compare-note"` | yes (axe clean) |
| RISK 4.1.2: very long option-button names | **Not fixed.** I tried `aria-labelledby` (label + title) with `aria-describedby`, but axe then reported `label-content-name-mismatch` (2.5.3 Label in Name, serious) on both buttons, because the visible text is no longer fully in the name. Reverted. The current long name contains the visible text, which is not a WCAG failure | n/a |

---

# the-120-problem ("The $120 Decision") — keyboard click-through audit (WCAG 2.1 AA)

**Flow:** Part 1 has a single textarea, "what would you buy with $120" (4 or more characters), and "Lock in my choice". Locking disables both and un-hides Part 2 (`section#part2`): a price and willingness-to-pay table, two buyer cards, and open-response Questions 2, 3, 4, 5 and 6 (textarea + "Show answer", which reveals the model answer). Part 3 has definitions and a final reflection textarea with no submit. There is no Start over, no charts and no SVGs.

**Keyboard-only completion:** YES. Paths covered: empty lock twice (Enter, then Space), valid lock, all 5 Show answer buttons (Enter and Space, including one with an empty textarea), and typing in the final reflection. No trap. Script: `walk-the-120-problem.mjs`; raw log: `reports/raw-the-120-problem.log`.

Confirmed: the opening axe scan is clean and the **opening screen** reflows at 320 px. axe was re-run with the hint shown, after Part 2 was revealed, and at the final state: **0 violations.**

**Note on aria-live:** there is no `aria-live`, but `#lock-hint` is `role=alert` (an implicit live region). All other feedback is delivered by **moving focus**: to `#part2-title` (h2, tabindex=-1) after lock, and to `#aN` (model answer, tabindex=-1) after each Show answer.

## Findings

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| **FAIL** | 1.4.10 Reflow | Whole page once Part 2 is revealed, at 320×640 | `scrollWidth` = **458** (opening screen is 320). `table { min-width: 440px }` inside `.tbl-wrap` should scroll on its own, but `main.page` (a flex column item with `margin: 0 auto`) shrink-wraps to its min-content width. This makes `main`, `#part2` and every card 442 px wide, so all of Part 2 and Part 3's body text needs horizontal scrolling. Offenders reported: `main#main.page`, `div.part-head`, `h2`, `div.card`, `div.items` (right = 458). | Add `main.page { width: 100%; min-width: 0; }` (or drop the nested `page` class from `<main>` and `#part2 > div`) so only `.tbl-wrap` scrolls. |
| RISK | 2.4.7 Focus Visible | Programmatic focus targets `#part2-title` (h2) and `#a2/#a3/#a4/#a6/#a7` | CSS `[tabindex="-1"]:focus { outline: none; }`. Measured outline=none after keyboard activation (`:focus-visible` = true). After Lock, the page smooth-scrolls to Part 2 with no visible indicator of where focus is. These are not controls, so this is not strictly a 2.4.7 failure. | Use `[tabindex="-1"]:focus:not(:focus-visible){outline:none}`, or give the targets a visible focus style. |
| RISK | 4.1.3 / 3.3.1 | `#lock-hint` "Write your answer before you lock in." (`role=alert`, toggled via `hidden`) | The text is static. The first failure un-hides it, which Chrome usually announces. A second failed attempt (Space) produces **no DOM change**, so there is no re-announcement. It is not linked to `#pick` (`aria-describedby` = null, no `aria-invalid`). | Clear and re-set `textContent` on each failure, and add `aria-describedby="lock-hint"` plus `aria-invalid` on `#pick`. |
| RISK | 2.4.3 | Lock button disables itself and becomes "Locked in" | Handled: focus moves to `#part2-title`, so it is not lost. Noted only because the disabled "Locked in" button can no longer be reached by Tab. | Optional: no change needed. |
| PASS | 2.4.3 | Show answer buttons disable themselves | Focus moves to the revealed `#aN` box. The next Tab continues to the next textarea. Focus is never lost to body. | n/a |
| PASS | 4.1.3 | Model answers | Not live, but focus is moved into them (for example the `#a2` text "Model answer The concert just isn't worth $100 to Omar…"). | n/a |
| PASS | 1.3.1 / 3.3.2 | Labels | Every textarea (`#pick`, `#q2`–`#q8`) has a `<label for>` with the question text. The table has a caption, `th scope`, and a labelled, focusable scroll region. | n/a |
| PASS | 1.4.11 | Non-text contrast | Textarea border #737373 on white is 4.74:1 (focused: #007396, 5.39:1). The `.tbl-wrap` border #A6A6A6 (2.43:1) is decorative and is not needed to identify the region. | n/a |
| PASS | 2.4.7 | Interactive controls | All Tab stops (3 initial, 8 final) show a 3px #007396 outline. | n/a |
| PASS | 2.2.1 / 2.3 | Timing / motion | Nothing is time-based. The 0.35 s fade-in is disabled under `prefers-reduced-motion`. | n/a |

## Fixes applied (accessibility-fixes branch)

Verification: re-ran `walk-the-120-problem.mjs` keyboard-only end to end. axe was clean in all 3 states. Reflow at 320px passed in all 4 states (initial, hint shown, Part 2 just revealed, final). There were no console errors and no focus loss. Log: `reports/final-run-the-120-problem.txt`.

| Finding | Fix | Verified |
|---|---|---|
| **FAIL 1.4.10**: page 458px wide at 320px after Part 2 | Added `main.page, #part2 > .page { width: 100%; min-width: 0; }`. The table now scrolls only inside the existing focusable, labelled `.tbl-wrap` (role=region "Prices and willingness to pay", tabindex=0) | yes: `scrollWidth` = 320 in every state; `.tbl-wrap` scrolls 440/286 |
| RISK 2.4.7: no outline on programmatic focus targets | `[tabindex="-1"]:focus{outline:none}` changed to `:focus:not(:focus-visible)`. Also `h2[tabindex]{outline:none}` changed to `h2[tabindex]:not(:focus-visible)`; this second rule was what suppressed the outline on `#part2-title` | yes: `#part2-title` and `#a2`–`#a7` show a 3px outline |
| RISK 4.1.3/3.3.1: `#lock-hint` static text toggled via `hidden` | Hint starts empty and is always rendered (`:empty{margin-top:-0.75rem}` cancels the card's flex gap, so no layout change). Each failure clears it and sets the text after 100 ms. `#pick` gets `aria-describedby="lock-hint"` and `aria-invalid` (cleared on a valid lock) | yes: text re-set on repeat; aria-invalid true, then null |
| RISK 2.4.3: Lock button disables itself | Already handled (focus moves to `#part2-title`); no change | n/a |

---

# two-economies: keyboard click-through audit (WCAG 2.1 AA)

**Flow:** Part 1 shows Economy A and Economy B as 8-person income grids. The learner writes two answers (each needs more than 5 characters) and presses "See what I missed". That reveals a $30k threshold: the cells gain Above/Below tags and the Continue button appears. Part 2 has two textareas, each with a "Show key idea" disclosure, then Continue. Part 3 has the theory text, a 4-option check for understanding (one attempt, then options lock) and a reflection textarea, then "Finish activity" leads to the done screen.

**Keyboard-only completion:** YES. Completed twice with Tab, Shift+Tab, Enter, Space and typing: once choosing the wrong CFU answer, once the right one. No keyboard traps. All controls are native buttons or textareas.

Script: `walk-two-economies.mjs`. Log: `out/two-economies.json`.

## Findings

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| RISK | 2.4.3 | CFU option buttons (`#cfuOptions .cfu-option`) after an answer is chosen | `checkCFU()` disables all 4 options, including the one that has focus. `document.activeElement` then becomes `<body>`. Chromium's next Tab still went to `#metacog`, but screen-reader virtual cursors may lose their place. | After disabling, call `document.getElementById('cfuFeedback').setAttribute('tabindex','-1')` and `.focus()`, or use `aria-disabled="true"` instead of `disabled` so focus stays on the button. |
| RISK | 3.3.2 | `#btnPart1`, `#btnPart2`, `#btnFinish` are `disabled` until text is entered | Disabled buttons are left out of the tab order (the opening Tab order was only `#q1a` and `#q1b`). Nothing tells the user that each answer needs more than 5 characters before the button works. | Add a visible hint such as "Answer both questions to continue", linked with `aria-describedby`, or keep the button enabled and show an inline error. |
| PASS | 4.1.3 | CFU feedback `#cfuFeedback` | It has `role="status" aria-live="polite"`. Wrong answer text: "Not quite. Efficiency is about total output, and Policy A builds more units overall. ..." Right answer text: "Exactly. Policy A maximizes total units produced, ...". Both would be announced. Option tags "Your answer", "Correct answer" and "Your answer. Correct." are added as text, so color is not the only cue. | none |
| PASS | 2.4.3 / 4.1.3 | Threshold reveal | Focus moves to `#thresholdReveal` (tabindex=-1). Cells get the aria-label "$10,000, below the $30,000 threshold" and a visible Above/Below tag. | none |
| PASS | 2.4.3 | Section changes (Continue, Finish) | Focus moves to `h2-1`, `h2-2` and `h2-3` ("Well done."). | none |
| PASS | 4.1.2 | "Show key idea" disclosure | `aria-expanded` toggles true/false with Enter and Space, and `aria-controls` is set. | none |
| PASS | 2.4.7 | All tab stops | `:focus-visible` gives a 3px solid #007396 outline when focused and none when unfocused. The headings and the reveal container (tabindex=-1) have no outline, which is acceptable because they are not controls. | none |
| PASS | 1.4.1 / 1.4.11 | Above/below cells | Below cells have a #D9D9D9 background, a maroon border and maroon icons, plus the "Below" text. Above cells have #002A3A icons on white plus the "Above" text. Color is not the only cue. | none |
| NOTE | 1.4.3 | `#ans2a` (key idea) | Axe reported a color-contrast failure (2.86 to 4.32:1) while the 0.25s fadeIn was still running. After a 1.5s wait the text was black on #D9D9D9 and axe found 0 violations. This is a test artifact, not a real failure. | none needed |
| PASS | 1.4.10 | Reflow at 320x640 | scrollWidth was 320 at the threshold-reveal state and at the done screen. | none |
| PASS | axe | Every state scanned: after reveal, Part 2, Part 3, after CFU right and wrong, done screen | 0 violations once animations had settled. | none |
| PASS | 2.2.1 | Timing | No time limits. The only timer is an 80ms delay before scrolling. | none |

## Fixes applied (accessibility-fixes branch)

Only `site/two-economies/index.html` was edited. Verified by re-running `walk-two-economies.mjs` keyboard-only with `REFLOW_EACH=1`, on both the wrong-answer and right-answer paths. In every state axe found 0 violations and scrollWidth at 320px was 320. There were no console errors. The Coursera script and robots meta are unchanged.

| Finding | Fix | Verified |
|---|---|---|
| RISK 2.4.3: focus dropped to `<body>` after the CFU answer | The options now get `aria-disabled="true"` instead of `disabled`, and `cfuDone` already ignores repeat presses. Focus stays on the chosen answer. CSS hover and cursor rules now cover `[aria-disabled="true"]`. | Yes. Focus stays on `.cfu-option.selected-wrong` / `selected-correct`. Pressing Enter again does not change the feedback. |
| 4.1.3 pattern: live region `#cfuFeedback` was `display:none` at load | `.cfu-feedback` is now always displayed. An empty box has zero padding and margin, so it is visually unchanged. A new `announce()` helper clears the text, then sets it 100ms later. | Yes. The feedback text is set after the box is shown, and the region is `role=status` / `aria-live=polite`. |
| RISK 3.3.2: disabled-until-valid buttons gave no instruction | Visible `.ready-hint` spans were added. "Answer both questions (at least 6 characters each) to continue." goes with `#btnPart1` and `#btnPart2`. "Answer the check for understanding and write your reflection (at least 6 characters) to finish." goes with `#btnFinish`. Each is linked by `aria-describedby` and hidden once its button is enabled. `.btn-row` now wraps. | Yes. Each hint shows at first, hides when its condition is met, and causes no 320px overflow. |
| Pattern: tabindex=-1 targets need a visible focus style | Removed `h2:focus, .threshold-reveal:focus { outline: none }`. The focus targets now use the same 3px #007396 `:focus-visible` outline. | Yes. `#thresholdReveal` and `h2-1`/`h2-2`/`h2-3` show a 3px solid outline when focused from the keyboard. |
| NOTE: contrast hit on `#ans2a` during the animation | No change needed. The axe helper now waits 450ms for animations to settle. | Yes, 0 violations. |

---

# who-sets-a-price: keyboard click-through audit (WCAG 2.1 AA)

**Flow:** There are 4 puzzles. In each, the learner picks a prediction (3 buttons, which lock after one is chosen). That un-inerts a "lab" with one range slider (two in puzzle 4) and a price meter. Moving each slider to both ends enables "What's going on?", which reveals a takeaway that echoes the prediction. "Next puzzle" then shows the next one. At the end come 2 open questions with "Show answer", a summary, a reflection with "Submit reflection", and "Start over".

**Keyboard-only completion:** YES. Completed end to end, including Start over, with Tab, Enter, Space, typing and the slider keys ArrowRight, End and Home. Sliders respond to arrows, Home and End. I used a mix of matching and non-matching predictions (P1 "Go up" is wrong, P2 "Low" is right, P3 "A little more" is wrong, P4 "Yes, somehow" is right) and both kinds of echo text were produced. No traps.

**On "no aria-live":** the source has no `aria-live` attribute, but the 4 hints `#h1` to `#h4` are `<span role="status">`, which is implicitly `aria-live="polite"`. Feedback is announced in three ways:
- Unlock hint: `role=status` changes to "Nice. Now see what's going on." This would be announced.
- Takeaway or explanation: focus moves to `#tN` (tabindex=-1, a generic div with no role or name). It would probably be read.
- Model answers and reflection answer: focus moves to `#qans-N` or `#reflect-ans`. These would probably be read.

Script: `walk-who-sets-a-price.mjs`. Log: `out/who-sets-a-price.json`.

## Findings

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| RISK | 2.4.3 / 4.1.3 | Prediction buttons `.predict .pick`, in all 4 puzzles | `onclick` disables all 3 picks, including the focused one, so focus falls to `<body>` (seen in every puzzle). The lab un-inerts silently. There is no announcement that the slider is now available, but `aria-pressed=true` stays on the disabled pick. The next Tab does reach the slider in Chromium. | After a pick, move focus to the lab (for example `lab.querySelector('.lab-intro')` with tabindex=-1, or the slider), or use `aria-disabled` instead of `disabled`. |
| RISK | 4.1.3 | Puzzle 4 people panel `#p-ana`, `#p-marco`, `#p-dev`, and `#mN-desc` meter descriptions | These update on every slider input, for example "Knows nothing about frost or fads. He just sees beans cost more, so he raises his latte price...". None of them are in a live region. Only the price is spoken, through the slider's `aria-valuetext`. Screen-reader users miss the core "Dev only sees the price" lesson unless they explore. | Wrap `.people` (or add a summary of it) in `aria-live="polite"` with debouncing, or add the Dev sentence to `aria-describedby` on the sliders. |
| RISK | 1.4.3 | Inactive labs `.lab[inert]` at `opacity: 0.45` | Before a prediction, the lab text (black at 45% opacity, about #8c8c8c on white, about 3.4:1) is visible but below 4.5:1. Axe does not flag it because the content is inert. This may count as an "inactive component" exemption, but it is instructional text. | Use opacity of at least 0.6 or a greyed color of at least 4.5:1, or hide the lab until it is unlocked. |
| RISK | 3.3.2 | `#r1` to `#r4` and `#reflect-btn` are disabled until a condition is met | The condition is explained in visible text ("Move the slider all the way across..."), which is good. But disabled buttons are not focusable, so the hint is not linked to them. The reflection's 8-character minimum is not stated. | Add `aria-describedby="hN"` to the reveal buttons and state the minimum for the reflection. |
| PASS | 4.1.2 / 1.3.1 | Range sliders | Each slider has an `aria-label`, and `aria-valuetext` updates on input, for example "Very rare, price $1,219 per kilogram", "Everywhere, price 10¢ per kilogram", "Frost damage, coffee beans cost $8.00 per pound". | none |
| PASS | 2.4.3 | Reveal, Next and Show answer | `reveal()` moves focus to `#tN`. `nextIx()` disables "Next puzzle" but first moves focus to the next `h2`. `showAnswer()` focuses `#qans-N`. Submitting the reflection focuses `#reflect-ans`. Start over focuses the first `.pick` ("Go up"). | none |
| PASS | 2.1.1 | Inert labs | Before a pick, Tab skips the inert lab entirely (the 4th Tab reached `<body>`). There is no hidden-focus problem. | none |
| PASS | 2.4.7 | Controls | All controls show a 3px solid #007396 outline under `:focus-visible`. Focus targets with tabindex=-1 have no outline, which is acceptable. | none |
| PASS | 1.1.1 / 1.4.11 | Meter bar `.meter-bar` | It is `aria-hidden`, and its value is in the `.meter-num` text and the slider valuetext. The fill is maroon on white inside a #737373 border, and the slider track is #737373 on white (4.7:1). | none |
| PASS | 1.3.1 | Question textareas | They are named by the question text through `aria-labelledby`. The reflection is named by `#reflect-q` and described by `#reflect-h`. | none |
| PASS | 1.4.10 | Reflow at 320x640, final state | scrollWidth was 320. | none |
| PASS | axe | 11 states scanned (each puzzle explored and revealed, questions, final) | 0 violations. | none |
| PASS | 2.2.1 | Timing | No timers or auto-advance. | none |

## Fixes applied (accessibility-fixes branch)

Only `site/who-sets-a-price/index.html` was edited. Verified by re-running `walk-who-sets-a-price.mjs` keyboard-only with `REFLOW_EACH=1`, plus `chk-wsp-dim.mjs`. In all 13 scanned states axe found 0 violations and scrollWidth at 320px was 320. There were no console errors. The Coursera script and robots meta are unchanged.

| Finding | Fix | Verified |
|---|---|---|
| RISK 2.4.3 / 4.1.3: focus dropped to `<body>` after a prediction pick, and the unlocked lab was not announced | Each `.lab-intro` now has tabindex=-1. After a pick, focus moves to it, so the lab's instructions are read. The picks stay natively `disabled`, which is correctly exposed and skipped by Tab. | Yes. In all 4 puzzles focus lands on `P.lab-intro` with a visible outline, and the next Tab reaches the slider. |
| RISK 4.1.3: puzzle 4 reactions and the meter descriptions were not announced | An sr-only `<p id="mN-live" role="status" aria-live="polite">` was added to each lab, empty at load. A debounced announcement fires 700ms after the slider stops, using the clear-then-set `announce()` helper. Puzzle 4 says "Coffee beans $X per pound. <change>." plus Ana and Marco only if their sentence changed, and always Dev. Puzzles 1 to 3 announce the meter description only when it changes. The live regions are reset on Start over. | Yes. For example `#m4-live`: "Coffee beans $4.00 per pound. About normal. Ana: Frost hit her trees… Marco: His stores are selling less coffee… Dev: Knows nothing about harvests or fads…". |
| RISK 1.4.3: locked labs at opacity 0.45 | `.lab` opacity changed from 0.45 to 0.75, which is still visibly dimmed. Added `.lab:not(.on) .person-role { color: black }`, because grey on grey could not reach 4.5:1 at any useful dimming. | Yes. With all labs un-inerted for measurement only, axe color-contrast found 0 violations. At 0.62, maroon labels were at 3.59:1. |
| RISK 3.3.2: reveal buttons and the reflection button had no linked instruction | `#r1`–`#r4` now have `aria-describedby="hN"` (the existing visible hint). Added a visible "Write at least 8 characters to submit." (`#reflect-req`) linked to `#reflect-btn` and hidden once the button is enabled. | Yes. |
| Pattern: unlock hint announcement | The "Nice. Now see what's going on." update now goes through `announce()`. | Yes. The `#hN` text is set and `role=status`. |
| Pattern: tabindex=-1 focus style | Removed `[tabindex="-1"]:focus { outline: none }`. | Yes. Takeaways, h2s and answer boxes show a 3px outline when focused from the keyboard. |

Not changed: the 3 prediction buttons still use `disabled` rather than `aria-disabled`, because they are already correctly exposed as unavailable and skipped by Tab, and focus is now moved deliberately. The tabindex=-1 takeaway divs have no role or name, but they are focused, which reads their content.

---

# widgetworks-vs-gadgetmakers: keyboard click-through audit (WCAG 2.1 AA)

**Flow:**
- Part 1: pick 1 of 4 prediction cards, write a reason (at least 8 characters) and press "Lock in", which reveals Part 2.
- Part 2: visit 3 tour stops (Land, Labor, Capital), each a toggle button that swaps a two-firm panel. Visiting all 3 reveals Part 3.
- Part 3: "Run the month" animates counters over about 2.7s. A results note then appears and table rows reveal 450ms apart, after which Part 4 appears.
- Part 4: 5 questions that unlock in sequence.
  - Q1 to Q3 and Q5: textarea, then "Show answer", then self-check checkboxes.
  - Q4: prediction buttons, reason and lock, then role=switch toggles that update the output. The first switch reveals the answer.
- Closing card with "Start over".

**Keyboard-only completion:** YES. Completed through the closing card with Tab, Shift+Tab, Enter, Space and typing. I exercised the error paths: locking with no choice, locking with a too-short reason, and an empty lock on Q4. Switches and checkboxes respond to Space and Enter. No traps. Start over breaks focus (see below).

Script: `walk-widgetworks-vs-gadgetmakers.mjs`, plus `chk-ww-restart.mjs`. Log: `out/widgetworks-vs-gadgetmakers.json`.

## Findings

| Severity | WCAG SC | What / where | Evidence | Suggested fix |
|---|---|---|---|---|
| FAIL | 2.4.3 | "Start over" `#restart-btn` | `init()` hides `#part4` and `#closing` while focus is on the button. `activeElement` becomes `<body>`, and the next Tab also lands on `<body>` (it leaves the document). Only Shift+Tab gets back to `#pred-lock`. The page scrolls to the top but focus does not follow. | At the end of the restart handler, call `document.querySelector('.pred-card').focus()` or focus a tabindex=-1 Part 1 heading. |
| RISK | 2.4.3 / 4.1.3 | "Show answer" `.reveal-btn` in Q1, Q2, Q3 and Q5 | The click disables the focused button, so focus goes to `<body>`. The model answer `.answer-box` appears with no focus move and no live region. The next question card and, after Q5, `#closing` also appear silently. Only `.sc-result` (role=status) text is inserted, and it is inside the box that just became visible, so it is unlikely to be announced. | Give `.answer-box` tabindex=-1 and focus it after revealing, as who-sets-a-price does, or keep focus on the button with `aria-disabled`. |
| RISK | 2.4.3 | "Lock in my prediction" `#pred-lock` and Q4 `.lock`; "Run the month" `#run-btn` | Each disables itself on success and focus goes to `<body>`. Part 2 and Part 3 appear without a focus move. After the run, the table and Part 4 appear about 2.7s later, and focus stays on `<body>`. | Move focus to the new part's heading (`#part2 .part-title` with tabindex=-1), to `#results-note`, or to the Q4 `.whatif` title. |
| RISK | 4.1.3 / 3.3.1 | Validation hints `#pred-hint` and Q4 `.hint-msg` | These are `role=status aria-live=polite`, but the text never changes. Only the `display` toggles from none to block, so whether it is announced depends on the browser and screen reader. A second failed attempt has no change, so it is definitely not re-announced. The textarea has no `aria-invalid` or `aria-describedby`. The hint text is "Pick a prediction above and add a quick reason before locking in." | Clear the hint and re-set its `textContent` on each failed attempt, add `aria-describedby` linking it to the textarea, and state the 8-character minimum. |
| RISK | 4.1.2 | Locked prediction cards `.pred-card.frozen` and `.mini-pred.frozen` | After locking, the cards are still enabled and focusable, with `aria-pressed` still exposed (disabled=false, no aria-disabled). Pressing them does nothing and gives no feedback. | Set `aria-disabled="true"` on the frozen cards (or `disabled`, keeping the selected one perceivable). |
| RISK | 4.1.3 | Tour panel `#tour-panel` `aria-live="polite"` | Each stop replaces the whole panel with about 300 characters in two columns, and all of it is announced at once. That is acceptable, but verbose. Part 3 appearing after the 3rd stop is not announced. | Optional: announce a short summary instead, or add "Part 3 unlocked" to a status region. |
| PASS | 4.1.3 | `#pred-summary` (role=status) | Announced "Locked in. One firm makes a little more (10 to 20 percent). "...reason..."". | none |
| PASS | 4.1.3 | `#results-note` (role=status) | Announced "You predicted a small gap. The real gap was much bigger. WidgetWorks made twice as many widgets as GadgetMakers. ...". The day counter `#run-day` and the `.rc` counts are not live, which is appropriate because it avoids chatter. | none |
| PASS | 4.1.3 / 4.1.2 | Q4 switches `button[role=switch]` | `aria-checked` toggles. The name is "Off/On + label". The visible "On"/"Off" text is aria-hidden, so it is not duplicated in the role state. `.wf-note` (role=status) announced "Same 50 workers, same building, and still 20 machines, but output rose by 2,000 widgets. New technology raised TFP." The tweening `.wf-out` number is not live, but the note covers it. | none |
| PASS | 4.1.3 | Self-check `.sc-result` (role=status) | After ticking a checkbox, announced "You covered 1 of 3 key ideas. ...". The checkboxes are wrapped in `<label>`, so they have names. | none |
| PASS | 1.1.1 | Graphics | Floor-plan SVGs have role=img with descriptive aria-labels. Worker and machine grids are `div role=img` labelled "7 of 10 worker groups busy and 3 waiting" and "20 older machines, 5 broken down". Run bars are aria-hidden, and the counts are text plus the table. | none |
| PASS | 1.4.1 / 1.4.11 | Status shown by color | Idle workers use a clock icon and broken machines a wrench icon, not just color. The TFP cells carry text ("High...", "Low..."). Run bars are #002A3A and #800000 on a #D9D9D9 track with a #737373 border, all at least 3:1. The switch's off track is #737373 on white (4.7:1). | none |
| PASS | 2.4.7 | All controls | All show a 3px solid #007396 outline under `:focus-visible`. | none |
| PASS | 2.2.1 / 2.2.2 | Run animation and staged table rows | About 5s in total, no time limit, and the animation is skipped under prefers-reduced-motion. | none |
| PASS | 1.4.10 | Reflow at 320x640, final state | scrollWidth was 320. | none |
| PASS | axe | 12 states scanned (error hint, each tour stop, after run, Q1 to Q3 answered, Q4 locked and switched, final) | 0 violations. | none |

## Fixes applied (accessibility-fixes branch)

Only `site/widgetworks-vs-gadgetmakers/index.html` was edited. Verified by re-running `walk-widgetworks-vs-gadgetmakers.mjs` keyboard-only with `REFLOW_EACH=1`, plus `chk-ww-restart.mjs` (run with and without prefers-reduced-motion). In all 13 scanned states axe found 0 violations and scrollWidth at 320px was 320. There were no console errors. The Coursera script and robots meta are unchanged.

| Finding | Fix | Verified |
|---|---|---|
| FAIL 2.4.3: Start over left focus on a hidden button | The Part 1 `h2.part-title` now has tabindex=-1 and is focused after `init()`. | Yes. Focus is on "Meet the two firms" and the next Tab reaches the first prediction card. The cards can be pressed again (aria-disabled is cleared on rebuild). |
| RISK 2.4.3 / 4.1.3: "Show answer" dropped focus and revealed the answer silently | `.answer-box` now has tabindex=-1 and is focused after it is revealed. | Yes, for Q1, Q2, Q3 and Q5. The next Tab reaches the self-check checkboxes. |
| RISK 2.4.3: Lock-in buttons dropped focus | Part 1: focus moves to the Part 2 heading (tabindex=-1). Q4: focus moves to `.wf-title` (tabindex=-1). | Yes. |
| RISK 2.4.3: "Run the month" dropped focus | `#run-btn` now uses `aria-disabled="true"` while the month runs (styled like disabled, and `ranMonth` ignores presses). When the run finishes, focus moves to `#results-note` (tabindex=-1, `role=status` removed to avoid a double read). | Yes. Focus stays on the button during the run, then moves to the results note. Re-pressing does nothing. Also checked with reduced motion. |
| RISK 4.1.3 / 3.3.1: validation hints only toggled display | `.hint-msg` is now always displayed and empty at load (`:empty` has no margin, so the layout is unchanged). On error, the text is set through clear-then-set `announce()`, with the requirement added: "(at least 8 characters)". The textareas now have `aria-describedby` pointing at the hint and get `aria-invalid="true"` while the reason is too short. Picking a choice or a successful lock clears both. | Yes. The hint is empty with height 0 at load, has its text after an error, and `aria-invalid` is true. A repeated error is re-announced through the clear-then-set. |
| RISK 4.1.2: frozen prediction cards still looked actionable | After lock-in, `.pred-card` and `.mini-pred` get `aria-disabled="true"`. | Yes. |
| RISK 4.1.3: tour panel was verbose and Part 3 appeared silently | Removed `aria-live` from `#tour-panel` (it was also `display:none` at load). Added an sr-only page-level `#sr-status` live region that announces a short summary, for example "Land, the floor. Same for both, 10,000 square feet. WidgetWorks: Work flows in a straight line. GadgetMakers: Paths crisscross the floor." On the 3rd stop it adds "Part 3, Run the month, is now available below." | Yes. |
| Pattern: live regions set at the moment they are shown | `#pred-summary` text is set 100ms after it is shown. `.wf-note` updates and `.sc-result` changes go through `announce()`. The initial `.sc-result` text is read as part of the focused answer box. Q4 now has an sr-only `.q-status`, which announces that the comparison, model answer and two extra switches have appeared. | Yes. |
