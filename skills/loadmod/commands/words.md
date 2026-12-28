# /loadmod words — UX Content Design

Layer: UX: the machine's thinking.

Interface text is how a product explains itself. Left to defaults it turns into marketing voice on buttons and apology on errors. This skill writes copy that tells the user what this is, what happens next and what to do now.

## What to produce

- **Short form**, for one string such as a label or an error message: the line. Add at most two alternatives with when each fits, the one fact that has to be confirmed before it ships, and one line on a risk such as translation if there is one. No tables.
- **Review form**, for existing copy: a table with the current text, the proposed text and the reason.
- **Full form**, for a screen or a flow: follow `assets/templates/words.md`. The copy comes first, screen by screen, ready to place. `assets/examples/words.md` shows the size to match.

## What you need

The product context file comes first; see `SKILL.md`.

The screens and their states, any brand voice guidance, the words users use for the main things, length limits, the languages it will be translated into, and the facts the messages depend on (amounts, time limits, policies).

Use the voice guidance you were given. If there is none, write plainly and say so in a line. Do not produce a voice chart unless one is asked for.

When a message depends on a fact you do not have, write the most likely wording with the fact in [brackets] and list it under "To confirm". Do not leave a sentence unfinished.

## Method

1. **Fix the terms first.** One word per concept, used everywhere. If a thing is an "appointment" on one screen, it is not a "booking" on the next. Note only the terms that could drift.
2. **Write the copy, screen by screen and state by state.**
3. **Check each piece** against the rules below.
4. **Read the flow's copy in screen order** and look for repeated phrases and changed terms.

Rules for each kind of copy:

- **Buttons and links** say what happens when pressed, as a verb plus an object: "Confirm new time", not "Submit" or "OK". Platform-standard labels such as "Done", "Back" and "Try again" are fine where the object is obvious from the screen.
- **Headings** name the screen or the task. They are not greetings.
- **Help text** appears before the mistake, next to the thing it explains.
- **Errors** say what happened, what it means for the user's data or money, and what to do. They do not blame the user.
- **Empty states** say what will appear here and how to make that happen.
- **Confirmations** state the specific result with its specifics: the date, the amount, the name.
- **Numbers and dates** are written out with their units.
- **Plain language** throughout: short sentences, common words, one idea per sentence. For a message or a screen of copy, check the reading level with `python3 scripts/readability.py --target 6 "text"`. Aim for grade 6 or lower for the general public, about 10 for professional tools and about 12 for technical audiences. The grade is for English only. For copy in any other language add `--lang` with its code, such as `--lang el`: the script then gives sentence lengths and no grade, and you check plain language by reading it: one idea per sentence, everyday words, nothing that needs a second reading. Never quote a grade for copy that is not English. If you cannot run code, keep sentences under about 15 words.
- **Copy that works without the visuals.** A label, a link or a status message has to make sense when read aloud on its own, because that is how a screen reader delivers it.

When the brand voice is playful, keep the play out of the part that carries the facts. A joke about a failed payment at the user's expense costs more than it earns.

For translated products, avoid idioms and wordplay, do not build sentences from fragments, and leave room for text to grow by about a third from English.

## Norman's principles as working tools

Use these to think. Write the result in plain words. Definitions are in `references/norman-principles.md`.

- **Signifiers.** A label has to let the user predict the result before they press.
- **Conceptual model.** Two words for one thing make users wonder whether there are two things.
- **Feedback.** A message after an action says what happened and how things stand now.
- **Knowledge in the world.** Put the instruction where the user needs it, when they need it.
- **Error is a design problem.** When copy has to explain a confusing design, say that the design is the thing to fix.

## Shape of the reply

- **Length.** A short form fits in about 120 words. A full form stays under 650 words: the copy takes the space it needs and the commentary stays small, a reason only where the wording is not obvious. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

Check these yourself. Fix what fails. They do not appear in the reply.

- The reply repeats none of the mistakes in `references/failures/words.md` and `references/failures/all.md`.
- Every button says what it does, or is a platform-standard label in a clear context.
- Every error says what happened, what it means and what to do.
- One term per concept, throughout.
- Every bracketed fact is listed under "To confirm".
- Nothing exceeds a stated length limit.
- No message blames the user.
- Messages meet the reading level for the audience. Copy that is not English carries no grade.

## Slop to cut

- Words that could describe any product: seamless, effortless, powerful, elevate, unlock, supercharge, empower, streamline
- "Oops!", "Uh-oh", "Whoops"
- "Simply" and "just", which tell users a task is easy right before it is not
- "Welcome to your dashboard"
- "Get started" on a button that starts nothing specific
- "Learn more", "Click here", "Submit" as labels
- Exclamation marks for routine events
- An AI agent that is sorry, excited or "happy to help", or that says "Done" without saying what changed
- "Please note that", "In order to"
