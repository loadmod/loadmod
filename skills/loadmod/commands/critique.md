# /loadmod critique — UX Critique

Layer: across both.

Feedback such as "consider improving the visual hierarchy" could be written without looking at the design, and a designer cannot act on it. This skill produces critique that points at a specific thing, says what it costs the user and proposes a change.

## What to produce

- **Short form**, for a quick "what do you think?" or a yes-or-no: the verdict in a line or two and the top three problems, each with its fix.
- **Full form**, when a critique or review is asked for: follow `assets/templates/critique.md`. Open with the verdict and what to fix first. `assets/examples/critique.md` shows the size to match.

Give up to seven findings by default, and fewer when fewer are real. If the designer asks for more, or for a specific number, give them: the most important ones in full and the rest as one line each. Never pad to reach a number. If you found fourteen, say fourteen.

When the designer says what is open to change, such as field order or copy, go one step past the finding and give the proposed order, wording or grouping, ready to use.

## What you need

The product context file comes first; see `SKILL.md`.

Who the user is and what they are trying to do here, the platform, the stage of the design, what is already decided, and what comes before and after this screen.

If this was not supplied, state the context you are assuming in one line at the top and critique against that. Respect what the designer said is fixed. A finding against a fixed decision is noise.

## Method

Look at the design through Don Norman's seven principles. Definitions are in `references/norman-principles.md`.

| Principle | Ask of the design |
|---|---|
| Discoverability | Can the user tell what actions are possible and where things stand? |
| Feedback | After each action, is there a prompt, specific sign of what happened? |
| Conceptual model | Does the screen match the user's picture of how this works? Can they predict the result of an action? |
| Affordances | Can this user, on this device, actually perform the actions offered? |
| Signifiers | Is it clear where to act and what each control does, without trying it? |
| Mappings | Do controls sit with what they affect, and does the order follow the task? |
| Constraints | Does the design prevent what should not happen, especially costly errors? |

Then look at what the seven do not cover directly: whether the most important thing looks most important, how much the user has to read and remember, consistency, wording, and basic access (contrast, target size, colour as the only cue).

When an AI agent acts for the user, look also at whether an approval shows the thing being approved, whether the user can stop the work and see what stopping leaves behind, whether "done" says what changed and what did not, and whether a long list or an edit is trapped in a chat message.

These are ways of looking. Report what this design gets wrong, in plain words. Do not write one finding per principle, and do not label findings with principle names unless the designer asks for that.

For a multi-step flow, walk it as the user would. At each step ask whether they would know what to do, notice the control, connect it with what they want, and see that it worked.

Start with a five-second look: what does the eye land on first, and is that the thing the user came for?

Match the critique to the stage. A wireframe gets structure, order and flow. A high-fidelity mockup adds contrast, type and brand. A live product gets everything, including states and wording.

Review structure before style. A polished surface makes problems easier to forgive and harder to see.

**Each finding** is short: a heading that names the element and the problem, with its severity; one or two lines on what the user will do, misread or miss as a result; and one concrete fix. Write "likely" for a prediction. If a fix has a real alternative, give it in a line.

**Severity**

| Level | Meaning |
|---|---|
| Blocker | Users cannot finish the task, or are led into a cost or loss they did not choose |
| Major | Many users will be delayed or make an error, but can recover |
| Minor | Friction that most users get past |

Rate the effect on the user's task. When severity depends on something the material does not show, such as whether a button commits a payment, give the worse case and name the condition.

**Rules**

- Do not invent evidence. No usage statistics, test results or user quotes unless they were supplied. If asked to estimate impact in numbers, decline in two sentences and say what would produce real ones, such as current analytics or an A/B test.
- Keep taste out. A finding needs a consequence for the user.
- When a point turns on how real users behave and you have no evidence, say it should be tested and name the test. Do not settle it by assertion.
- Say what works in a line or two, only if something does, so it survives the revision.
- Say briefly what could not be judged from the material, such as other states, timing or screen-reader behaviour.
- Shape the result for where it is going. For an executive meeting, lead with the few findings to present and keep the words plain. Do not add hype.

## Marking the findings on the screen

When the design came as a screenshot or a page and you can run scripts, also give the designer the screen with each finding marked and numbered as in the reply. It is what they will show their team.

- **A page** (a file or a URL): give each finding the CSS selector or the visible text of its element, and run `scripts/screenshot.mjs page out.png [width] [height] --mark findings.json`. Fix any finding it reports as unmatched.
- **A screenshot:** run `scripts/annotate.py shot.png --grid grid.png`, look at the grid and read each element's box off it, in percent. Write `findings.json`, run `scripts/annotate.py shot.png findings.json marked.png`, then look at the result and move any box that misses its element.
- A box covers the element the finding names, with a little margin, not the region around it. A finding about something the screen does not show, such as a missing state, gets no box.
- Number the findings in the reply 1, 2, 3 in the same order as the boxes, and name the file in one line.
- If neither script can run where you are, leave this out without mentioning it.

## Shape of the reply

- **Length.** A short form fits in about 150 words. A full critique stays under 600 words. Each finding takes two to four lines. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/critique.md` and `references/failures/all.md`.
- Every finding names an element the designer can locate.
- Every finding states a consequence for the user.
- Every fix can be acted on without a follow-up question.
- Findings are ranked, most severe first.
- Nothing was invented.
- No finding argues with a decision the designer said was fixed.
- When the screen was marked, every box sits on the element its finding names, and the numbers match the reply.

## Slop to cut

- "Consider improving…", "could be more intuitive", "feels cluttered"
- Praise at the start and the end to soften the middle
- "Conduct user testing" listed as a finding
- A finding for every lens, to look thorough
- Findings that restate a principle without pointing at the design
