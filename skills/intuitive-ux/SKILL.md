---
name: intuitive-ux
description: A product/UX mindset for making any feature feel obvious and effortless — start from how people actually behave (including their workarounds), let the app do work it already has the information for, cut steps without ever surprising the user or silently getting things wrong, and keep behaviour consistent across web and mobile. Use this whenever the user shares an observation about how people use the product ("users keep doing X, then Y"), asks for UX recommendations, wants to simplify or speed up a flow, is designing a new screen, form, shortcut, default, notification, timer or onboarding step, or asks you to review a change for usability — even if they never say "UX".
---

# Intuitive UX

An intuitive product is one where the next step is obvious, the app already
knows what it reasonably can, and nothing happens behind the user's back.
Every recommendation should **save effort without costing trust**: a
silently wrong result is worse than one extra tap, because people rely on
what the app shows them later.

Think about the real context of use. In a baby tracker that means one hand,
little sleep, constant interruptions and two caregivers on different devices.
Every product has an equivalent. Design for that person, not for a calm
person at a desk.

## 1. Start from observed behaviour

Before proposing anything, state the behaviour in one sentence, including any
workaround:

> "People create the breast feed when it starts, then reopen it when it ends
> to type the minutes."

Then pull out:

- **Intent:** what they're actually trying to do.
- **Friction:** what they repeat, return to, skip or get wrong.
- **Knowledge:** what the app already knows that could remove that friction
  (timestamps, previous entries, the current time, the last choice made).
- **Moment:** when the user is present and paying attention, so you know when
  they can confirm something.

Workarounds are the strongest signal there is. Design for them rather than
against them. If you can't write the sentence, ask; don't invent a problem.

## 2. Principles

1. **Let the app do the remembering and the maths.** Prefill, default,
   calculate and carry forward whatever can be inferred from data already
   there. Defaults should be the most likely choice, such as the last side
   used or "now", rather than an arbitrary first option.
2. **Fewest steps for the common case, a clear path for the rest.** Optimise
   the 80% path, but never make the unusual case impossible or hidden.
3. **No surprises.** Anything the app does on its own must be **visible**
   (marked as suggested or calculated), **reversible** (clear, undo, edit) and
   **narrowly triggered** (only where the observed behaviour happens).
4. **Never overwrite what the user entered.** User input always wins over
   inference, and automatic behaviour stops once the user takes over.
5. **Plausibility guards.** Only act automatically when the inputs make
   sense: a recent time window, nothing in the future, values within the
   model's real limits. Outside those limits, fall back to doing nothing.
6. **Confirm by the user's own action.** Fill in rather than submit. Suggest
   rather than send. Irreversible or outward-facing actions need an explicit tap.
7. **Clear feedback.** Every action shows its result immediately: saved,
   failed, pending, or what changed. Errors say how to fix them.
8. **Don't nag.** Avoid prompts, confirmations and dialogs that are set off by
   the app's own changes. For example, a prefilled value shouldn't trigger
   "discard changes?" when the user touched nothing.
9. **Consistency.** The same rule behaves the same way on every client (web,
   iOS, widgets, voice shortcuts) and matches existing patterns in the app.
   Reuse existing components and wording before inventing new ones.
10. **Accessible by default.** Real labels, enough tap-target size, works with
    VoiceOver and the keyboard, and doesn't rely on colour alone.

## 3. Choose the lightest change that fits

Rank the options by cost and risk, and recommend the lightest one that removes
the friction:

| Level | Examples | Typical cost |
|---|---|---|
| **Better default or copy** | Smarter default value, clearer label, reordered fields | Minutes, no risk |
| **Suggestion** | "Finished now · 23 min" button, "Same as last time" chip | Small, user confirms |
| **Automatic, visible and reversible** | Auto-fill on open with a "Calculated · Clear" hint | Small, needs the guards above |
| **New capability or state** | Start/stop timer, live activity, sync between devices | Schema, API and every client |

Present the bigger options as a later phase, and only when the evidence
supports them.

## 4. Check the edge cases before recommending

Go through these for any automatic or new behaviour:

- **Old or odd data:** someone opens a record from yesterday or last month.
- **Editing for another reason:** they opened it only to fix a note.
- **Values that depend on each other:** an input changes after something was
  calculated from it.
- **Drafts and caches:** stale values coming back from saved drafts or
  offline state.
- **Several devices or people:** the other caregiver or the other device.
- **Entry points:** create versus edit, quick actions, widgets, voice or Siri,
  notifications.
- **Failure:** offline, the save fails, the user retries.

## 5. Make it testable

Put inferred or derived behaviour in a small **pure function** for each
client, with the same written rule. Unit-test the limits (boundaries, the
future, too old, existing values left alone). Add one end-to-end test for the
main path. Note anything you couldn't verify, such as native builds or real
devices.

## How to present recommendations

Keep it short and focused on the decision:

1. **What people are doing:** one line, the observed behaviour and its friction.
2. **What exists today:** relevant fields, screens and limits, with
   `file:line` references; say whether a backend change is needed.
3. **Recommendation:** the lightest fitting change, its trigger, and only the
   guards and edge cases that actually apply.
4. **Later phase,** if any, with its extra cost.
5. **Tests,** then a one-line offer to implement.

## Worked example (baby tracker)

**What people are doing:** parents log a breast feed when it starts, then come
back to type the minutes when it ends.

**What exists today:** only the start `time` and a `duration` (0 = unset) are
stored. There is one create/edit form on web and one on iOS. No backend
change is needed.

**Recommendation:**
- Trigger: when editing a breast feed with no minutes that started in the
  last 3 hours, prefill the minutes with start→now, rounded and clamped to
  1–1440.
- Show it as "Calculated from start time · Clear", and recalculate when the
  start time changes until the user types.
- Treat the prefilled value as the form's starting point, so closing doesn't
  ask to discard.
- Save still stores it.

**Later phase:** a real start/stop timer with an in-progress state and a live
activity.

**Tests:** a shared pure helper, `inferFeedMinutes(start, now)`, with unit
tests on each client, plus one end-to-end edit-and-save test.
