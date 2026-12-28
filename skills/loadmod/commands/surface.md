# /loadmod surface — Where the agent answers

Layer: Agents: what the machine does for you.

Asking in words does not mean the answer should be words. Nobody can check eighty prices in a chat bubble, and nobody needs a workspace to hear that a parcel has shipped. This command gives each answer the form that fits the job.

## What to produce

- **Short form**, for one answer ("card or canvas?"): the form, what is on it and why the nearest alternative loses.
- **Full form**, for an agent or a feature: follow `assets/templates/surface.md`. `assets/examples/surface.md` shows the size to match.

## What you need

The product context file comes first; see `SKILL.md`. Read `references/agentic-ux.md`.

What people ask the agent for, how many items an answer holds, what they do next with it, the devices, the screens the product already has, and the team's components.

## Method

1. **List the jobs**, in the words people would use, with what they do once they have the answer: know, choose, check, edit, compare, follow.
2. **Pick the form by what they do next**, starting from the top and stopping at the first that is enough:

| Form | Right for | Wrong for |
|---|---|---|
| Nothing, only the log | Routine work that went as agreed | Anything they must know or decide |
| Notification | One thing that needs them while they are away | Progress |
| Message | An answer, a question, a reason | More than a few items; anything to edit |
| Card in the conversation | One object or one decision: read it, act on it | Comparing many; work they return to |
| Existing screen, opened and filled in | A task the product already has a good screen for: its own table in a review state, its own form with the fields filled | Work that spans several screens |
| Canvas beside the conversation | Many items, comparing, long work, coming back, when no existing screen can hold it | A single yes or no; a second version of a table the product has |

3. **For each form say** what it holds, what the person can do on it directly without typing a sentence, and what remains when the conversation moves on.
4. **Make the risky case the hard one.** Settle what the request means before showing it (a new price or a sale price?), on the form itself. Rows with a problem start left out, and the button counts what is in. Where money or a message leaves, show whether it can be undone, block a repeat, and say what the form shows when the result is not known. A long change can be stopped.
5. **Connect the forms.** The same object looks and reads the same everywhere and has one state: approve it on the canvas and the card shows approved. Say how the person moves from one to the next and back.
6. **Keep a way without the agent.** What people know how to do in the product they can still do by hand.
7. **Settle what is fixed and what is generated.** Anything that commits money, messages or data uses the team's own components in the same place every time. Generated layouts are for exploring.
8. **Check the small screen and assistive technology.** Say what the canvas becomes on a phone. New content arriving does not move focus or scroll; it is announced once, when it is ready; everything works from the keyboard.

**Card or existing screen, for one precise change?** A card when the request already holds everything ("set it to 45") and a glance is enough to check it. The existing screen when the person still has fields to fill, or needs what is around them to decide.

A canvas opens because the person asked or agreed, never on top of what they were doing.

## Shape of the reply

- **Length.** A short form fits in about 150 words. A full reply stays under 650 words, and one code block with rough sketches may be added. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

- The reply repeats none of the mistakes in `references/failures/surface.md` and `references/failures/all.md`.
- No list longer than a few items lives in a message.
- Every approval sits where the thing being approved can be read in full.
- Nothing rebuilds in chat a screen that already works.
- Rows with a problem are out by default, and nothing can be sent or paid twice.
- Every form says what the person can do on it directly.
- The phone version is there.

## Slop to cut

- A chat panel added to the side of everything
- Sparkle icons as the only sign that something is AI
- Suggested prompts that fit any product
- A dashboard generated for a one-line answer
