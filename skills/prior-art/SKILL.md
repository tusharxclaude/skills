---
name: prior-art
description: Prior art first, then code. Learn how a thing is done well from official guidelines, practitioners and real open-source code, then bring it into this project in small proven steps. Use when adopting a platform feature, design language, library, protocol or pattern new to the project, when modernising something dated, or when the user asks to look at how others do it.
---

# Prior art

**Don't be a hero**: find the closest thing that already works, copy its simplest version, then earn every addition. New things **fail silently**: code compiles, tests pass, and the feature was never on. So hold a **baseline** from the first minute and compare against it at every step.

Size the run first:

- **Question**: one lane of step 2, then answer.
- **Small change**, a file or two and easy to undo: all six steps, with the lanes done yourself, and related edits kept as one step.
- **Large change**, many files or hard to undo: all six steps in full, with the lanes run in parallel.

## 1. Become one with the code

Read the project before the web. Find:

- the versions that matter: language, toolchain, platform, oldest supported target
- what already covers part of this, and what must not change
- decisions already written down (ADRs, specs, `AGENTS.md`)

Then capture the baseline with the real thing running: a screenshot, a timing, an output, a passing test run. If you cannot observe it yet, build the smallest harness that can, kept outside the project and fed sample data.

*Done when* you have a saved baseline that covers the edge cases as well as the main path, and one sentence saying what "better" will look like, which someone else could check.

## 2. Search three lanes

Each lane answers a question the others cannot:

| Lane | Answers | Best source |
|---|---|---|
| **Authority** | What is right, and what is forbidden? | Official guidelines, specs, release notes, and the installed source, headers or types |
| **Practitioners** | What goes wrong? | Dated posts, forum threads, talks |
| **Implementations** | What does working code look like? | Source of respected projects with your constraints, plus their issues and fix commits |

For a large change, when subagents are available and the user is happy with them, give each lane one on a cheaper model, using the briefs in [LANES.md](LANES.md). Otherwise take the lanes in turn yourself: the governing guideline, one first-hand account of it going wrong, and two implementations. Go on only while sources still disagree or surprise you.

Fetch tools often hand back a paraphrase. **Verified** means you read the original words or code; when it matters, settle it from the installed copy.

Search terms leave the machine, so describe the problem generically, without project, customer or personal names.

*Done when* all three lanes have an answer or a stated gap, each claim carries a link or file path and is marked **verified**, **opinion** or **unverified**, and each implementation was confirmed in source rather than from its README.

## 3. Turn findings into decisions

Write a short list: **adopt**, **reject** (with the reason), **test**. When sources disagree, the running system outranks the installed source, which outranks official docs, which outrank blogs. A disagreement you cannot settle by reading goes under **test**.

Rejecting is half the value: guidelines usually say where *not* to use the new thing. Weigh a warning by how likely its source says the harm is, as well as how bad. When the harm is rare and rejecting leaves "better" out of reach, adopt and report the risk.

Settle technical choices yourself and say what you chose. A choice that changes what the product does goes to the user; if you cannot ask, keep today's behaviour and put the choice in your report. Enforcing what the project already declares (a schema constraint, a type, a documented rule) is a fix, so make it.

*Done when* every finding you will act on sits in one of the three, and each adopt item is needed to reach "better" from step 1.

## 4. Build the dumbest thing end to end

Take one thin slice through every layer, from source to the artifact a user would run. Then prove the new thing is **on** by observing it, not by reading your own code. If it matches the baseline where you predicted a difference, stop there: something underneath is off (a build flag, a version stamp, a feature gate, a cache), and nothing you add on top will show.

*Done when* the baseline and the slice, side by side, differ in the way you predicted.

## 5. Add one thing at a time

For each item on the adopt list: predict what will change, change only that, look at the result, then keep it or throw it away. Look at the raw output itself (the image, the bytes, the log), because a summary hides what you did not think to measure.

- Compare old and new under the same conditions, alternating runs. If the old version suddenly measures well too, the measurement broke.
- Measure before optimising, and let the numbers choose the target.
- Run a check only when its result could change what ships, and keep each under a minute or so.
- An addition that shows no gain comes out, even when a source recommended it. Equal results with less code is a win.

*Done when* every item is kept with evidence or discarded.

## 6. Leave the happy path

Check where it will really live:

- the oldest supported target, or its fallback forced on
- the build machine's toolchain, through the same script that ships
- awkward input and settings: extremes, empty, accessibility, slow, offline
- the edge cases in the baseline, for anything you made worse
- the shipped artifact, downloaded or installed the way a user gets it

Then go back to the complaint that started this and look for a second cause on the same path. Fix it if it is small; otherwise report it.

Record the work where the project keeps decisions: what was chosen, what was rejected and why, and the gotchas that cost time.

*Done when* each line is checked or named as untested, and the final version has been tested against the "better" sentence from step 1. Report that result first, met or not, then the evidence against the baseline, then what is untested.
