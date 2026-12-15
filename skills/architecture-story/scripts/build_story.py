#!/usr/bin/env python3
"""Compile a compact JSON architecture story spec into a self-contained interactive HTML deck."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Any

from icons import ALIASES, ICONS, resolve_icon


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def validate_and_normalize(spec: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(spec, dict):
        fail("root of spec must be a JSON object")

    zones_raw = spec.get("zones")
    if not isinstance(zones_raw, list) or not (1 <= len(zones_raw) <= 5):
        fail("'zones' must be a list of 1 to 5 zone objects")

    zones: list[dict[str, Any]] = []
    zone_ids: dict[str, dict[str, Any]] = {}
    for idx, z in enumerate(zones_raw):
        zid = str(z.get("id", "")).strip()
        if not zid or zid in zone_ids:
            fail(f"zone #{idx + 1} missing unique 'id'")
        norm_z = {
            "id": zid,
            "title": re.sub(r"^\s*\d+[.)]\s*", "", str(z.get("title") or zid)),
            "tag": str(z.get("tag") or ""),
            "cols": int(z.get("cols") or (1 if idx == 0 and len(zones_raw) >= 3 else 2)),
            "width": float(z.get("width") or (1.02 if int(z.get("cols") or 1) == 1 else 1.85)),
            "footer": z.get("footer"),
            "status_bar": z.get("status_bar"),
        }
        zones.append(norm_z)
        zone_ids[zid] = norm_z

    nodes_raw = spec.get("nodes")
    if not isinstance(nodes_raw, list) or not nodes_raw:
        fail("'nodes' must be a non-empty list of service node objects")

    nodes: dict[str, dict[str, Any]] = {}
    zone_nodes: dict[str, list[dict[str, Any]]] = {z["id"]: [] for z in zones}
    logos: dict[str, str] = {}

    for idx, n in enumerate(nodes_raw):
        nid = str(n.get("id", "")).strip()
        if not nid or nid in nodes:
            fail(f"node #{idx + 1} missing unique 'id'")
        zid = str(n.get("zone", "")).strip()
        if zid not in zone_ids:
            fail(f"node '{nid}' references unknown zone '{zid}' (valid: {list(zone_ids)})")
        full_name = str(n.get("name") or n.get("short") or nid)
        short_name = str(n.get("short") or full_name)
        norm_n = {
            "id": nid,
            "zone": zid,
            "short": short_name,
            "name": full_name,
            "role": str(n.get("role") or ""),
            "where": str(n.get("where") or zone_ids[zid]["title"].split(".", 1)[-1].strip()),
            "cost": str(n.get("cost") or ""),
            "desc": str(n.get("desc") or full_name),
            "span": int(n.get("span") or 1),
        }
        nodes[nid] = norm_n
        zone_nodes[zid].append(norm_n)
        logos[nid] = resolve_icon(str(n.get("icon") or nid), short_name)

    beats_raw = spec.get("beats")
    if not isinstance(beats_raw, list) or not beats_raw:
        fail("'beats' must be a non-empty list of story beats")

    cumulative_visible: list[str] = []
    beats: list[dict[str, Any]] = []
    total = len(beats_raw)

    for idx, b in enumerate(beats_raw):
        bnum = idx + 1
        added = [str(x) for x in b.get("add", [])]
        removed = {str(x) for x in b.get("remove", [])}
        for nid in added:
            if nid not in nodes:
                fail(f"beat #{bnum} 'add' references unknown node '{nid}'")
            if nid not in cumulative_visible:
                cumulative_visible.append(nid)
        if removed:
            cumulative_visible = [x for x in cumulative_visible if x not in removed]

        if "visible" in b:
            vis = [str(x) for x in b["visible"]]
            for nid in vis:
                if nid not in nodes:
                    fail(f"beat #{bnum} 'visible' references unknown node '{nid}'")
        else:
            vis = list(cumulative_visible)

        if not vis:
            fail(f"beat #{bnum} has zero visible nodes; pass 'add' with 1..5 node ids")

        focus = [str(x) for x in b.get("focus", added if added else [vis[-1]])]
        for nid in focus:
            if nid not in nodes:
                fail(f"beat #{bnum} 'focus' references unknown node '{nid}'")

        inspect_id = str(b.get("inspect") or (focus[0] if focus else vis[0]))
        if inspect_id not in nodes:
            fail(f"beat #{bnum} 'inspect' references unknown node '{inspect_id}'")

        wires_norm: list[list[str]] = []
        vis_set = set(vis)
        for w in b.get("wires", []):
            if not isinstance(w, list) or len(w) < 2:
                fail(f"beat #{bnum} wire '{w}' must be [from, to] or [from, to, style]")
            src, dst = str(w[0]), str(w[1])
            style = str(w[2]) if len(w) >= 3 else "active"
            if src not in nodes or dst not in nodes:
                fail(f"beat #{bnum} wire [{src}, {dst}] references unknown node")
            if src not in vis_set or dst not in vis_set:
                fail(f"beat #{bnum} wire [{src}, {dst}] connects a hidden node (visible: {vis})")
            wires_norm.append([src, dst, style])

        if "zones" in b:
            active_zones = [str(z) for z in b["zones"]]
        else:
            touched = set(focus) | {w[0] for w in wires_norm if w[2] != "past"} | {w[1] for w in wires_norm if w[2] != "past"}
            active_zones = list({nodes[nid]["zone"] for nid in touched if nid in nodes})

        raw_kicker = str(b.get("kicker") or f"Step {bnum}").strip()
        kicker = f"Step {bnum} of {total}: {raw_kicker}" if not raw_kicker.lower().startswith("step ") else raw_kicker

        beats.append({
            "kicker": kicker,
            "title": str(b.get("title") or f"Step {bnum}"),
            "body": str(b.get("body") or ""),
            "metric": str(b.get("metric") or ""),
            "visible": vis,
            "focus": focus,
            "inspect": inspect_id,
            "zones": active_zones,
            "status": b.get("status") or {},
            "wires": wires_norm,
        })

    return {
        "title": str(spec.get("title") or "System Architecture — Visual Story"),
        "metric_label": str(spec.get("metric_label") or ""),
        "metric_compare": str(spec.get("metric_compare") or ""),
        "cost_prefix": str(spec.get("cost_prefix", "Cost: ")),
        "zones": zones,
        "zone_nodes": zone_nodes,
        "nodes": nodes,
        "logos": logos,
        "beats": beats,
    }


def render_html(data: dict[str, Any]) -> str:
    zones = data["zones"]
    zone_nodes = data["zone_nodes"]
    col_template = " ".join(f"minmax(0, {z['width']:.2f}fr)" for z in zones)
    has_metric = any(b["metric"] for b in data["beats"])

    zones_html_parts: list[str] = []
    for z in zones:
        zid = html.escape(z["id"])
        ztitle = html.escape(z["title"])
        ztag = f'<span class="zone-tag">{html.escape(z["tag"])}</span>' if z["tag"] else ""
        grid_cls = "zone-col-1" if z["cols"] == 1 else f"zone-grid-{min(max(z['cols'], 2), 3)}"

        cards_html = []
        for n in zone_nodes[z["id"]]:
            span_attr = f' style="grid-column: span {n["span"]};"' if n["span"] > 1 else ""
            cards_html.append(f'<div class="svc" data-id="{html.escape(n["id"])}"{span_attr}></div>')

        extra_bottom = ""
        if isinstance(z.get("footer"), list) and len(z["footer"]) == 2:
            extra_bottom = (
                f'<div class="kvs-banner">'
                f'<span>{z["footer"][0]}</span>'
                f'<span>{html.escape(str(z["footer"][1]))}</span></div>'
            )
        elif isinstance(z.get("status_bar"), dict):
            sb = z["status_bar"]
            sbid = html.escape(str(sb.get("id") or z["id"]))
            sbleft = html.escape(str(sb.get("left") or ""))
            sbdef = html.escape(str(sb.get("default") or ""))
            extra_bottom = (
                f'<div class="kvs-banner" data-sbid="{sbid}">'
                f'<span class="sb-left">{sbleft}</span>'
                f'<span class="kvs-ptr sb-val">{sbdef}</span></div>'
            )

        zones_html_parts.append(
            f'<div class="zone" id="zone-{zid}">'
            f'<div class="zone-hdr"><span>{ztitle}</span>{ztag}</div>'
            f'<div class="{grid_cls}">{"".join(cards_html)}</div>'
            f'{extra_bottom}</div>'
        )

    metric_html = ""
    if has_metric:
        mlabel = f'<span>{html.escape(data["metric_label"])}</span>' if data["metric_label"] else ""
        mcomp = f'<span class="vs">{html.escape(data["metric_compare"])}</span>' if data["metric_compare"] else ""
        metric_html = f'<div class="cost-meter" id="metricBox">{mlabel}<b id="metricVal"></b>{mcomp}</div>'

    payload_json = json.dumps(
        {
            "costPrefix": data["cost_prefix"],
            "logos": data["logos"],
            "services": data["nodes"],
            "beats": data["beats"],
        },
        ensure_ascii=False,
    ).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{html.escape(data["title"])}</title>
<style>
  :root {{
    --_bg: var(--background, #f6f8f5);
    --_fg: var(--foreground, #18211c);
    --_muted: var(--muted-foreground, #5c6860);
    --_card: var(--card, #ffffff);
    --_sec: var(--secondary, #eef2ed);
    --_border: var(--border, #d4dbd2);
    --_ring: var(--ring, #6b8e78);
    --_pri: var(--primary, #2e6b4d);
    --_pri-fg: var(--primary-foreground, #ffffff);
    --_ok: var(--success, #1f7a45);
    --_warn: var(--warning, #d99026);
    --_err: var(--destructive, #dc2626);
    --_info: var(--info, #3b76b6);
    --_code: var(--code-background, #eef1ec);
    --_rad: var(--radius, 10px);
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{
      --_bg: var(--background, #0e1311);
      --_fg: var(--foreground, #e8ece6);
      --_muted: var(--muted-foreground, #9aa59e);
      --_card: var(--card, #161c19);
      --_sec: var(--secondary, #1f2723);
      --_border: var(--border, #2a332e);
      --_ring: var(--ring, #7fa88e);
      --_pri: var(--primary, #7fd09a);
      --_pri-fg: var(--primary-foreground, #0e1311);
      --_ok: var(--success, #7fd09a);
      --_warn: var(--warning, #e6b04f);
      --_err: var(--destructive, #f07a6e);
      --_info: var(--info, #8db4dc);
      --_code: var(--code-background, #111614);
    }}
  }}
  *, *::before, *::after {{ box-sizing: border-box; }}
  html, body {{
    margin: 0;
    padding: 0;
    font-family: var(--font-sans, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif);
    background: var(--_bg);
    color: var(--_fg);
    -webkit-font-smoothing: antialiased;
  }}
  .story-root {{
    width: 100%;
    display: flex;
    flex-direction: column;
    gap: 12px;
    user-select: none;
  }}
  .ctrl-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
  }}
  .step-pills {{ display: flex; align-items: center; gap: 5px; flex-wrap: wrap; }}
  .step-pill {{
    appearance: none;
    border: 1px solid var(--_border);
    background: var(--_card);
    color: var(--_muted);
    font: inherit;
    font-size: 13px;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
    height: 30px;
    min-width: 30px;
    padding: 0 9px;
    border-radius: calc(var(--_rad) - 3px);
    cursor: pointer;
    transition: transform 140ms cubic-bezier(0.23, 1, 0.32, 1), border-color 160ms ease, background-color 160ms ease, color 160ms ease;
  }}
  .step-pill:hover {{ border-color: var(--_ring); color: var(--_fg); }}
  .step-pill:active {{ transform: scale(0.96); }}
  .step-pill.done {{ color: var(--_fg); background: var(--_sec); }}
  .step-pill.active {{ background: var(--_pri); color: var(--_pri-fg); border-color: var(--_pri); }}
  .cost-meter {{
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 4px 10px;
    border-radius: 999px;
    border: 1px solid var(--_border);
    background: var(--_card);
    font-size: 11.5px;
    color: var(--_muted);
  }}
  .cost-meter b {{ font-family: var(--font-mono, ui-monospace, monospace); color: var(--_ok); font-weight: 700; }}
  .cost-meter .vs {{ text-decoration: line-through; color: var(--_muted); font-family: var(--font-mono, ui-monospace, monospace); }}
  .nav-btns {{ display: flex; align-items: center; gap: 6px; }}
  .nav-btn {{
    appearance: none;
    border: 1px solid var(--_border);
    background: var(--_card);
    color: var(--_fg);
    font: inherit;
    font-size: 12.5px;
    font-weight: 600;
    height: 32px;
    padding: 0 12px;
    border-radius: calc(var(--_rad) - 3px);
    cursor: pointer;
    transition: transform 130ms cubic-bezier(0.23, 1, 0.32, 1), background-color 150ms ease;
  }}
  .nav-btn:hover:not(:disabled) {{ background: var(--_sec); }}
  .nav-btn:active:not(:disabled) {{ transform: scale(0.97); }}
  .nav-btn:disabled {{ opacity: 0.4; cursor: not-allowed; }}
  .nav-btn.primary {{ background: var(--_pri); color: var(--_pri-fg); border-color: var(--_pri); }}
  .nav-btn.primary:hover:not(:disabled) {{ filter: brightness(1.07); background: var(--_pri); }}
  .narrative {{
    background: var(--_card);
    border: 1px solid var(--_border);
    border-radius: var(--_rad);
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 5px;
    min-height: 96px;
  }}
  .sr-only {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }}
  .nar-title {{ font-size: 20px; font-weight: 650; letter-spacing: -0.015em; line-height: 1.25; text-wrap: balance; }}
  .nar-body {{ font-size: 14px; line-height: 1.55; color: var(--_muted); max-width: 62ch; user-select: text; }}
  .hint {{ text-wrap: balance; margin: 0; padding: 0 16px; font-size: 12px; color: var(--_muted); }}
  :focus-visible {{ outline: 2px solid var(--_ring); outline-offset: 2px; }}
  .nar-body strong, .nar-body b {{ color: var(--_fg); font-weight: 600; }}
  .map-stage {{
    position: relative;
    width: 100%;
    display: grid;
    grid-template-columns: {col_template};
    gap: 8px;
    min-height: 436px;
  }}
  svg.wires-layer {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 2;
    overflow: visible;
  }}
  .zone {{
    position: relative;
    min-width: 0;
    background: transparent;
    border: 1.5px dashed var(--_border);
    border-width: 1.5px 0 0;
    border-radius: 0;
    padding: 34px 8px 10px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 8px;
    transition: border-color 220ms ease, opacity 220ms ease;
  }}
  .zone.zone-hot {{ border-style: solid; border-color: var(--_ring); }}
  .zone-hdr {{
    position: absolute;
    top: 9px;
    left: 10px;
    right: 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 4px;
    font-size: 13px;
    font-weight: 600;
    color: var(--_fg);
  }}
  .zone-tag {{
    font-weight: 400;
    font-size: 12px;
    color: var(--_muted);
  }}
  .zone-col-1 {{ display: flex; flex-direction: column; justify-content: space-around; height: 100%; gap: 8px; min-width: 0; }}
  .zone-grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 7px; }}
  .zone-grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 7px; }}
  .svc {{
    position: relative;
    z-index: 4;
    min-width: 0;
    background: var(--_card);
    border: 1px solid var(--_border);
    border-radius: calc(var(--_rad) - 2px);
    padding: 7px;
    display: flex;
    align-items: center;
    gap: 7px;
    cursor: pointer;
    min-height: 58px;
    transition: opacity 240ms cubic-bezier(0.23, 1, 0.32, 1), transform 240ms cubic-bezier(0.23, 1, 0.32, 1), border-color 180ms ease, box-shadow 180ms ease;
  }}
  .svc.hidden-node {{ opacity: 0.08; transform: scale(0.94); pointer-events: none; filter: grayscale(1); }}
  .svc.past-node {{ opacity: 1; background: var(--_card); }}
  .svc.past-node .svc-logo {{ opacity: 0.84; }}
  .svc.focus-node {{
    opacity: 1;
    background: var(--_card);
    border-color: var(--_pri);
    box-shadow: 0 0 0 2px color-mix(in srgb, var(--_pri) 24%, transparent);
    transform: translateY(-1px);
  }}
  .svc.selected-node {{ outline: 2px solid var(--_info); outline-offset: 1px; }}
  .svc:focus-visible {{ outline: 2px solid var(--_ring); outline-offset: 2px; }}
  .svc:hover:not(.hidden-node) {{ border-color: var(--_fg); }}
  .svc:active:not(.hidden-node) {{ transform: scale(0.97); }}
  .svc-logo {{ width: 30px; height: 30px; border-radius: 7px; flex: none; display: grid; place-items: center; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.16); }}
  .svc-logo svg {{ width: 30px; height: 30px; display: block; }}
  .svc-txt {{ min-width: 0; flex: 1; display: flex; flex-direction: column; gap: 1px; }}
  .svc-name {{ font-size: 11px; font-weight: 700; line-height: 1.2; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .svc-role {{ font-size: 11px; line-height: 1.22; color: var(--_muted); display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }}
  .new-dot {{
    position: absolute;
    top: -5px;
    right: -5px;
    background: var(--_pri);
    width: 11px;
    height: 11px;
    border: 2px solid var(--_card);
    border-radius: 50%;
    opacity: 0;
    transform: scale(0.8);
    transition: opacity 180ms ease, transform 180ms cubic-bezier(0.23, 1, 0.32, 1);
  }}
  .svc.focus-node .new-dot {{ opacity: 1; transform: scale(1); }}
  .kvs-banner {{
    z-index: 4;
    background: var(--_code);
    border: 1px solid var(--_border);
    border-radius: calc(var(--_rad) - 3px);
    padding: 7px 9px;
    font-family: var(--font-mono, ui-monospace, monospace);
    font-size: 11px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    transition: opacity 220ms ease, border-color 220ms ease;
  }}
  .kvs-banner.dim {{ opacity: 0.14; }}
  .kvs-banner.flip {{ border-color: var(--_warn); }}
  .kvs-ptr {{ padding: 1px 6px; border-radius: 4px; background: var(--_card); border: 1px solid var(--_border); font-weight: 700; color: var(--_ok); }}
  .kvs-ptr.warn {{ color: var(--_warn); }}
  .wire-bg {{ fill: none; stroke: var(--_muted); stroke-width: 1.5; opacity: 0.22; }}
  .wire-active {{ fill: none; stroke: var(--_pri); stroke-width: 2.2; stroke-dasharray: 6 5; }}
  @media (prefers-reduced-motion: no-preference) {{ .wire-active {{ animation: march 0.75s linear infinite; }} }}
  @media (prefers-reduced-motion: reduce) {{ *, *::before, *::after {{ transition-duration: 0.01ms !important; }} }}
  .wire-info, .wire-mcp {{ stroke: var(--_info); }}
  .wire-warn {{ stroke: var(--_warn); }}
  .wire-danger {{ stroke: var(--_err); }}
  @keyframes march {{ to {{ stroke-dashoffset: -22; }} }}
  .inspector {{
    border-top: 1px solid var(--_border);
    padding: 14px 16px 0;
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .insp-body {{ flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 3px; }}
  .insp-top {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .insp-top b {{ font-size: 13.5px; }}
  .pill-tag {{ font-size: 11px; font-variant-numeric: tabular-nums; padding: 1px 7px; border-radius: 999px; background: var(--_sec); border: 1px solid var(--_border); }}
  .pill-tag.free {{ color: var(--_ok); font-weight: 600; }}
  .insp-desc {{ max-width: 72ch; font-size: 13px; color: var(--_muted); line-height: 1.45; user-select: text; }}
  @media (max-width: 640px) {{
    .map-stage {{ grid-template-columns: 1fr; min-height: auto; }}
    svg.wires-layer {{ display: none; }}
    .zone-col-1 {{ display: grid; grid-template-columns: 1fr 1fr; }}
  }}
</style>
</head>
<body>
<div class="story-root">
  <div class="ctrl-bar">
    <div class="step-pills" id="pills" role="tablist"></div>
    {metric_html}
    <div class="nav-btns">
      <button class="nav-btn" id="prevBtn" type="button">Back</button>
      <button class="nav-btn primary" id="nextBtn" type="button">Next</button>
    </div>
  </div>
  <div class="narrative">
    <div class="sr-only" id="stepKicker" role="status" aria-live="polite"></div>
    <div class="nar-title" id="stepTitle"></div>
    <div class="nar-body" id="stepBody"></div>
  </div>
  <div class="map-stage" id="stage">
    <svg class="wires-layer" id="wires"></svg>
    {"".join(zones_html_parts)}
  </div>
  <p class="hint">Select a tile to inspect it. Arrow keys change step.</p>
  <div class="inspector">
    <div class="svc-logo" id="inspLogo"></div>
    <div class="insp-body">
      <div class="insp-top">
        <b id="inspName"></b>
        <span class="pill-tag" id="inspWhere"></span>
        <span class="pill-tag free" id="inspCost"></span>
      </div>
      <div class="insp-desc" id="inspDesc"></div>
    </div>
  </div>
</div>
<script>
  const DATA = {payload_json};
  const {{ logos: LOGOS, services: SERVICES, beats: STEPS, costPrefix }} = DATA;
  let curStep = 0;
  let selectedSvc = STEPS[0].inspect;

  document.querySelectorAll('.svc').forEach((el) => {{
    const id = el.dataset.id;
    const s = SERVICES[id];
    el.setAttribute('tabindex', '0');
    el.setAttribute('role', 'button');
    el.setAttribute('aria-label', s.name);
    el.innerHTML = `<span class="new-dot" role="img" aria-label="New in this step"></span><div class="svc-logo">${{LOGOS[id]}}</div><div class="svc-txt"><div class="svc-name">${{s.short || s.name}}</div><div class="svc-role">${{s.role}}</div></div>`;
    const pick = () => {{
      if (el.classList.contains('hidden-node')) return;
      selectedSvc = id;
      renderInspector();
      updateSelectedRing();
    }};
    el.addEventListener('click', pick);
    el.addEventListener('keydown', (e) => {{
      if (e.key === 'Enter' || e.key === ' ') {{ e.preventDefault(); pick(); }}
    }});
  }});

  const pillsEl = document.getElementById('pills');
  STEPS.forEach((_, idx) => {{
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'step-pill';
    b.textContent = String(idx + 1);
    b.title = STEPS[idx].kicker;
    b.setAttribute('aria-label', STEPS[idx].kicker);
    b.addEventListener('click', () => goStep(idx));
    pillsEl.appendChild(b);
  }});

  function updateSelectedRing() {{
    document.querySelectorAll('.svc').forEach((el) => {{
      el.classList.toggle('selected-node', el.dataset.id === selectedSvc && !el.classList.contains('hidden-node'));
    }});
  }}

  function renderInspector() {{
    const s = SERVICES[selectedSvc];
    if (!s) return;
    document.getElementById('inspLogo').innerHTML = LOGOS[selectedSvc];
    document.getElementById('inspName').textContent = s.name;
    document.getElementById('inspWhere').textContent = s.where;
    const costEl = document.getElementById('inspCost');
    costEl.style.display = s.cost ? '' : 'none';
    costEl.textContent = s.cost ? `${{costPrefix}}${{s.cost}}` : '';
    document.getElementById('inspDesc').textContent = s.desc;
  }}

  function drawWires() {{
    const svg = document.getElementById('wires');
    const stage = document.getElementById('stage');
    if (window.innerWidth <= 640) {{ svg.innerHTML = ''; return; }}
    const sr = stage.getBoundingClientRect();
    let out = '';
    STEPS[curStep].wires.forEach(([fromId, toId, style]) => {{
      const aEl = stage.querySelector(`.svc[data-id="${{fromId}}"]`);
      const bEl = stage.querySelector(`.svc[data-id="${{toId}}"]`);
      if (!aEl || !bEl) return;
      const a = aEl.getBoundingClientRect(), b = bEl.getBoundingClientRect();
      const ax = a.left - sr.left + a.width / 2, ay = a.top - sr.top + a.height / 2;
      const bx = b.left - sr.left + b.width / 2, by = b.top - sr.top + b.height / 2;
      let x1 = ax, y1 = ay, x2 = bx, y2 = by;
      const dx = bx - ax, dy = by - ay;
      if (Math.abs(dx) > Math.abs(dy) * 0.8) {{
        x1 = dx > 0 ? a.right - sr.left : a.left - sr.left;
        x2 = dx > 0 ? b.left - sr.left : b.right - sr.left;
      }} else {{
        y1 = dy > 0 ? a.bottom - sr.top : a.top - sr.top;
        y2 = dy > 0 ? b.top - sr.top : b.bottom - sr.top;
      }}
      const cx1 = x1 + (x2 - x1) * 0.45, cx2 = x1 + (x2 - x1) * 0.55;
      const d = `M ${{x1.toFixed(1)}} ${{y1.toFixed(1)}} C ${{cx1.toFixed(1)}} ${{y1.toFixed(1)}}, ${{cx2.toFixed(1)}} ${{y2.toFixed(1)}}, ${{x2.toFixed(1)}} ${{y2.toFixed(1)}}`;
      if (style === 'past') {{
        out += `<path class="wire-bg" d="${{d}}" />`;
      }} else {{
        const cls = style && style !== 'active' ? `wire-${{style}}` : '';
        out += `<path class="wire-bg" d="${{d}}" style="opacity:0.35" /><path class="wire-active ${{cls}}" d="${{d}}" />`;
      }}
    }});
    svg.innerHTML = out;
  }}

  function goStep(idx) {{
    curStep = Math.max(0, Math.min(STEPS.length - 1, idx));
    const st = STEPS[curStep];
    selectedSvc = st.inspect;
    document.getElementById('stepKicker').textContent = st.kicker;
    document.getElementById('stepTitle').textContent = st.title;
    document.getElementById('stepBody').innerHTML = st.body;
    const mv = document.getElementById('metricVal');
    if (mv) mv.textContent = st.metric;
    document.getElementById('prevBtn').disabled = curStep === 0;
    document.getElementById('nextBtn').textContent = curStep === STEPS.length - 1 ? 'Replay' : 'Next';

    Array.from(pillsEl.children).forEach((p, i) => {{
      p.className = 'step-pill' + (i === curStep ? ' active' : i < curStep ? ' done' : '');
    }});
    document.querySelectorAll('.zone').forEach((z) => {{
      const zid = z.id.replace(/^zone-/, '');
      z.classList.toggle('zone-hot', st.zones.includes(zid));
    }});
    document.querySelectorAll('.svc').forEach((el) => {{
      const id = el.dataset.id;
      const isVis = st.visible.includes(id), isFoc = st.focus.includes(id);
      el.classList.toggle('hidden-node', !isVis);
      el.classList.toggle('focus-node', isVis && isFoc);
      el.classList.toggle('past-node', isVis && !isFoc);
      el.tabIndex = isVis ? 0 : -1;
      el.setAttribute('aria-hidden', String(!isVis));
    }});
    document.querySelectorAll('[data-sbid]').forEach((sb) => {{
      const cfg = (st.status || {{}})[sb.dataset.sbid] || {{}};
      sb.classList.toggle('dim', Boolean(cfg.hidden));
      sb.classList.toggle('flip', Boolean(cfg.highlight));
      const valEl = sb.querySelector('.sb-val');
      if (cfg.text) valEl.textContent = cfg.text;
      valEl.className = 'kvs-ptr sb-val' + (cfg.tone === 'warn' ? ' warn' : '');
    }});
    renderInspector();
    updateSelectedRing();
    requestAnimationFrame(drawWires);
  }}

  document.getElementById('prevBtn').addEventListener('click', () => goStep(curStep - 1));
  document.getElementById('nextBtn').addEventListener('click', () => curStep === STEPS.length - 1 ? goStep(0) : goStep(curStep + 1));
  window.addEventListener('keydown', (e) => {{
    if (e.key === 'ArrowRight') goStep(curStep + 1);
    if (e.key === 'ArrowLeft') goStep(curStep - 1);
  }});
  new ResizeObserver(() => requestAnimationFrame(drawWires)).observe(document.getElementById('stage'));
  goStep(0);
</script>
</body>
</html>
"""


def main() -> None:
    ap = argparse.ArgumentParser(description="Compile a JSON architecture story spec into self-contained HTML.")
    ap.add_argument("spec", nargs="?", help="Path to story JSON spec (or '-' for stdin)")
    ap.add_argument("-o", "--output", help="Output HTML file path")
    ap.add_argument("--list-icons", action="store_true", help="List built-in vector icon slugs and exit")
    ap.add_argument("--validate", action="store_true", help="Validate spec without writing HTML")
    args = ap.parse_args()

    if args.list_icons:
        print("Built-in icons:", ", ".join(sorted(ICONS.keys())))
        print("Aliases:", ", ".join(f"{k}->{v}" for k, v in sorted(ALIASES.items())))
        return

    if not args.spec:
        ap.error("spec path is required unless --list-icons is passed")

    raw = sys.stdin.read() if args.spec == "-" else Path(args.spec).read_text(encoding="utf-8")
    try:
        spec = json.loads(raw)
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {args.spec}: {exc}")

    data = validate_and_normalize(spec)
    if args.validate:
        print(f"valid: {len(data['zones'])} zones, {len(data['nodes'])} nodes, {len(data['beats'])} beats")
        return

    out_html = render_html(data)
    out_path = Path(args.output) if args.output else Path(args.spec).with_suffix(".html")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_html, encoding="utf-8")
    print(f"compiled {out_path} ({len(data['zones'])} zones, {len(data['nodes'])} nodes, {len(data['beats'])} beats, {len(out_html)} bytes)")


if __name__ == "__main__":
    main()
