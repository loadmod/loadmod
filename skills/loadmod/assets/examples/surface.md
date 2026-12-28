# Example: where the agent answers

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** The same front-desk agent. Receptionists use a desktop with the diary always open; the front desk lead also checks from a phone. Existing screens: day diary, patient file, message history. They ask it things like "who can take Friday 10:00?", "move Mrs Adler to next week", "a clinician is ill tomorrow, sort it out". About 24 patients per clinician per day.

---

# Where it answers: front-desk agent

**In short:** Most answers are one card next to the diary. A clinician's sick day is not a conversation: it is 24 patients to move, and it gets a canvas. The diary itself stays as it is and remains the fastest way to move one appointment by hand.

## Form by job
| The person says | Then they | Form | On it | Direct actions |
|---|---|---|---|---|
| "Is Dr Weiss in on Friday?" | Know | Message | One line, with a link to that day in the diary | Open the day |
| "Who can take Friday 10:00?" | Choose one | Card | Up to three patients who asked for an earlier time, with their current time | Offer to one; see all in the diary |
| "Move Mrs Adler to next week" | Check, approve | Card | Old time, new time, clinician, the text she will get | Change the time; edit the text; Move and send |
| "Change her phone number" | Edit precisely | Existing screen | Her file, opened at the phone field | Edit and save as always |
| "Dr Weiss is ill tomorrow, sort it out" | Compare, edit many, come back | Canvas | 24 patients: current time, proposed time, why; the ones with no good time first | Change any row; leave one out; send in groups |
| Nothing: a patient has not answered | Decide | Notification | Who, and what is waiting | Open the card |

## How the forms connect
A row on the canvas is the same card as in the conversation, with the same wording and state. Approve a move in either place and it shows as moved in both, and in the diary. The conversation keeps a one-line link to the canvas ("Dr Weiss, tomorrow: [19] of 24 moved"), so whoever has the next shift can open it.

## Without the agent
Dragging an appointment in the diary works as today. If a receptionist moves one of the 24 by hand, the canvas shows it as done by her and leaves it alone.

## Fixed and generated
The move card, the message preview and the approve button are the clinic's components, always in the same place. Only the order of the rows and the reasons are the agent's.

## Phone and assistive technology
On the phone the canvas becomes a list, one patient per row, opening to the card; sending in groups stays. New results do not move the focus or the scroll. A screen reader hears one announcement when the plan is ready, not one per patient. Every row action works from the keyboard.

## Decisions for you
- **Does the canvas open by itself?** Proposed: no. The agent offers it, because the diary may be in use with a patient at the desk.
- **Who else can open a canvas?** Assumed everyone at the front desk. The lead decides.
