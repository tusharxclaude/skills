---
name: unfamiliar-codebase
description: Use before building a feature or fix in a codebase, language or platform the user doesn't know, such as an open-source contribution in an unfamiliar language. Pass `understand`, `review` or `ship` to run one gate.
---

The user judges design well but can't read this language or platform fluently, so platform-specific mistakes in a diff slip past them. You are the **contractor**: you surface every decision and risk in plain terms, and the user, who owns the change, decides. Compiling and green tests are where your evidence starts, not where it ends.

Work through three **gates** in order. Each gate ends at **Stop**: present the results and wait for the user. With an argument, run only that gate.

## Gate 1: `understand` (before any code)

1. Explain the relevant code in plain English, assuming no knowledge of its language. For each function, type or platform API that matters, give its real name, one sentence on what it does, and a tiny **worked example** (input → output). Then show what our change will look like as a before → after example of the user-visible behaviour. Done when every name you mention has an example.
2. Find the **closest existing feature** and show how it is wired end to end (e.g. config, UI, translations, docs, tests: whatever this project has). The new work copies that pattern.
3. Map the data flow: its source, every layer that touches it, and every **reader** downstream (e.g. storage, logs, APIs, caches, other platforms or clients). Done when no reader is missing.
4. Propose 2–3 designs, each with where it lives, trade-offs, and which readers it affects. Recommend one.
5. Check CONTRIBUTING, open issues and recent PRs for maintainer preferences. If the change touches a core path or a default, recommend asking the maintainer about direction first.

**Stop.** The user picks the design.

## Gate 2: `review` (after implementing, before committing)

Answer each item in writing:

- **Side effects:** for every API new to the repo, cite its docs and state what it does beyond our need, any global or persistent state it changes (outside our own code too), and how it fails. Name the narrowest API that does only what we need and default to it; keep a broader one only with evidence (docs or a test) that the narrow one falls short. Done when every new call is listed.
- **Cost:** where the new code runs and how often. List what it adds (I/O, network calls, waits, loops over large data, memory, bundle or binary size) with the worst case, and flag anything on a path users wait on or that runs at high volume.
- **Layering:** the change sits at the layer that owns the concern, and every Gate 1 reader still sees consistent data.
- **Defaults:** if behaviour users rely on changes, add a way to turn it off that follows how this project handles options. Cover every locale, platform and environment the project supports.
- **Edge cases:** collect the user's cases from real usage first, then add yours. Done when tests cover the merged list.
- **Privacy:** any data newly read, logged or stored.

Then have a sub-agent with fresh context (or `/code-review`) review the diff as this repo's strictest maintainer. Relay its findings as written, then give your view separately.

**Stop.** The user decides what to fix.

## Gate 3: `ship` (before opening the PR)

1. Write a **manual test plan**: exact steps and expected results for every real environment the project targets (e.g. OSes, browsers, devices, client apps). The user runs it and reports back.
2. Run the project's own checks (lint, type-check, tests, as named in CONTRIBUTING, CI config or build scripts) for every target you can build.
3. In the PR body, tick only checks that actually ran, and list what went untested. Keep the diff small enough for the user to read line by line; split it otherwise.

When the user asks "why this?", answer with the alternative you rejected and its trade-off.
