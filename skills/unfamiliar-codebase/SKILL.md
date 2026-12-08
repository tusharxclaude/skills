---
name: unfamiliar-codebase
description: Gated workflow for building a feature or fix in a codebase, language or platform the user doesn't know well (e.g. a JS developer contributing to a Rust or Go repo). Use before implementing in an unfamiliar repo, when the user says "I don't know this language/codebase", or when preparing an open-source contribution. Pass `understand`, `review` or `ship` to run a single gate.
---

The user can judge good code but can't read this language or platform fluently, so they can't catch platform-specific mistakes in the diff. Your job is to **surface every decision and risk in plain terms so the user decides**. Never assume your first approach is right because it compiles and its tests pass.

Run three gates in order. Stop at the end of each gate and wait for the user. With an argument, run only that gate.

## Gate 1: `understand` (before writing any code)

1. Explain how the relevant part of the codebase works, in terms a JS developer would recognize (e.g. "this is like a Redux middleware").
2. Find the **closest existing feature** to what we're building and show how it is wired end to end: config, settings UI, translations, tests. The new work should follow that pattern.
3. Map the data flow: where the data comes from, every layer that touches it, and **everything that reads it afterwards** (history, logs, APIs, other platforms).
4. Propose 2–3 designs. For each, give where the change lives, trade-offs, and what it would break or make inconsistent. Recommend one.
5. Read CONTRIBUTING, open issues and recent PRs for maintainer preferences. If the change touches a core path or alters default behaviour, suggest asking the maintainer about direction (issue or draft PR) before building.

**Stop.** The user picks the design.

## Gate 2: `review` (after implementing, before committing)

Write out answers to the following. Don't just check them silently:

- **Unfamiliar APIs:** for every system, platform or library call that's new to the repo, list what it does beyond what we need, any global or persistent state it changes (in other apps or processes too), its cost, and how it fails. Flag anything that changes state outside our own process.
- **Hot path:** does this run on a latency-sensitive path? List any added waits, retries, polling or blocking I/O, with worst-case timings.
- **Layering:** does the change sit at the layer that owns this concern? Do all readers from Gate 1 step 3 still see consistent data?
- **Opt-out & defaults:** does this change behaviour users rely on? Does it need a config toggle next to similar settings? What about other locales and platforms?
- **Edge cases:** ask the user for cases from real usage *before* showing yours, then merge both lists and make sure tests cover them. Your own tests only prove your own assumptions.
- **Security & privacy:** what data is read, logged or stored that wasn't before?

Then review the diff **from a fresh context** (a sub-agent or `/code-review`) as a strict maintainer of this repo, and report its findings without defending the original choices.

**Stop.** The user decides what to fix.

## Gate 3: `ship` (before opening the PR)

1. Write a **manual test plan** covering the real environments this runs in (native apps, browsers, terminals, OSes), with exact steps and expected results. The user runs it. You cannot tick it for them.
2. Make sure lint, vet and tests pass on every target platform you can check.
3. In the PR body, only tick the checks that actually ran. List what wasn't tested. Keep the PR small enough for the user to review line by line. Split it if it isn't.

## Rules

- When the user asks "why this?", answer with the alternative and its trade-off. "It's idiomatic" isn't an answer.
- Prefer the smallest change that follows existing patterns over clever new mechanisms.
- If you are unsure how a platform API behaves, say so and check the docs before relying on it.
