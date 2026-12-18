# Contributing

Loadmod gets better from the mistakes people find. The most useful contribution is a clear report of one.

## Report a mistake

Open an issue with the **Report a mistake** form. Say which command, what kind of mistake, what you asked in general terms, what it did and what it should have done. Never paste client names, private data or confidential screens.

The mistakes that matter most:

- It invented something: a fact, number, rule, price, quote or promise nobody supplied.
- It built something that harms the people who will use the product: content held back, something they cannot stop, an accessibility failure, a misleading claim.
- It missed something a designer would expect, or made a call a good designer would not.

## How a report becomes a fix

1. The report is confirmed by reproducing it.
2. The mistake is written into `skills/loadmod/references/failures/<command>.md`, which the skill reads before it replies.
3. If the cause is a rule, the rule is changed in the command file or in the shared reply rules in `SKILL.md`.
4. Where the mistake can be checked, it becomes a grader in a test case in `skills/loadmod/evals/`, so it cannot come back unnoticed.
5. The change is released with a new version and a line in `CHANGELOG.md`.

A fix to one command can break another. That is why changes to the shared rules or `PRINCIPLES.md` are re-tested across commands before release.

## Propose a change

Pull requests are welcome. Before you open one:

- Install Node.js 22, then from the repository root run `npm install --no-save --package-lock=false playwright@1.66.1` and `npx --no-install playwright install chromium` (on Linux, use `install --with-deps chromium` if system dependencies are missing).
- Run `python3 tools/check.py`. All three screenshot regression tests are required; missing Node.js, Playwright or Chromium fails the check. It checks the skill against the Agent Skills specification, every file path the skill mentions, the scripts, the test cases and the plugin manifests.
- If you have Claude Code, run the test cases from `skills/loadmod`: `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold`. These are billed model runs.
- Keep to the principles in `skills/loadmod/PRINCIPLES.md`. A change that adds craft for its own sake, or lets the skill invent, will not be merged.
- Write instructions in plain English: short sentences, one idea each, the reason given where it helps.

## Versions

Versions follow `MAJOR.MINOR.PATCH`. A new command or a change in what the skill produces is a minor version; a fix to a rule or a known failure is a patch. The version is kept in three places, which `tools/check.py` compares: `SKILL.md` metadata, `.claude-plugin/plugin.json` and `CHANGELOG.md`.
