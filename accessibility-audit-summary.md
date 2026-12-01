# Econ4Everyone interactives: WCAG 2.1 AA audit

Audited 2026-11-30 against the activity files built into `site/` (17 activities plus the index page).

## Status after the `accessibility-fixes` branch

Every FAIL below has been fixed in `site/<activity>/index.html`, along with nearly every RISK. Re-testing found:
- Each activity can still be completed keyboard-only, start to finish.
- axe-core reports 0 violations in every state reached.
- Every page is 320px wide with all steps shown.
- There are no JavaScript errors.

Each page's fixes, and the few items deliberately left unchanged, are listed in `accessibility-audit-details.md` under "Fixes applied".

Visible changes the researchers should approve:
- **fluxuron-factory-diminishing-returns:** a "Time limit" choice (10 seconds by default, 30 seconds, or no limit) before the build round. This is for WCAG 2.2.1 Timing Adjustable.
- **closed-for-the-holiday:** the locked step is now greyed out instead of faded, and the day grid has 2 columns on narrow screens.
- Short visible instruction lines next to buttons that stay disabled until an answer is written (several pages). Examples:
  - lemonade-stand: a slider note
  - survival-in-the-wilderness: a note about unlocking the math
- **lemonade-stand:** a ✗ on wrong multiple-choice picks.
- **optimize-your-wardrobe:** the Q1 "Not quite" message names which box is wrong.

Siteimprove (the CDA's scanner) was also run using its open-source engine, Alfa. Its remaining findings are AAA criteria or best-practice rules, not WCAG 2.1 AA requirements:
- AAA: target size (2.5.5), enhanced contrast (1.4.6), visual presentation (1.4.8)
- Best practice: no skip link, italic or uppercase paragraphs, heading order

The one exception was "Text not included in an ARIA landmark". That is best practice too, but it was fixed: every page now has a `<main>` landmark containing all its content, and screenshot comparison showed no visual change. The disabled "What's going on?" buttons on who-sets-a-price were also darkened so Siteimprove stops flagging them.

Still needed: a check with a real screen reader (NVDA or VoiceOver). The announcements were verified by inspecting live-region text, not by listening to speech.

These fixes were made to the built pages, not to the original zips. If the activities are updated and re-exported, the fixes need to go into the source versions too.

---

## Method

- An automated axe-core scan (WCAG 2.1 A and AA rules) ran on every page's opening screen. It was re-run in every state reached during a walkthrough.
- Each activity was completed with the keyboard only (Tab, Shift+Tab, Enter, Space, arrow keys) in headless Chromium. Wrong-answer and right-answer paths were both tried.
- At each step we checked:
  - where keyboard focus went
  - whether feedback would be announced to screen-reader users
  - charts and colour use
  - form labels
  - reflow at 320px width
- **Not done: testing with a real screen reader** (NVDA, JAWS or VoiceOver). Findings marked RISK need that confirmation.

## Verdict

**Not yet WCAG 2.1 AA conformant.** The foundations are strong:
- Every activity can be completed with the keyboard alone, and none has a keyboard trap.
- Controls are native buttons and sliders with visible focus rings.
- Charts have text alternatives.
- Colour is almost never the only cue.
- Reduced motion is respected.
- axe found no violations in any state.

The failures are mostly **one repeated pattern**: focus management when a button disables or hides itself. It can be fixed with the same small change on every page.

## Problems that recur across many pages (fix these once, everywhere)

1. **Focus is lost when a button disables or hides itself.** This is 2.4.3 Focus Order. It happens on 13 of 17 pages, on buttons like "Lock in", "Check", "Show answer", quiz options and "Hire". Focus falls to the page body, and screen-reader users lose their place. Sometimes the next Tab skips newly unlocked content. "Start over" is the worst case on 5 pages: after pressing it, the next Tab leaves the page entirely.
   *Fix:* after the action, move focus to the new content or the next control (`el.focus()` with `tabindex="-1"` on non-controls). Alternatively, use `aria-disabled="true"` instead of `disabled` so the button keeps focus. After "Start over", focus the first heading or control.
2. **Messages are not announced reliably.** This is 4.1.3 Status Messages, and it appears on nearly every page. Validation hints have fixed text and are only shown or hidden, so a repeated error is never re-announced. Live regions are also hidden and then filled in the same step, which screen readers often skip.
   *Fix:* keep live regions visible in the page and empty from the start, then set their text. To re-announce the same message, clear it and set it again after a short delay (about 100ms). Link hints to their fields with `aria-describedby` and `aria-invalid`.
3. **Disabled "Continue"/"Check" buttons with unstated requirements.** This is 3.3.2. The buttons stay disabled until a textarea has more than N characters. Tab skips disabled buttons, and the requirement isn't written anywhere.
   *Fix:* state the requirement ("Write at least a sentence to continue"), or keep the button enabled and explain what's missing when it's pressed.
4. **Question textareas are labelled only "Question N response".** This is 1.3.1, minor. *Fix:* point `aria-labelledby` or `aria-describedby` at the question text.

## Clear failures by page

| Activity | Clear failures (FAIL) |
|---|---|
| candy-market | none (RISK items only) |
| closed-for-the-holiday | 1.4.10: the calendar makes the page 361px wide at 320px. 2.4.3: focus lost on Check, Lock, sort, Show answer and Start over. 2.5.3: day-button labels don't match the visible text |
| community-pantry-scarcity | 2.4.7: sliders have no focus indicator (`input[type=range]{outline:none}`). 4.1.3: errors and slider results aren't announced. 2.4.3: focus lost repeatedly. 1.3.1: the comparison table marks "best" only with shading and has no header scope or caption |
| crackle-and-glow | 1.4.10: the "Marketing" label overflows at 320px. 2.4.3: after Lock in, Tab skips the newly enabled comparison button; focus lost on Show answer and Start over. 4.1.3: the comparison result isn't announced |
| craft-fair | none (RISK items only) |
| empiricism-education-and-earnings | 2.4.3: focus lost after choosing a quiz option |
| fluxuron-factory-diminishing-returns | 2.4.3: focus lost on every hire (with motion on), on the timer, sort, Lock, Show answer and Start over. Also a judgement call on the fixed 10-second build round (2.2.1) |
| lemonade-stand-sellers-problem | 2.4.3: focus lost on every Part 2 sort row. 1.4.11: the "Start over" focus ring is 2.8:1 on the dark background |
| one-more-fluxuron | none (RISK items only) |
| optimize-your-wardrobe | 2.4.3: focus lost on the Check buttons; new Part 4 content isn't reachable in order |
| practice-consumer-surplus | 2.4.3: focus lost when a correct answer disables its input, and when "Show the full solution" hides itself |
| sellers-problem-review | 2.4.3: focus lost after the 6th hire |
| survival-in-the-wilderness | none (RISK items only) |
| the-120-problem | 1.4.10: once Part 2 appears, the whole page is 458px wide at 320px (`table{min-width:440px}`; fix: `main.page{width:100%;min-width:0}`) |
| two-economies | none (RISK items only) |
| who-sets-a-price | none (RISK items only) |
| widgetworks-vs-gadgetmakers | 2.4.3: "Start over" sends focus out of the page |
| index page | none |

Detailed per-page findings, with evidence and a one-line fix for each, are in `accessibility-audit-details.md`.
