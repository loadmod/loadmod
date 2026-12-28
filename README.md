# Loadmod

**Design in the decision, not after it.**

A UX and UI skill for AI assistants. It makes the assistant frame the problem, map the flow, cover every state and get the interface right before anything gets decorated, without inventing facts or adding craft that only impresses.

> **UX** defines and designs how the machine thinks: what it knows, decides and does, in relation to the business, the people who use it, their needs and every state they can be in.
>
> **UI** is the membrane between human and machine. Through it, the person perceives where to look, what to read, what to do and what they get, and the machine understands what the person said.

## Install

Any assistant that reads Agent Skills (Claude Code, Cursor, Codex and many more):

```bash
npx skills add loadmod/loadmod
```

Claude Code, as a plugin with updates:

```text
/plugin marketplace add loadmod/loadmod
/plugin install loadmod@loadmod
```

Installed as a plugin, the slash command carries the plugin's name: `/loadmod:loadmod critique …`. Plain-language requests work the same either way. You can also copy `skills/loadmod` into your project's skills folder.

### Review and learning

Before a full reply reaches you, Loadmod checks it for invented facts and promises, accessibility and harm, anything the request asked for and the reply missed, and the mistakes in its known-failures files. The checks are in `skills/loadmod/references/reviewer.md`. With the reviewer agent installed, a separate agent with a fresh context runs them; without it, the assistant runs them itself. The agent reads its checks from the installed skill, so updating the skill updates the reviewer too.

The Claude Code plugin includes the agent. With any other install, Loadmod offers to add it the first time it runs, and copies it only if you say yes. To add it yourself:

```bash
# Claude Code (npx install), Cursor, Grok Build
curl -fsSL https://raw.githubusercontent.com/loadmod/loadmod/main/skills/loadmod/agents/loadmod-reviewer.md \
  --create-dirs -o ~/.claude/agents/loadmod-reviewer.md

# Codex
curl -fsSL https://raw.githubusercontent.com/loadmod/loadmod/main/skills/loadmod/agents/loadmod-reviewer.toml \
  --create-dirs -o ~/.codex/agents/loadmod-reviewer.toml
```

When you correct something that should stick, such as a term, a rule or how you want replies, Loadmod adds one line to `.loadmod/learnings.md` in your project, tells you, and reads the file before every command. Edit or delete any line. Commit the file to share it with your team, or add it to `.gitignore` to keep it yours. `/loadmod init` moves the lines that still hold into `product-context.md`.

## Use

```text
/loadmod init                       describe your product once
/loadmod frame   our PM wants a wishlist, here is what we know…
/loadmod flow    return an item, rules below
/loadmod critique  checkout.png, first-time buyers from Instagram ads
/loadmod access  --teach            same review, with the reasoning
```

Or just ask in plain language. The skill picks the command. In assistants without slash commands, name the skill and the command in your message, such as "use loadmod critique on this screen". In Codex, mention it with `$loadmod`.

### Start with these three

- **`critique`**: show it a screen and say who uses it. You get a verdict, what to fix first, and at most seven findings, each tied to an element with a fix, and the screen itself with every finding boxed and numbered. [See a before and after.](docs/before-after/critique/)
- **`frame`**: before anyone designs, a one-page brief that separates the problem from the requested solution.
- **`states`**: every empty, loading, error and edge state your mockups skipped, with the copy for each.

### All eighteen

| Layer | Command | What it does |
|---|---|---|
| Setup | `init` | Write `product-context.md` once, so every command stops guessing |
| **UX: the machine's thinking** | `frame` | One-page brief: the user, the job, where it breaks, how you will know it worked |
| | `flow` | Every step, decision, failure and exit of one goal, before any screen |
| | `map` | Navigation and labels built around what people come to do |
| | `states` | The empty, loading, error and edge states the mockups skipped |
| | `screen` | One purpose, one primary action and ranked content per screen |
| | `words` | Interface copy with one word per concept and a reading-level check |
| **UI: the membrane** | `layout` | Hierarchy, grid and spacing from content priority and your tokens |
| | `component` | Anatomy, states, behaviour and accessibility, after a reuse check |
| | `look` | Two or three named visual directions with contrast-checked palettes and type |
| | `motion` | Micro-interactions with a job, short timings and a reduced-motion fallback |
| | `access` | Measured WCAG 2.2 AA findings and fixes that pass |
| **Agents: what the machine does for you** | `delegate` | What an AI agent does alone, what waits for a yes and what it never does |
| | `surface` | Whether an agent answers in a message, a card, a canvas or an existing screen |
| | `oversee` | How people follow, stop, approve and undo an agent's work, and what it says when it goes wrong |
| **Across all** | `copy` | Marketing and product copy in one voice, with lengths checked |
| | `page` | A landing page with one action, real proof and honest consent |
| | `critique` | Ranked findings, each tied to an element, a consequence and a fix, marked on the screen |

## What makes it different

- **It starts from the decision.** Business and user first, then flow, structure and states, then the surface. A beautiful screen on top of an unclear flow is still an unclear flow.
- **Correct before beautiful.** Right buttons, hierarchy, spacing, grids and flows. Visual character sits on top of that, never instead of it.
- **Craft has to earn its place.** Motion and effects are used where they help someone understand, decide or trust.
- **It never invents.** No made-up personas, statistics, reviews, prices or rules. Gaps are marked as slots and assumptions, even inside sketches and sample copy.
- **It answers first** and ends with at most three decisions that need you.
- **Teach mode.** Add `--teach` and every main decision comes with the reasoning, for designers who are learning.
- **It ships its own checks:** WCAG contrast, reading level, title and store-field lengths, and a motion linter.

The principles in full are in [`PRINCIPLES.md`](skills/loadmod/PRINCIPLES.md).

## How it thinks

Every command works through the questions a careful designer asks, in the order that matters.

**UX, the machine's thinking**

- What is being decided, for whom, and how will we know it worked?
- What happens at every step, and when a step fails?
- What does the person see when it is empty, loading, wrong or done?
- Is it organised around what people come to do?

**UI, the membrane**

- What is the one thing to do on this screen?
- Does the hierarchy follow priority, on a grid, before any decoration?
- Can everyone read it and reach it?
- Does this motion help someone understand, decide or trust?

**Agents, the machine at work**

- What may it do alone, what waits for a yes, and what does it never touch?
- Where does the answer belong: a message, a card, a canvas or a screen that already exists?
- Can the person stop it, see what really changed, and put it back?

**Across all**

- Does each side understand the other: the person what the machine is doing, the machine what the person meant?
- Is anything here invented, or harmful to the people who will use it?

## Before and after

One critique request, answered with Loadmod and without it, both unedited from the blind tests. The Loadmod reply is the best of three runs. Both found the real problem. The difference is what you can act on.

| | With Loadmod | Without |
|---|---|---|
| Findings | 7, ranked, each with a fix | About 20, several without a fix |
| Length | 873 words | 1,353 words |
| Checks passed (of 5) | 5 | 2 |
| Blind ranking (of 4 replies) | 1st | 4th |

[Read both replies, with the screenshot.](docs/before-after/critique/)

## How it was tested

Each command was run on requests it had not seen, with the skill and without it, and graded blind against fixed checks. The grading was done by AI models, on checks we wrote, not yet by designers. Method, numbers and limits are in [`RESEARCH.md`](RESEARCH.md).

| Test | With Loadmod | Without |
|---|---|---|
| Checks passed, 14 commands, new requests, three runs each | 94% | 76% |
| Critical checks (invention, accessibility, harm) | 83% at first; after fixes, 16 of 18, then 6 of 6 on the last two | 50% |
| Chosen for design work, not for near misses | 19 of 20 design requests, 0 of 20 near misses | |
| Replies ranked above the reply without the skill | 33 of 42 | |
| The three agent commands, six requests, one run each | 47 of 47 checks | 36 of 47 |
| With a product context file, against without one | 56 of 59 checks | 31 of 59 |


### Run the tests yourself

Twenty-four test cases ship with the skill, in [`skills/loadmod/evals/`](skills/loadmod/evals/): one for every command except `init`, three for the reviewer, and four that push toward slop (copying a competitor, fake urgency, keyword stuffing, a blocking intro). With Claude Code, from `skills/loadmod`:

```bash
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

It runs each case with and without the skill and grades both. These are real, billed model runs. Every failure we found is written down in [`references/failures/`](skills/loadmod/references/failures/), and the skill reads them before it replies.

## Found a mistake?

Use the **Report a mistake** form in Issues. Confirmed mistakes go into the skill's known-failures files, and where they can be checked, into a test. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## About

Antonis Melachrinos has worked in design for thirty years. He ran one of the largest design agencies in Greece, built many UX and UI teams, and trains and coaches designers. Loadmod is that experience written down for AI assistants: design as part of the business decision from the first day, for junior and senior designers and for the companies they work in.

[loadmod.com](https://loadmod.com)

## Licence

MIT. See [`LICENSE`](LICENSE).
