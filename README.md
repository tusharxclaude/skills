# skills

Personal skills for Claude Code.

| Skill | What it does |
| --- | --- |
| [`unfamiliar-codebase`](skills/unfamiliar-codebase/SKILL.md) | A gated workflow (understand → review → ship) for building in a language or codebase you don't know, so that you make the decisions instead of the AI. |
| [`architecture-story`](skills/architecture-story/SKILL.md) | Click-by-click architecture slides with service logos. The agent writes a ~60-line JSON spec (zones, nodes, beats) and a zero-dependency Python script compiles the interactive HTML. |

## Install

As a plugin:

```
/plugin marketplace add tusharxclaude/skills
/plugin install tusharxclaude-skills@tusharxclaude-skills
```

Or copy a skill folder into `~/.claude/skills/`.
