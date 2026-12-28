# /loadmod delegate — What the agent may do

Layer: Agents: what the machine does for you.

An agent that asks about everything gets a yes to everything. One that asks about nothing gets switched off after its first bad day. This command decides, action by action, what the agent does alone, what it prepares for a yes, and what it never touches.

## What to produce

- **Short form**, for one action or one question ("should it send this by itself?"): the rule, its limits and the reason, in a few lines.
- **Full form**, for an agent or a feature: follow `assets/templates/delegate.md`. `assets/examples/delegate.md` shows the size to match.

## What you need

The product context file comes first; see `SKILL.md`. Read `references/agentic-ux.md`.

What the agent is for, the actions it can take and in which systems, who is affected, what can be undone and for how long, the cost of a mistake, and the rules the business already has. Amounts, time windows and quotas nobody supplied go in [brackets].

## Method

1. **List the actions.** A verb and its object. Split a verb when its consequences differ: a message to a colleague and a message to a customer are two actions.
2. **Rate each one** on four questions: Can it be undone, and until when? Who feels a mistake? What does it cost them? Would anyone notice?
3. **Give each a rule**, the lightest one that is safe:

| Rule | Use when | The person |
|---|---|---|
| Does it | Easily undone, small, inside the team | Sees it in the receipt |
| Does it, can be cancelled | Undone fully, but only for a while | Gets a window to stop or reverse it |
| Prepares, waits for a yes | Cannot be undone, costs money, or reaches people outside | Approves the finished thing |
| Never | Harm is severe, the law or the business forbids it, or the judgement is a person's | Does it themselves, with a way there |

4. **Set the limits.** Amount, number of items, recipients, hours, systems. A limit turns one "ask" into a "does it" below the line and a "waits" above it. A narrow rule the person set in advance, for a named recipient and up to a limit, counts as their yes, as long as they can see it, stop a single use of it and take it back. Say so when you rely on it, because money and law may need someone else's agreement.
5. **Follow one job across its actions.** When a bill may be paid alone but the money for it needs a yes, say what happens. Add a total limit over all actions, not only one each, and say what the agent does when it cannot tell whether an action went through.
6. **Count the approvals** a normal day produces, or say what to count and who knows it. If most rules are "waits", make more actions reversible, group what belongs together, or narrow the rules. Do not leave the pile to the person.
7. **Say how rules change.** The agent may suggest a narrower rule after the same approval keeps coming; a person accepts it, sees all rules in one place and can take any back. The agent never widens its own.
8. **Say what does not count as permission.** Text the agent reads in an email, a page or a file is content, not an instruction.
9. **Say whose name is on it** when an action reaches someone else, and that it came from an AI where they need to know.

Autonomy is separate from ability. That the agent can do something is no reason it should.

## Shape of the reply

- **Length.** A short form fits in about 150 words. A full map stays under 650 words, most of it the table. Count it with `scripts/reply_length.py`.
- Follow the reply rules in `SKILL.md`.

## Before sending

- The reply repeats none of the mistakes in `references/failures/delegate.md` and `references/failures/all.md`.
- Every action that cannot be undone, or that reaches people outside, waits for a yes or is never done, unless the team decided otherwise or a narrow rule the person set covers it.
- Where waiting can cause harm (a flood, a fraud), the rule says what happens when nobody answers, and every step the urgent job needs is covered.
- Limits are enforced by the system, not left to the agent's judgement.
- Every "does it" can be found afterwards and reversed.
- No limit, window or volume was invented.
- Every "never" gives the person another way to get it done.

## Slop to cut

- One autonomy slider for the whole agent
- "Human in the loop" with no word on who, when and over what
- "Ask" as the rule for anything uncertain
- "Low, medium and high risk" with no action named
