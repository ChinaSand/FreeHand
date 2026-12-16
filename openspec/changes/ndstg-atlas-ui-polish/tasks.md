# Tasks

## 1. Pure layout helpers (workbench.js)

- [ ] 1.1 Add `ndstgClusterLayout(project, tick)` → `Map<id,{x,y,anchorId,focus}>`:
  anchors from recorded `canvas_pos` remapped to the 880×560 world; non-location
  entities clustered by current `location_id` (focus arc angles per FCS recipe:
  1→60°, 2→45°/105°, 3→35°/90°/145°, ≥4 ellipse rx120/ry84; context ring
  rx210/ry150); no-location fallback to scene primary anchor. Deterministic.
- [ ] 1.2 Add `ndstgFocusBox(project, tick, layout)` → `{x,y,w,h,scene,progress}`
  or null: focus group = primary anchor + entities at that anchor or scene
  participants; bbox + 16px padding clamped to world.
- [ ] 1.3 Export both helpers on `window.freehandWorkbench` beside the existing five.

## 2. Panel rebuild (workbench.js atlas + panels.css)

- [ ] 2.1 Mount order: source, transport, canvas wrap (svg viewport + focus frame
  + zoom controls), legend line, scene rail, merged state block, detail,
  collapsed entity list (`<details>`). First screenful = transport + focus graph.
- [ ] 2.2 Node forms: location anchor cards (pin icon, ≥48px), character pills
  (disc initial + name + status, ≥28px), rule hexagons + label; per-tick
  `transform: translate` with ≤300ms transition for migration; locations persist
  once appeared, others fade per lifespan.
- [ ] 2.3 Edges: spatial arcs (arrowheads, `var(--ok)` highlight at primary,
  >180u pill with `relative_direction`); belonging edges (dashed, flow in focus,
  pill on focus/hover/selected); interaction curves (viz colour arrows, relation
  pill in focus/hover); wide transparent hit paths with click semantics
  (interaction → scene start + select source; belonging → select entity;
  spatial → select target).
- [ ] 2.4 Pan/zoom: drag pan, wheel 0.4–2.0 around pointer, controls
  (−/pct/+/fit), fit centres focus box; secondary labels hide below zoom 0.75.
- [ ] 2.5 Transport: Play/Pause (accent while playing), back-to-start (clears
  bound), prev/next scene, range (min from data), readout "SNN · Tick n/total".
- [ ] 2.6 Scene rail: two-row columns minmax(132px,1fr), 第X章/Ch.N + T{a}-{b} + title,
  location dot+name, current column playhead, click → scene start; participant
  chips in state block select detail.
- [ ] 2.7 CSS: `.ndstg-*` rewritten on the 4px grid, theme tokens only (viz data
  colours excepted), flow keyframes off under `prefers-reduced-motion`.

## 3. Tests (offline)

- [ ] 3.1 `tests/test_ndstg_panel.py`: cluster layout migration (高阳 tick1@夜路 →
  tick3@达万广场）, anchor persistence inputs, focus box contains group members,
  determinism; existing helper tests untouched and green.
- [ ] 3.2 `tests/test_web_workbench.py` NDSTG test: transport exists, focus frame
  title contains scene, rail columns + playhead, zoom controls, belonging-edge
  click selects, location anchor persists at late ticks, node migrates between
  ticks, prev/next scene, back-to-start clears bound; detail fields unchanged.

## 4. Verification and PR

- [ ] 4.1 `uv run pyflakes src tests .github/scripts`, affected tests
  (`test_ndstg_panel.py`, NDSTG cases in `test_web_workbench.py`,
  `test_web_dev_reload.py`), `openspec validate ndstg-atlas-ui-polish --type change`;
  record outputs verbatim. No full suite.
- [x] 4.2 Dev-mode (`FREEHAND_WEB_DEV=1`) screenshot self-check via
  `tests/browser_ui.py` review shots; not committed. Conclusion (2026-12-16):
  first screenful shows transport + focus frame + scene at SC_0006 tick 10/20 in
  both themes; fit zoom leaves belonging pills near anchor cards (pan/zoom
  separates) — see design.md known limitations.
- [ ] 4.3 Commit on `ndstg-polish`, push, `gh pr create` to ChinaSand/FreeHand
  (no merge). PR body: summary, OpenSpec change, test evidence, screenshot notes.
