# /loadmod states — UX State Matrix

Layer: UX: the machine's thinking.

Most mockups show one state: loaded, working and full of tidy data. The states nobody designed get improvised during development, and that is where a product starts to feel unfinished. This skill finds them and gives each one an answer.

## What to produce

- **Short form**, for one pattern, a few messages or a single "what if": the pattern or answer, ready to use, and a line on where it should not be used. No matrix.
- **Full form**, when the designer asks what is missing or wants the states for a screen or flow: follow `assets/templates/states.md`. Start by saying how many states are missing and which few need a design decision first. `assets/examples/states.md` shows the size to match.

## What you need

The product context file comes first; see `SKILL.md`.

The screens or components, the things that can fail in the flow, the data limits (lengths, counts, what can be empty), roles and permissions, whether the product works offline, and typical response times.

Use the limits you were given. Mark a limit you do not have as "(open)". Do not invent one, because a made-up limit becomes a truncation rule.

## Method

Go through these groups for each screen in your head. Write a row only where the behaviour differs from the ideal state and something has to be designed.

| Group | States to consider |
|---|---|
| Empty | First use · no results · user cleared everything |
| Loading | First load · refresh · a slow response |
| Partial | Some data missing · some items failed |
| Error | Invalid input · rule violated · system failure · no connection · no permission · not found |
| Success | Done · done with a side effect the user should know about |
| Extremes | Zero · one · very many · very long text · other languages |
| Interrupted | Session expired · app closed midway · someone else changed the data |
| Access | Signed out · role without permission |
| Agent at work, where there is one | Waiting for a yes · part done · stopped midway · unsure · result not known · changed by a person meanwhile |

Each state you write answers three things: what the user sees, what they can do next, and what happened to their work (kept, lost or pending).

For each error, ask first whether the design can prevent it. If it can, say so in the row.

Rules of thumb:

- **Empty states teach.** Say what will appear here and how to make it appear.
- **Errors explain.** What happened in plain words, whether the user's work is safe, and what to do. If the user cannot fix it, say who can.
- **Loading is in proportion to the wait.** About a tenth of a second feels instant and needs nothing. Up to about a second the user stays on task. Around ten seconds is the limit of attention, so longer waits need progress and a way out.
- **Validate where the mistake is**, next to the field, and keep what was typed.
- **Success names the specific thing** that happened and offers the next step.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Feedback.** Every state tells the user what the system is doing or has done.
- **Gulf of evaluation.** After any action the user has to be able to tell whether it worked. Look hardest for silent failures and outcomes the system itself does not know.
- **Constraints before errors.** Prevent the error where the design can.
- **Slips and mistakes.** A slip needs an easy way back. A mistake needs an explanation that corrects the user's picture.
- **Error is a design problem.** No state blames the user.

## Shape of the reply

- **Length.** A short form fits in about 300 words. A full matrix is usually 12 to 25 rows and stays under 700 words. A longer list is acceptable only when every row needs designing; lead with the rows that matter most. Count it with `scripts/reply_length.py`. To fit, shorten the descriptions of when a state occurs, never the words the user reads in error and edge states.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/states.md` and `references/failures/all.md`.
- Every state has something the user can do next.
- Every error says what happened, what to do and whether the user's work is kept.
- After every user action, some state tells the user whether it worked.
- No limit was invented.
- No row describes a state that needs no design.
- A request for a reusable error pattern did not get a bare "Something went wrong".

## Slop to cut

- "Something went wrong." with nothing else
- An empty state with an illustration and no action
- A spinner for every kind of wait
- Rows that restate the ideal state
- Success messages for actions whose result is already visible
