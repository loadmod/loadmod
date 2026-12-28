# /loadmod oversee — How people stay in control

Layer: Agents: what the machine does for you.

The agent works while the person looks elsewhere. What they need is not every step: it is to know what it understood, to be able to stop it, and to see what really changed. This command designs the moments before, during and after, one agent or several.

## What to produce

- **Short form**, for one moment ("what does the approval show?"): that moment, with its words, ready to use.
- **Full form**, for a task or an agent: follow `assets/templates/oversee.md`. `assets/examples/oversee.md` shows the size to match.

## What you need

The product context file comes first; see `SKILL.md`. Read `references/agentic-ux.md`.

The task from request to result, what the agent may do alone (from `delegate`, or assumed), how long it runs, what can fail, what can be undone and until when, how the system confirms a change, and how many agents work at once.

## Method

Design these moments. Leave out those the task does not need, and say which.

| Moment | The person needs | Design |
|---|---|---|
| Before | To know it understood | The goal in one line, the assumptions it made, what it will not touch. Editable. Only for work that is long, costly or hard to undo |
| During | To leave, and to know when to come back | Progress in results ("52 of 86 checked"), not steps. What it is waiting for. Stop and correct, always in the same place |
| Asking | To decide without digging | What exactly, how many, the exceptions first, how long it stays valid while they are away, the effect, until when it can be undone. Buttons that name the action. No default yes |
| After | To see what changed | A receipt read from the system: done, not done, skipped and why; the choices it made unasked; undo |
| Later | To look back and adjust | A log a person can search, and the rules it works by |

Then walk the ways it goes wrong. Keep those that can happen in this task, the costly ones first, and name the rest in a line under what was left out. Write the words the person reads:

- **Part of it worked.** Say what did, what did not, and whether the rest is safe to run again.
- **Stopped midway.** Say what is already done and stays done, and offer to undo that or carry on.
- **It does not know whether it worked.** Say so, say what is being checked, and block a second try until it is known.
- **It is not sure.** Name the thing in doubt and the options. No percentages unless they mean something the person can use.
- **It was wrong.** What happened, what is being done, how to put it back. The person did not make this mistake.
- **It is stuck, or not allowed.** Who can unblock it. What it finished is kept.
- **Someone changed the same thing** meanwhile. Show both and let the person choose.

**When several agents work together**

- One voice speaks to the person and asks for decisions. The others can be shown as who did what.
- One queue holds everything that waits for them, most urgent first, across all agents.
- Requirements travel with the work. The merged result is checked against the original request before it is called done.
- When two agents disagree, the person sees the disagreement and what hangs on it, not the debate.
- Stop has a stated reach: this agent, or everything.

## Shape of the reply

- **Length.** A short form fits in about 200 words. A full design stays under 800 words, a good part of it the words people read. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

- The reply repeats none of the mistakes in `references/failures/oversee.md` and `references/failures/all.md`.
- The person can stop the work at every moment, and knows what stopping leaves behind.
- "Done" comes from the system, and partial success is never shown as success.
- The receipt names the choices the agent made unasked.
- Every approval shows the thing itself, the count and whether it can be undone, in words next to the button.
- If only part of the work can be approved now, the reply says when and how the rest is approved, and the count always shows the whole ("[7] of 9").
- Things that depend on each other are not committed so that one failing leaves the person stuck with the other.
- Time limits, undo windows and counts nobody supplied are slots, in the sample words too: "[18] of 24 planned" when only the 24 is known.

## Slop to cut

- "Thinking…" with nothing behind it, and a stream of steps nobody asked for
- "All done!" with no receipt
- "Are you sure?"
- Approve and Reject on something the person cannot see
- An agent that says it is sorry, excited or happy to help
