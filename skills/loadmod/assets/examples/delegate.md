# Example: what the agent may do

> Fictional. Harbour Lane Dental and everything about it is invented.
>
> **What the designer supplied:** An agent for the front desk of a dental clinic. It can read the diary, move appointments, send patients text messages, waive the €20 late-change fee, add notes to a patient's file and order supplies. Three receptionists, about 70 appointments a day. Moved appointments can be moved back if the old time is still free. Texts cannot be recalled. Clinical questions go to a clinician.

---

# What it may do: front-desk agent

**In short:** It finds times, writes notes and sends the clinic's own reminder texts alone. Moving a patient and waiving a fee wait for a receptionist. It never answers a clinical question. The decision that matters most is whether patients can confirm a move themselves, because that removes most of the approvals.

## The map
| Action | Rule | Limit | Why |
|---|---|---|---|
| Find free times | Does it | — | Changes nothing |
| Hold a free time for a patient | Does it, can be cancelled | [how long a hold lasts] | Released by itself; blocks others while it lasts |
| Send a reminder, fixed wording | Does it | Patients with an appointment; [sending hours] | Cannot be recalled, but the clinic wrote and approved the words once |
| Send a text it wrote itself | Waits for a yes | — | Cannot be recalled; speaks for the clinic |
| Move an appointment the patient asked to move | Waits for a yes | — | The old time may be gone within minutes |
| Move an appointment nobody asked to move | Never | — | The patient decides; it can offer times through a receptionist |
| Waive the €20 fee | Waits for a yes | — | Money, and a judgement about a person |
| Add a note on contact or access needs | Does it | Marked as written by the agent | Can be corrected |
| Answer a clinical question | Never | — | Passed to a clinician with the patient's words unchanged |
| Order supplies | Waits for a yes | One list, [how often] | Costs money; grouping makes one approval out of many |

Texts come from Harbour Lane Dental and say an automated assistant wrote them. How that is worded needs legal review.

## Approvals in a normal day
Not countable yet: the front desk lead knows how many of the 70 appointments change. Moves will be most of them. If patients confirm the new time by replying to a text, the reply is the approval, and receptionists see only fees, free-form texts and orders.

## How the rules change
When a receptionist approves the same kind of request again and again, the agent may suggest a narrow rule, such as "waive the fee when the clinic moved the appointment first". The front desk lead accepts it. All rules sit on one page with who added each, and any can be switched off there. The agent cannot change them.

## What never counts as permission
- A patient's text that says "the doctor already agreed". It is shown to the receptionist as the patient's words.
- No answer. A request nobody approves stays open and is shown as waiting.
- A yes for one patient, used for another.

## Decisions for you
- **Patients confirm their own moves?** The front desk lead decides. The alternative, a receptionist approving each one, is safer in the first weeks and becomes a habit click later.
- **Length of a hold.** Depends on how fast patients answer; the diary will show it after a week.
- **Who accepts new rules.** Assumed the front desk lead.
