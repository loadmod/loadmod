# Changelog

## 1.4.0 — 2026-12-29

- A new layer, Agents, for designing products in which an AI agent acts for people. Three commands:
  - `delegate`: what the agent does alone, what waits for a yes and what it never does, action by action, by what can be undone and who feels a mistake.
  - `surface`: whether an answer belongs in a message, a card, a canvas or a screen the product already has.
  - `oversee`: how people follow, stop, approve and undo the work of one agent or several, with the words for when it goes wrong.
- `references/agentic-ux.md`: the evidence behind them, with its limits and sources.
- `states`, `words` and `critique` now cover agents: work waiting for a yes, part done, stopped midway or not known; no "Done" without what changed; approvals that show the thing being approved.
- Tested on six requests, one run each, with the skill and without it, graded blind by an AI model. With: 47 of 47 checks, preferred in 5 of 6. Without: 36 of 47. The one loss was `surface` on a bulk price change: it built a new canvas where the product already had a table, and left risky rows included. The instructions were changed after that round, and the second round used requests it had not seen. A few smaller fixes from the second round have not been tested again.
- The offer to install the reviewer and the `init` line come after the closing decisions, never both, and do not count towards the length.

## 1.3.1 — 2026-12-13

- Fixed: in 1.3.0, `scripts/screenshot.mjs` without `--mark` dropped the input file, so the plain and `--grey` forms failed. The `--mark` arguments are now removed only when `--mark` is given. `tools/check.py` runs all three forms wherever Node and Playwright are installed; the CI has neither, which is why it stayed green.

## 1.3.0 — 2026-12-13

- Critique on the screen. With a screenshot or a page, `critique` now also hands over the screen with each finding boxed and numbered as in the reply, coloured by severity (red blocker, orange major, blue minor).
  - For a page, `scripts/screenshot.mjs --mark findings.json` finds each element by CSS selector or visible text and boxes it exactly. A finding that matches nothing is reported, never guessed.
  - For a screenshot, `scripts/annotate.py` first draws a labelled 10% grid to read positions off, then draws the boxes. It writes PNG with Pillow and SVG without it, and refuses a box outside the image.
  - Numbers that would land on each other move to a free corner of their box, and every number is drawn above every box.
- In a test on the sales dashboard, all six boxes landed on the element their finding names, including the small card labels; the reply stayed within the 600-word limit.

## 1.2.0 — 2026-12-09

- Shorter replies. Every command's full reply now has one word limit, about a third lower than before (a landing page 800 words, a critique 600, a state matrix 700, a frame 400). `scripts/reply_length.py` counts a draft against it and lists the longest sections to cut. The skill cuts reasons and repeats first, and never what was asked for, the words users read, a slot or a must-fix. In six test cases that ran longest under 1.1, replies fell from 870–1,390 words to 568–795, all within their limits, and passed 35 of 35 graders after one fix: a state matrix that first cut its error messages to fit now keeps them.
- The reviewer checks the length with the same script.
- The Claude Code plugin runs the reviewer on Sonnet. On three drafts it caught nearly every must-fix the largest model caught, in about half the time. Haiku was cheaper but missed an unstated reserved-desk promise. The copy other tools install keeps the tool's own model.
- Three reviewer test cases in `evals/`: a draft with invented promises, a draft that breaks a learnings line, and a clean draft that should pass.
- The reviewer's fixes now pass the same invention check as the draft: a fix uses a slot or a supplied value, never a new number, time, limit or promise. In a test it had proposed "a few minutes" in place of an invented "5 minutes". The writer also turns any such value into a slot.

## 1.1.0 — 2026-12-08

- Where the assistant cannot write outside the project, as in the Codex sandbox, the reviewer offer now gives the one-line terminal command that copies the agent into place.
- The one-time offer to install the reviewer is now part of the closing rule, as the reply's last line. In a Codex test the reply ended on its decisions and never made the offer. Markers such as "(assumed)" and the words in [slots] now follow the language of the reply.
- Review before sending: a full reply is checked against `references/reviewer.md` (invention and unstated promises, harm and accessibility, the request, the team context, the known failures, the reply rules) before the designer sees it. Where a `loadmod-reviewer` subagent is installed, it runs the checks with a fresh context and returns `PASS` or a ranked list of fixes; elsewhere the assistant runs them itself.
- The reviewer agent comes with the Claude Code plugin (`agents/loadmod-reviewer.md`). Installed any other way, the skill carries the agent in `skills/loadmod/agents/` (`.md` for Claude Code, Cursor and Grok Build, `.toml` for Codex) and offers once to copy it into place, only on a yes. The agent files only point to `references/reviewer.md`, so an installed reviewer follows the skill's updates. `tools/build_agents.py` writes them and `tools/check.py` fails if they fall behind.
- Learning from corrections: a correction meant to last is written as one line to `.loadmod/learnings.md` in the project, read before every command, and folded into `product-context.md` by `init`.
- `site/loadmod.zip`: the skill as one upload for Claude and ChatGPT, built by `tools/build_zip.py` without the test cases. `tools/check.py` fails if it falls behind the skill. Install steps for every assistant are at loadmod.com/install.
- `access`: each check now lists what the criterion does not apply to (disabled controls, logos, links in a sentence, browser-default controls and the rest), and anything an exception covers is reported as a design note, not as a WCAG failure. Before, the command asked for contrast on disabled states with no word on their exemption.
- `words`, `copy` and `readability.py`: the reading grade is given for English only. For other languages the script prints sentence lengths and no grade, takes `--lang`, and in Greek text counts `;` as the end of a sentence. Before, it printed a US school grade for any language and missed Greek questions.
- `flow`: a missing rule still gets its branch, marked "(assumed)", but its value is now a [slot] to confirm, never a plausible number. This matches the shared reply rules and the command's own example.
- `motion_lint.py` counted animation and transition delays as durations, and split easing functions such as `cubic-bezier()` at their commas. It now checks only the duration of each part. Found while adding motion to loadmod.com.

## 1.0.0 — 2026-12

First public release.

- One skill, `loadmod`, with fifteen commands in two layers: UX, the machine's thinking (`frame`, `flow`, `map`, `states`, `screen`, `words`), and UI, the membrane (`layout`, `component`, `look`, `motion`, `access`), plus `copy`, `page`, `critique` and `init`.
- `PRINCIPLES.md`: what UX and UI are, and the seven principles every command follows.
- Teach mode (`--teach`): the reasoning behind each decision, for designers who are learning.
- Shared reply rules: answer first, mark guesses, never invent, never build what harms the people who will use the product, close with at most three decisions.
- Scripts: WCAG contrast, reading level, title and store-field lengths, motion lint, page screenshot.
- Eighteen test cases in `skills/loadmod/evals/`, runnable with `claude plugin eval`.
- Claude Code plugin and marketplace manifests, so the skill installs with `/plugin install` as well as `npx skills add`.
- `tools/check.py` and a GitHub workflow that check the skill against the Agent Skills specification, every file path, the scripts, the test cases and the manifests on every change.
- Every script answers `--help` and explains bad input.
- A **Report a mistake** issue form, `CONTRIBUTING.md`, and a before/after of `critique` in `docs/`.
- Built from fourteen separately tested kits; five rounds of blind tests, including activation and routing tests of the single skill, are written up in `RESEARCH.md`.
