# skills

Personal skills for Claude Code.

| Skill | What it does |
| --- | --- |
| [`unfamiliar-codebase`](skills/unfamiliar-codebase/SKILL.md) | A gated workflow (understand → review → ship) for building in a language or codebase you don't know, so that you make the decisions instead of the AI. |
| [`architecture-story`](skills/architecture-story/SKILL.md) | Click-by-click architecture slides with service logos. The agent writes a ~60-line JSON spec (zones, nodes, beats) and a zero-dependency Python script compiles the interactive HTML. |
| [`intuitive-ux`](skills/intuitive-ux/SKILL.md) | A product/UX mindset for making features feel obvious: start from how people actually behave (including workarounds), let the app do work it already has the data for, cut steps without surprising users or silently getting things wrong, and keep web and mobile consistent. |
| [`prior-art`](skills/prior-art/SKILL.md) | Learn how a thing is done well before building it: read the official guidelines, first-hand accounts and real open-source code, decide what to adopt, then add it in small steps, each proven against a saved baseline. Works in any language. Inspired by Andrej Karpathy's [training recipe](https://karpathy.github.io/2019/04/25/recipe/) and [autoresearch](https://github.com/karpathy/autoresearch). |

## Install

As a plugin:

```
/plugin marketplace add tusharxclaude/skills
/plugin install tusharxclaude-skills@tusharxclaude-skills
```

Or copy a skill folder into `~/.claude/skills/`.
