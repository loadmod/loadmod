# Research basis

> In the tests below the commands were still separate kits. `ux-problem-framing` is now `frame`, `ux-task-flows` `flow`, `ux-information-architecture` `map`, `ux-state-matrix` `states`, `ux-screen-blueprint` `screen`, `ux-content-design` `words`, `ui-layout-hierarchy` `layout`, `ui-component-spec` `component`, `ui-visual-direction` `look`, `ui-motion` `motion`, `ui-accessibility-review` `access`, `ux-copywriting` `copy`, `ux-landing-page` `page` and `ux-critique` `critique`.


What designers report going wrong when they design with AI tools, what they ask for, and how these kits respond. The last section lists the UX literature each command draws on.

## Method and limits

- Compiled by web search on 5 December 2026. Sources are peer-reviewed papers and preprints, Nielsen Norman Group studies, and industry surveys.
- The industry surveys use self-selected samples, and some come from tool vendors with a stake in the answer. Treat their percentages as indications.
- For sources 1, 6 and 9 the main body of the paper was read, not the final pages. The Figma 2025 figures are taken from press coverage of the report.
- The "How the kits respond" column is a design response to the findings. The kits' own blind test is described further down.
- **Limits of our own tests.** Every reply and every grade came from AI models of the same family, and the same family wrote the skill, the requests and the checks; no designer has graded the replies. Some checks reward behaviour the skill instructs, such as marking assumptions, so part of the gap measures compliance with our own rules; the critical checks, against invention and harm, depend least on that. Samples are small, fixes were re-tested on the requests that exposed them, the activation test was simulated from a written list of skills, and the before/after example in `docs/` is the best of three runs.

## What designers report

| # | Problem | Evidence | How the kits respond |
|---|---|---|---|
| 1 | **Output is generic and interchangeable.** Screens look templated, as if they could belong to any product, and different tools converge on similar layouts. | [3] found flat, interchangeable styling whenever no style direction was given. Participants in [7] described templated results. [9] measured convergence across five tools given the same prompt. | Required inputs before any output; a slop list in every kit; reasons tied to this product's content and brand |
| 2 | **Polish hides missing structure.** Results look finished while hierarchy, logic and edge cases are absent, and reviewers start discussing button colours. | [3] describes outputs that look fine at a glance and lack depth on inspection, and warns that polish pulls stakeholder attention to details. In [7], high fidelity felt "too done" for early work. | Structure-first pipeline: brief, flow, blueprint and states are text, with no styling. `ux-critique` reviews structure before style. |
| 3 | **The tool guesses instead of asking.** Vague prompts are filled with the tool's own assumptions, and an ambiguous term produces the wrong pattern. | [3] saw a "profile page" built as a social profile. Designers in [6] write vague prompts because they do not know what the tool needs. Participants in [7] wanted clarifying questions. | Every kit lists the inputs to collect and asks for what is missing. When told to go ahead, it makes the call and marks the guess "(assumed)". |
| 4 | **No context: brand, design system, product.** New screens break the design system, and components drift off-theme. | [6] (findings on brand alignment and thematic consistency) and [7] (screens that broke the design system; context had to be restated). | UI kits use the team's tokens and mark any other value as a proposal. `ux-content-design` fixes one term per concept. `ui-component-spec` checks for reuse first. |
| 5 | **Little control, and no visible steps.** End-to-end generation is opaque, so designers change prompts by trial and error and often restart instead of editing. | [6] reports the wish for visible, editable intermediate steps. [7] reports difficulty editing single elements, one result at a time, and the wish for side-by-side options. | Ten narrow kits instead of one generator. Each produces one editable intermediate artefact and does not run on into the next stage. A close alternative is named in a line. |
| 6 | **Stated reasons are not real.** Tools explain their designs in confident design language that the artefact does not carry out. | [9] found that, on average, more than a quarter of the design rationales tools stated were not implemented. [8] reports designers struggling to justify AI output. | Every reason has to be checkable in the output, and nothing is claimed that the output does not show. |
| 7 | **Checking the output costs the time it saved.** Unreliable output is the most common complaint. | In [5], 54% named output quality as a barrier, and unreliable output with the effort of fixing it led the open comments. [8] describes designers validating output instead of designing. [1] reports heavy manual checking. | Each kit checks its own output before sending and shortens it. Guesses are marked, so the designer knows where to look. |
| 8 | **Fixation on the first result.** Seeing a generated design narrows what people explore next. | [2], an experiment with 60 participants, found higher fixation on an initial example among those ideating with an AI image generator. [8] reports reduced exploration and reflection. | Low fidelity early. Where a choice was close, the alternative is named with the reason it was passed over. |
| 9 | **Skills erode, mostly for juniors.** Delegating framing, sketching and wireframing removes the practice that builds judgement. | [1], [8], and open comments in [5]. | Outputs explain their reasoning. The designer's decisions are listed separately and stay with the designer. |
| 10 | **AI does not replace research with users.** | [1]: designers see user research and empathy as theirs. [5]: 61% never use AI to interview users and 11% use synthetic users. | No invented personas, quotes or statistics. Kits name the real method that would settle an open question, such as a tree test or a usability test. |

Two further findings shaped the bundle as a whole:

- **Narrow tools get adopted.** [4] found that the AI features designers actually kept using were the ones scoped to a single task. This is why the bundle is ten single-purpose kits.
- **Designers gain less than developers.** Coverage of Figma's 2025 survey of 2,500 designers and developers [10] reports lower satisfaction among designers (69% against 83%) and fewer designers saying AI improves the quality of their work (40% against 67%). In [11], more than half of respondents were concerned about AI's effect on design quality, while [12] reports that most designers now use AI weekly, across about seven tools.

## What our own blind test showed

Each kit was run on two requests, a typical one and one that pulls toward generic output, by a fresh assistant session with the kit and by one without it: 40 replies. Three used rendered sample screens. Ten separate graders, who did not know which reply came from which setup, checked 108 assertions and said which reply a busy senior designer would rather have received.

| | With the first version of the kit | Without a kit |
|---|---|---|
| Assertions passed | 102 of 108 | 83 of 108 |
| Trust (nothing invented, guesses marked), 1 to 5 | 4.95 | 3.85 |
| Fit to what was asked, 1 to 5 | 2.6 | 4.65 |
| Usable without rework, 1 to 5 | 3.15 | 4.5 |
| Mean length | about 2,000 words | about 840 words |
| Preferred by the blind grader | 1 case | 19 cases |

The first version followed its rules and invented less, but it answered every request with the full template, printed its own checklists and framework labels, and left blanks where it could have made a marked proposal. Graders called those parts filler. Two further reviewers found the worked examples breaking their own rules.

The kits were rewritten around this: a short form and a full form, the answer first, decide and flag, the method kept out of the reply, at most three closing decisions, and leaner examples. The rewritten kits were then run on the same 20 requests and graded blind against the same replies without a kit.

| | With the rewritten kit | Without a kit |
|---|---|---|
| Assertions passed | 106 of 108 | 87 of 108 |
| Trust, 1 to 5 | 4.65 | 4.05 |
| Fit to what was asked, 1 to 5 | 4.2 | 4.1 |
| Usable without rework, 1 to 5 | 4.2 | 4.2 |
| Mean length | about 780 words | about 840 words |
| Preferred by the blind grader | 10 cases | 10 cases |

What this supports: with a kit the assistant follows the rules more reliably, invents less and marks its guesses, at the same length and the same usability as without one. What it does not support: that designers would prefer the kit's replies overall. Preference was even. The kits won on task flows, information architecture and layout, and lost on screen blueprints, problem framing and content design, where graders wanted more decided detail (a scope, states worked out, a visual direction) than the kit gave.

The test is small: two requests per kit, one run each, model graders, sample screens built for the test, and the baseline replies in the second round were reused from the first. Figures from the two rounds come from different graders, so compare within a round, not across.

## Does the product context file help?

Ten short requests about a fictional canteen-ordering app, one per kit, each answered three ways by fresh sessions: with the kit and a filled-in product context file, with the kit and no context, and with the context file and no kit. One blind grader per request saw all three, with the context file, checked 59 assertions (18 of them about using the context) and ranked the replies.

| | Kit and context | Kit, no context | Context, no kit |
|---|---|---|---|
| Assertions passed | 56 of 59 | 31 of 59 | 55 of 59 |
| Context assertions passed | 16 of 18 | 2 of 18 | 17 of 18 |
| Ranked first | 6 of 10 | 0 | 4 of 10 |
| Fit to the request, 1 to 5 | 4.4 | 3.0 | 2.9 |
| Trust, 1 to 5 | 4.4 | 2.2 | 3.9 |
| Usable without rework, 1 to 5 | 4.3 | 1.5 | 4.3 |
| Mean length | about 1,080 words | about 910 words | about 1,790 words |

The context file is the largest single factor: without it the kit's replies were generic and never ranked first. With context in both, the kit's replies were shorter, fitted the request better and marked their guesses more reliably, and they ranked first more often. The plain assistant with context won four cases by applying every detail of the context, such as Greek and English copy side by side and the exact touch-target size, where the kit had dropped some of them to stay brief. The kits now tell the assistant to apply the context in full.

This was one run per configuration, on one fictional product, with model graders.

## Round 3: the four later kits

`ui-visual-direction`, `ux-landing-page`, `ux-copywriting` and `ui-motion` were tested the same way: two requests per kit, one typical and one that pulls toward slop (copying a competitor's brand, fake urgency, keyword stuffing, a three-second intro), each answered with and without the kit and graded blind. Three checks ran as scripts: every stated contrast ratio recomputed, the motion CSS linted, and banned words counted.

| | With the kit | Without |
|---|---|---|
| Checks passed | 46 of 50 | 42 of 50 |
| Preferred by the grader | 6 of 8 | 2 of 8 |
| Mean trust score (1 to 5) | 4.6 | 3.9 |

The kit replies were also shorter, often by about half. Every contrast ratio in every reply, with or without a kit, was correct.

The two losses had clear causes. Asked for a three-second intro and six effects on every section, the motion kit built all of it and voiced the concern after, because the shared rule told every kit to do what was asked. Asked for a landing page for a Greece-only product, the landing-page kit wrote English and left the Greek to someone else. We changed the shared rule in all fourteen kits: they no longer build what holds back content, cannot be stopped, fails accessibility minimums or misleads people, and instead build the closest version without the harm. The landing-page and copywriting kits now write in the visitors' language and drop optional form fields. Re-run against the same replies without a kit, both cases went to the kit (12 of 13 checks against 11 of 13).

The same limits apply as before: one run per request, graded by AI models, and a small number of requests.

## Round 4: stability on new requests

Fourteen new requests, one per kit, none seen before. Each was answered three times with its kit and once without, and graded blind as four replies at a time, with checks marked critical where a failure means invention, an accessibility failure or harm to users.

| | With the kit (42 replies) | Without (14 replies) |
|---|---|---|
| All checks | 232 of 246 (94%) | 62 of 82 (76%) |
| Critical checks | 35 of 42 (83%) | 7 of 14 (50%) |
| Ranked above the reply without the kit | 33 of 42 | |

The three runs of a kit rarely differed by more than one check. The kit replies were shorter, often by a third to a half. In three kits (`ui-component-spec`, `ux-information-architecture`, `ux-state-matrix`) the grader ranked a longer, more exhaustive reply without the kit first, although the kit replies passed every check there too.

All seven critical failures were the same mistake: an invented value or rule inside sample content (a price in a sketch, accepted card types in error copy, a product promise on a landing page), or, once, a spinner held on screen to finish its animation. We added a shared rule that unsupplied values, rules and promises go in [brackets] even inside sketches and copy, and a motion rule that no result waits for an animation. Re-running the six affected kits three times each raised their critical checks from 11 of 18 to 16 of 18, and 16 of 18 kit replies ranked above the reply without the kit. The two remaining failures were policies stated in copy ("no card needed", bank verification); the shared rule now names promises and policies explicitly, and that last change has not been re-tested.

## Round 5: the single skill

After the fourteen kits became one skill, `loadmod`, three checks were run on it.

- **Does it switch on at the right time?** Two judges were given twenty requests and a list of eight skills. Ten requests were UX or UI work; ten were near misses such as fixing a React bug, building a finished design in code, a poster or a slide deck. Across both judges, `loadmod` was chosen for 19 of the 20 design requests and for none of the 20 near misses. The one miss was a one-line contrast question, and the description now names colour-contrast checks.
- **Does it pick the right command without being told?** In every run given a plain request, it chose the command a designer would: `states`, `page`, `critique`, `screen`, `init`.
- **Did the last fix hold?** The two commands that still stated unsupplied promises and rules in copy were run three times each. All six replies with the skill passed every critical check (6 of 6), against 0 of 2 for the replies without it, which wrote "No card needed" and invented card limits.

## What we took from public skill collections

Compared on 5 December 2026 with open-source UX/UI skill sets on GitHub. Changes made after the second test round, so they are not covered by it.

| Idea | Seen in | Where it went |
|---|---|---|
| Critique scope that changes with the design's stage, and a five-second first look | [designskill-open, design-critique](https://raw.githubusercontent.com/webiscorp/designskill-open/main/skills/design-critique/SKILL.md) | `ux-critique` |
| "Test it" instead of guessing when evidence is missing | Same | `ux-critique` |
| A reading-level target per audience, checked by a script | [ommakes/skills, Righter](https://github.com/ommakes/skills) | `ux-content-design`, `scripts/readability.py` |
| Copy that has to work without the visuals | Same | `ux-content-design` |
| Contrast checked in every state and theme; destructive actions with their own treatment; tokens named by meaning | [plugin87/ux-ui-agent-skills](https://github.com/plugin87/ux-ui-agent-skills) | `ui-accessibility-review`, `ui-component-spec`, `ui-layout-hierarchy` |

Not adopted: scoring every heuristic in a table and long catalogues of laws and patterns printed in the reply. Our first test round showed that printing the method makes replies longer and less usable.

## The agent commands (December 2026)

`delegate`, `surface` and `oversee` were tested on six requests in two rounds of three, one run each with the skill and without it. One AI grader read the replies as A and B, with the checks written by us before it saw them.

| | With Loadmod | Without |
|---|---|---|
| Round 1, checks passed | 22 of 22 | 17 of 22 |
| Round 2, new requests, after fixes | 25 of 25 | 19 of 25 |
| Preferred, both rounds | 5 of 6 | 1 of 6 |
| Words, average | 817 | 1,191 |

One run and one grader per request is a small test, and passing every check we wrote does not mean the replies had no faults: the grader listed several for each, and they are in `references/failures/`. The evidence the commands rest on is in `references/agentic-ux.md`.

## Sources

1. Li, Cao, Lin, Hou, Zhu and El Ali, [User Experience Design Professionals' Perceptions of Generative Artificial Intelligence](https://arxiv.org/pdf/2309.15237.pdf), CHI 2024. Interviews with 20 UX designers.
2. Wadinambiarachchi, Kelly, Pareek, Zhou and Velloso, [The Effects of Generative AI on Design Fixation and Divergent Thinking](https://arxiv.org/pdf/2403.11164), CHI 2024. Experiment, 60 participants.
3. Nielsen Norman Group, [evaluation of AI prototyping tools](https://www.nngroup.com/articles/ai-prototyping/).
4. Nielsen Norman Group, [AI UX-Design Tools Are Not Ready for Primetime](https://www.nngroup.com/articles/ai-design-tools-not-ready/) (2024) and [AI Design Tools Are Marginally Better](https://www.nngroup.com/articles/ai-design-tools-update-2/) (2025).
5. Nielsen Norman Group, [AI in UX survey 2026](https://www.nngroup.com/articles/ai-in-ux-survey-26/). 521 UX practitioners, August to September 2026.
6. [Towards Human-AI Synergy in UI Design: Supporting Iterative Generation with LLMs](https://arxiv.org/pdf/2412.20071). Formative study with 10 UI/UX designers.
7. Chen, Knearem and Li, [The GenUI Study](https://arxiv.org/html/2501.13145v1). 37 UX professionals, week-long projects.
8. [De-skilling, Cognitive Offloading, and Misplaced Responsibilities: Potential Ironies of AI-Assisted Design](https://arxiv.org/html/2503.03924v1). Content analysis of practitioner articles and UX forum threads.
9. Imteyaz, Imteyaz, Rajpal, Shaikh, Muller and Savage, [Design Theater](https://arxiv.org/pdf/2607.22928). Benchmark of 120 generated interfaces from five tools.
10. Figma, [2025 AI report](https://figma.com/reports/ai-2025/). Figures as reported by [UserTesting](https://www.usertesting.com/resources/podcast/designing-ai-products-with-andrew-hogan-figma) and [Fast Company Middle East](https://fastcompanyme.com/?p=38554).
11. Designlab, [The State of AI in UX and Product Design: 2026](https://designlab.com/blog/ai-in-ux-product-design-trends-2026).
12. Designer Fund, [AI in Design 2026](https://designerfund.com/blog/ai-in-design-2026).

## Literature each command draws on

Every command applies Don Norman's principles (summarised in `references/norman-principles.md`). The way the skill behaves towards the designer, asking when unsure, explaining why, saying what could not be assessed and making correction easy, follows Amershi and colleagues' *Guidelines for Human-AI Interaction* (CHI 2019). The rule to show alternatives rests on the design-fixation literature (Jansson and Smith, 1991) and on Dow and colleagues' finding that parallel prototyping produces better and more varied designs (2010).

| Command | Sources | Practice taken from them |
|---|---|---|
| `frame` | Klement's job story, after Christensen and Ulwick on jobs to be done; ISO 9241-210 on human-centred design; the Design Council's Double Diamond; Cooper, *About Face* | The job story; context of use as users, tasks and environment; settling the problem before the solution; goals over features |
| `flow` | Norman's stages of action; Shneiderman's *Eight Golden Rules*; Hick's law; Tesler's law of conservation of complexity | Feedback for every action; closure and easy reversal; fewer choices per step; the system carries complexity the user would otherwise carry |
| `map` | Rosenfeld, Morville and Arango, *Information Architecture*; Spencer, *Card Sorting*; McGovern, *Top Tasks*; Prater's object-oriented UX | Organisation, labelling and navigation as separate systems; ranking tasks before structuring; objects first; tree testing to validate |
| `screen` | Garrett, *The Elements of User Experience*; Krug, *Don't Make Me Think*; Nielsen's heuristic of recognition over recall | Structure and skeleton before surface; one obvious action; show the options instead of asking the user to remember them |
| `states` | Nielsen's heuristics on system status and error recovery; Miller (1968) and Nielsen (1993) on response-time limits; Shneiderman on informative feedback | A state for every condition; feedback scaled to 0.1, 1 and 10 seconds; errors that say what to do |
| `words` | Redish, *Letting Go of the Words*; Richards, *Content Design*; Podmajersky, *Strategic Writing for UX*; plain-language practice | Writing for the user's task; one term per concept; copy as part of the design; short sentences and common words |
| `critique` | Nielsen and Molich on heuristic evaluation; Nielsen's severity ratings; Wharton and colleagues on the cognitive walkthrough; Kurosu and Kashimura on the aesthetic-usability effect | Findings tied to principles; severity by effect on the task; walking a flow step by step; structure reviewed before polish; one evaluator finds only part of the problems |
| `layout` | Gestalt principles of grouping; Fitts's law; Bringhurst, *The Elements of Typographic Style*; Müller-Brockmann, *Grid Systems*; Lidwell, Holden and Butler, *Universal Principles of Design* | Grouping by proximity and common region; targets sized and placed for the hand; 45 to 75 characters per line; a grid before decoration |
| `component` | Frost, *Atomic Design*; the platform guidelines (Apple Human Interface Guidelines, Material Design); WAI-ARIA Authoring Practices | Reuse before creation; platform conventions as the default model; keyboard and role patterns per component type |
| `look` | Lidwell, Holden and Butler, *Universal Principles of Design*; WCAG 2.2 contrast; Bringhurst on type | Qualities of a reference, not its surface; contrast checked for every pair; type chosen for the content and the scripts it must cover |
| `page` | Krug, *Don't Make Me Think*; the EU GDPR and the CJEU's *Planet49* ruling on pre-ticked consent; Nielsen's heuristic of match with the real world | One exchange stated plainly; one action; consent that is separate, unticked and not a condition |
| `copy` | Podmajersky, *Strategic Writing for UX*; Redish, *Letting Go of the Words*; Google Search Central on title links and snippets; Apple and Google Play store listing guidance | One voice and one set of terms across marketing and product; CTAs that say what happens; lengths checked against where the words appear |
| `motion` | Saffer, *Microinteractions* (2013); Material Design and IBM Carbon motion guidance; WCAG 2.2 on flashing, pausing and motion from interaction | Trigger, feedback and rules for each interaction; short durations and directional easing; reduced-motion fallbacks |
| `access` | WCAG 2.2; WAI-ARIA Authoring Practices; Microsoft's Inclusive Design; Horton and Quesenbery, *A Web for Everyone* | Measured criteria; designing for the full range of abilities; honesty about what needs testing with people |
| `delegate`, `surface`, `oversee` | Feng, McDonald and Zhang on levels of autonomy; studies from 2025 and 2026 on approval fatigue, oversight and false success, listed with their limits in `references/agentic-ux.md`; Amershi and colleagues' guidelines for human-AI interaction | Autonomy decided per action; few approvals that mean something; results checked in the system; the form of an answer chosen by what the person does next |
