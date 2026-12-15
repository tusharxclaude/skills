---
name: architecture-story
description: Architecture storytelling slides as a self-contained interactive HTML diagram that builds up click by click with service logos. Use when asked for an architecture walkthrough, progressive system diagram, or visual how-it-works story.
---

Compile progressive architecture decks from a compact JSON spec via [`scripts/build_story.py`](scripts/build_story.py). Python emits all HTML, CSS, brand SVGs, Bezier wire routing, and keyboard controls so token spend stays strictly on the story spec.

## Steps

1. **Survey the system into zones and beats.** Group components into 2–4 spatial **zones** ("what lives where", e.g. `Outside`, `Control Plane`, `Data / Edge`) and sequence 5–8 narrative **beats** (from user entry or install through steady state and edge cases).
   *Done when:* every architecture component belongs to one `zone` and enters on the exact `beat` that explains why it exists.
2. **Write the JSON spec** (e.g. `docs/<name>-story.json`) matching the schema below.
   *Done when:* every `short` label is ≤ 18 characters, every `icon` uses a built-in slug (or inline `<svg>`), and every beat's `wires` connect nodes already revealed in `add` up to that beat.
3. **Compile the HTML deck:**
   ```bash
   python3 <skill_dir>/scripts/build_story.py docs/<name>-story.json -o docs/<name>-story.html
   ```
   *Done when:* `build_story.py` exits `0` and prints the compiled zone, node, and beat counts.
4. **Deliver the visual.** When `html_preview` and `html_render` are available in the harness, run `html_preview` at `width: 728` (`consoleMessages` empty) and pass its `contentHeight` (+12px cushion) to `html_render`. Otherwise return the clickable link to the compiled `.html` file.
   *Done when:* the interactive deck is rendered inline (or linked) with all zones visible inside the frame.

## Spec schema

`add` accumulates across beats automatically: list a node once on the beat where it first appears. `focus` defaults to `add`, `inspect` defaults to `focus[0]`, and active `zones` default to touched nodes. For optional zone `footer` and live `status_bar` pointer flips, read [`examples/hush.json`](examples/hush.json).

```json
{
  "title": "System Architecture — Visual Story",
  "metric_label": "Idle floor:",
  "metric_compare": "Legacy $54",
  "cost_prefix": "Idle: ",
  "zones": [
    { "id": "ext", "title": "Outside", "tag": "Actors", "cols": 1 },
    { "id": "core", "title": "Control plane", "tag": "Shared", "cols": 2 },
    { "id": "edge", "title": "Edge and runtime", "tag": "Scales to zero", "cols": 2 }
  ],
  "nodes": [
    {
      "id": "api",
      "zone": "core",
      "icon": "aws-lambda",
      "short": "Control API",
      "name": "Control API (AWS Lambda)",
      "role": "Hono, stamps sites",
      "cost": "$0.00 / mo",
      "desc": "Handles auth, project creation, and edge route updates.",
      "span": 1
    }
  ],
  "beats": [
    {
      "kicker": "Install and login",
      "title": "One-sentence headline naming the architectural move",
      "body": "1–2 sentences explaining <strong>only the new nodes and wires</strong> added on this beat.",
      "metric": "$0.55/mo",
      "add": ["user", "api"],
      "wires": [["user", "api"]]
    }
  ]
}
```

- **Copy rules:** write plain sentence-case words. Zone titles carry no numbers, tags and roles use commas instead of `·`, and `kicker` is a short screen-reader and tooltip name for the beat that never renders as a heading.
- **Wire styles:** `[from, to]` (animated primary), `[from, to, "past"]` (subtle background), `[from, to, "info"]` (AI/MCP blue), `[from, to, "warn"]` (rollback/guard amber), `[from, to, "danger"]` (alert red).
- **Built-in `icon` slugs:** `user`, `browser`, `visitors`, `mobile`, `cli`, `hush`, `github`, `gitlab`, `docker`, `kubernetes`, `terraform`, `cloudflare`, `vercel`, `claude`, `openai`, `gemini`, `mcp`, `aws-route53`, `aws-cloudfront`, `aws-kvs`, `aws-apigw`, `aws-lambda`, `aws-ec2`, `aws-ecs`, `aws-s3`, `aws-dsql`, `aws-dsql-opt`, `aws-dynamodb`, `aws-step-functions`, `aws-codebuild`, `aws-eventbridge`, `aws-sqs`, `aws-budgets`, `aws-cloudwatch`, `aws-acm`, `aws-iam`, `aws-waf`, `aws-ssm`, `aws-cognito`, `aws-bedrock`, `postgres`, `sqlite`, `redis`, `clickhouse`, `kafka`, `supabase`, `stripe`, `oauth`, `webhook`, `server`. AWS slugs are the official AWS Architecture Icons and brand slugs are the real logos, vendored into `scripts/icons_vendor.py` by `scripts/vendor_icons.py` (maintainers only; needs npm). `aws-dsql` shows the Aurora icon and `aws-kvs` shows the CloudFront Functions glyph, because the official set has no Aurora DSQL or KeyValueStore icon. Use of AWS icons is subject to the [AWS trademark guidelines](https://aws.amazon.com/trademark-guidelines/). Unknown slugs auto-render a deterministic 2-letter monogram badge; run `python3 <skill_dir>/scripts/build_story.py --list-icons` for aliases.
