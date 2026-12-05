# Casting guide

How to pick a model for a job, and brief templates that keep agents cheap.

## Quick test

Ask these in order. The first "yes" picks the tier.

1. Is the job only finding, reading, listing or running something, and
   reporting what it saw? → **haiku**
2. Does the brief contain the exact change, so the agent only applies it
   (rename, update call sites, add a field everywhere)? → **haiku**
3. Is there a clear spec, and a competent engineer would not need to make
   design choices? → **sonnet**
4. Does the job need a design choice, a diagnosis without a known cause, or
   a judgment that later jobs depend on? → **opus**
5. Has opus already failed at it, or is a wrong answer very costly
   (data loss, security, a public API you can't change later)? → **fable**

## Signs you picked too low

- The agent asks questions the brief should have answered, or guesses.
- It "fixes" a symptom, not the cause.
- Its result contradicts what you know about the code.

Re-run that one job one tier up, with what went wrong added to the brief.

## Signs you picked too high

- The report is mostly a list or a copy of what was found.
- The work was a pattern applied many times.
- You could have written the answer into the brief.

## Common task shapes

| Task | Typical crew |
|---|---|
| Feature across many files | haiku map → opus design → sonnet build (one per area, worktrees if parallel) → haiku run tests → opus review |
| Bug nobody can explain | haiku gather logs and repro steps → opus root cause → sonnet fix + test |
| Large mechanical migration | sonnet does one file and writes the recipe → haiku agents apply it in batches → haiku run tests |
| Codebase audit | haiku per area, each lists findings with file:line → opus ranks and de-duplicates |
| Web or docs research | haiku/sonnet per source, each returns cited facts → you or opus synthesize |
| Writing tests for existing code | haiku lists untested paths → sonnet writes tests per module |

## Brief templates

**Search (haiku, Explore):**

```
Goal: find every place that <X>.
Scope: <folders>. Skip <generated dirs, vendored code>.
Return: a list of file:line with one line each on what it does. Under 150
words. No file contents.
```

**Build (sonnet, general-purpose):**

```
Goal: <feature or fix>.
Context: <the design decision, in 2-5 lines>. Relevant files: <paths>.
Already ruled out: <approaches>.
Constraints: follow existing style in <file>; no new dependencies; don't
touch <paths>.
Done when: <behavior X>. Stage: <prototype / build / pre-merge>.
Tests: run only <filtered test command>, stop on first failure. Write
<none / a smoke test / focused tests for Y>. Don't run the full suite.
Return: files changed, one line each, and pass/fail with failing test
names. Under 200 words.
```

**Design or diagnose (opus, Plan or general-purpose):**

```
Goal: decide <X> / find the root cause of <Y>.
Facts so far: <short list, with file:line>.
Options considered: <A, B> and why they may not fit.
Return: the recommendation, the reasons, and the risks, under 300 words,
plus the exact steps a builder should follow.
```

**Review (opus, fresh agent):**

```
Review this diff for correctness bugs, missed cases and broken conventions.
Diff: <path or git range>. Project rules: <CLAUDE.md path>.
Return: findings ranked by severity, each with file:line and a concrete
failure case. Say "none" if none. Do not restate the change.
```

## Testing

Tests cost tokens twice: writing them, and reading their output. Spend
on the tests that catch real bugs.

**Which tests to run**

| Stage | Run |
|---|---|
| Prototyping, design still moving | Type check, lint, or a quick manual or smoke run. At most the one test file next to the change. |
| Building a settled design | Tests for the touched files or module only, filtered by path or name. |
| Fixing a bug | The reproducing test first, then the tests for that module. |
| Before handoff, PR or merge | Full suite, once. E2e and integration only if the change touches those paths. |

- Stop on first failure (`pytest -x`, `jest --bail`, `go test -failfast`,
  `cargo test` with a name filter) while iterating.
- Re-run only what failed after a fix (`pytest --lf`, `jest --onlyFailures`).
- Start suites that take more than ~2 minutes in the background, and
  do other work while they run.
- Never let two agents run the full suite at the same time.
- A haiku agent can run the tests and report; the builder doesn't need
  to read the log itself.

**Which tests to write**

- Prototyping: none, or one smoke test for the core path. Code may be
  thrown away, and so would its tests.
- Settled code: a few tests per behavior: the main path, the edge case
  most likely to break, and the reported bug. Use a table-driven test
  instead of many near-copies.
- Don't test framework code, getters, or what the type checker already
  proves. Don't add snapshot tests just to raise coverage.
- Prefer fast unit tests. Add an integration or e2e test only for a
  behavior that unit tests can't reach.

**Ask for short test reports:** pass/fail counts, failing test names, and the
first ~10 lines of each error. Never the full log.

## Token savers

- Ask for conclusions, not contents. A 150-word report beats a 5,000-word dump.
- Give paths, not pasted code. The agent can read the file itself.
- One agent per area, not per file, unless files are truly independent.
- Reuse a finished agent with SendMessage for follow-ups on the same area.
- Read-only agents can run in this checkout; only parallel writers need
  worktrees.
