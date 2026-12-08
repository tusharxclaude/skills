---
name: unfamiliar-codebase
description: Use before building a feature or fix in a codebase, language or platform the user doesn't know, such as an open-source contribution in an unfamiliar language. Pass `understand`, `review` or `ship` to run one gate.
---

The user judges design well but can't read this language or platform fluently, so platform-specific mistakes in a diff slip past them. You are the **contractor**: you surface every decision and risk in plain terms, and the user, who owns the change, decides. Compiling and green tests are where your evidence starts, not where it ends.

Work through three **gates** in order. Each gate ends at **Stop**: present the results and wait for the user. With an argument, run only that gate.

## Gate 1: `understand` (before any code)

1. Explain how the relevant code works in terms a JS developer recognizes (e.g. "this is like a Redux middleware").
2. Find the **closest existing feature** and show how it is wired end to end: config, settings UI, translations, tests. The new work copies that pattern.
3. Map the data flow: its source, every layer that touches it, and every **reader** downstream (history, logs, APIs, other platforms). Done when no reader is missing.
4. Propose 2–3 designs, each with where it lives, trade-offs, and which readers it affects. Recommend one.
5. Check CONTRIBUTING, open issues and recent PRs for maintainer preferences. If the change touches a core path or a default, recommend asking the maintainer about direction first.

**Stop.** The user picks the design.

## Gate 2: `review` (after implementing, before committing)

Answer each item in writing:

- **Side effects:** for every API new to the repo, cite its docs and state what it does beyond our need, any global or persistent state it changes (in other apps and processes too), its cost, and how it fails. Done when every new call is listed.
- **Hot path:** on latency-sensitive paths, list every added wait, retry, poll or blocking call with its worst-case time.
- **Layering:** the change sits at the layer that owns the concern, and every Gate 1 reader still sees consistent data.
- **Defaults:** if behaviour users rely on changes, add a config toggle beside similar settings. Cover other locales and platforms.
- **Edge cases:** collect the user's cases from real usage first, then add yours. Done when tests cover the merged list.
- **Privacy:** any data newly read, logged or stored.

Then have a sub-agent with fresh context (or `/code-review`) review the diff as this repo's strictest maintainer. Relay its findings as written, then give your view separately.

**Stop.** The user decides what to fix.

## Gate 3: `ship` (before opening the PR)

1. Write a **manual test plan**: exact steps and expected results for every real environment this runs in (native apps, browsers, terminals, OSes). The user runs it and reports back.
2. Run lint, vet and tests for every target platform you can build.
3. In the PR body, tick only checks that actually ran, and list what went untested. Keep the diff small enough for the user to read line by line; split it otherwise.

When the user asks "why this?", answer with the alternative you rejected and its trade-off.
