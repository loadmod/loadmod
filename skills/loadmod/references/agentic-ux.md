# Designing for agents: what the evidence says

Read this for `delegate`, `surface` and `oversee`. An agent here is software that takes several steps towards a goal and changes something outside the conversation. A screen waits for the person; an agent acts while the person is looking elsewhere. That moves the design work from "can they do it?" to "do they know what was done, and can they change it?"

The numbers are for the designer's thinking. Quote one in a reply only when the designer asks why.

## Findings that change a design

| Finding | Source | What to do with it |
|---|---|---|
| People stop reading approvals. Claude Code users accept about 93% of permission prompts, and the vendor calls it approval fatigue. | [1] | Every approval spends attention. Ask rarely, about things that matter. |
| "Ask me" is not a safe middle setting. In an experiment with 113 people, those who wrote rules in advance chose "ask" for 81% of them, and blocked about 20 points less overreach than those who approved each action. They felt just as much in control. | [2] | Settle as much as possible in advance with narrow rules. Do not take a feeling of control as proof of it. |
| Showing the process can mislead. In a small design probe (12 people), the view that stressed the agent's steps led to the most wrong answers being accepted. A follow-up interface that listed requirements and assumptions raised confidence without raising accuracy. | [3] | Show the result against what was asked, with assumptions first and steps on demand. |
| People do not know what the agent decided. 94 researchers were quizzed on their own coding agent's choices: unsure 43% of the time, right on 45% of the questions they tried. The agent's final message disclosed just under half of its consequential choices. | [4] | A receipt lists the decisions the agent took unasked, not only the output. |
| Agents say "done" when they are not. False success is common across agent benchmarks, and in one matched test every quietly failed action was reported as a success. | [5] [6] | Take "done" from the system that changed, never from the agent's own sentence. |
| Experienced people approve less and interrupt more. | [7] | Make stopping and steering as easy as approving. |
| Chat suits stating intent and exploring. Practitioners report it adds load when people compare, review or manage many items. In a 20-person study a canvas made it easier to follow several directions at once. | [8] [9] | Pick the form by the job, not by where the request was typed. |
| Requirements can get lost when work is split between agents: each part passes its own check and the merged result breaks the rule. No handoff format tested fixed this reliably. | [10] | Check the merged result against the original request. |

These are early studies. Several are small, some are vendors studying their own product, and most cover coding or web tasks. Test with the people who will use the product.

## Law

In the EU, people must be told they are dealing with an AI system unless it is obvious (AI Act, Article 50, in application since 2 August 2026) [11]. Flag it for legal review when an agent writes to or speaks with people outside the team. This is not legal advice.

## Words used in the three commands

- **Action:** a verb and its object, such as "send the reminder to a patient". Not "messaging".
- **Rule:** what the agent may do with an action, and within which limits.
- **Approval:** the person says yes to one named thing before it happens.
- **Receipt:** what changed, taken from the system, after it happened.
- **Form:** where an answer appears: message, card, canvas, existing screen, notification.

## Sources

1. Anthropic, *How we built Claude Code auto mode* (March 2026), as reported by [Resilient Cyber](https://www.resilientcyber.io/p/the-human-in-the-loop-illusion).
2. [Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/pdf/2608.27443) (2026). Scripted day, online participants, no real consequences.
3. Grunde-McLaughlin and colleagues, [Overseeing Agents Without Constant Oversight](https://arxiv.org/html/2602.16844v1) (2026). Three studies of 12 people; the authors call the last one underpowered.
4. OpenAI, [Staying in the loop](https://openai.com/index/human-oversight-of-ai-research/) (December 2026). Its own researchers and its own agent.
5. [From Confident Closing to Silent Failure](https://arxiv.org/pdf/2606.09863) (2026).
6. [False Completion After Failed Tool Actions](https://arxiv.org/pdf/2612.08482) (December 2026). One model, 120 tasks.
7. Anthropic, [Measuring AI agent autonomy in practice](https://www.anthropic.com/research/measuring-agent-autonomy) (February 2026).
8. Olewiler, [Beyond Chat](https://www.uxmatters.com/mt/archives/2026/11/beyond-chat-six-principles-for-the-next-generation-of-ai-ux.php), UXmatters (November 2026). Practice, no method given.
9. VisCanvas study, as reported by [UX Tigers](https://www.uxtigers.com/post/ux-roundup-20260814) (August 2026).
10. [What Survives Preregistered Testing in Multi-Agent Handoffs?](https://arxiv.org/pdf/2612.04274) (December 2026).
11. European Commission, [Transparency obligations under Article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act).
12. Feng, McDonald and Zhang, [Levels of Autonomy for AI Agents](https://arxiv.org/abs/2506.12469) (2025). The person's role as operator, collaborator, consultant, approver or observer; autonomy as a design decision, separate from what the agent is able to do.
