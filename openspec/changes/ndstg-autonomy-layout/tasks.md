# Tasks

## 1. Layout: tightened focus membership

- [x] 1.1 One focus predicate (participant AND anchored at primary, or the
  anchor itself) shared by `ndstgClusterLayout` and `ndstgFocusBox`;
  everyone else renders as context at its own anchor, frame encloses
  members only.
- [x] 1.2 Ring formula: `r1 = min(158, max(132, f-96))`, `r2 = r1+96`,
  bands 1–6 / 7+, shipped angle ladder; context ring `r1(anchor)+96`.
  Per-kind pill-centre world clamping (half-extents + 6 inset).
- [x] 1.3 Node-helper tests: tightened membership at the crowded ticks of
  the shipped demo data (as pinned in the browser/panel tests), disjoint
  focus boxes at those ticks, clamping, determinism.

## 2. Layout: quiet context and readable frame

- [x] 2.1 Carried non-participant quiet rendering (shape only at fit zoom,
  reveal on hover/selection/focus); participant-carried stays labelled.
- [x] 2.2 Frame group paints last with `pointer-events:none` rect/bar and
  a solid title strip; title bbox disjoint from nodes.
- [x] 2.3 Non-primary/non-hosting anchors dim, restore on hover/focus.
- [x] 2.4 Browser tests (real Chrome): focus pills disjoint at the most
  crowded ticks of the shipped demo data (as pinned in the browser/panel
  tests) at fit view, title on top + disjoint, quiet labels
  hidden/revealed, crowded ticks dark+light screenshots inspected
  (not committed).

## 3. Docs: generic + autonomous

- [x] 3.1 Rewrite SKILL.md: rules + decision procedures only, zero case
  material; fallback chains, candidate disposition, completion bar.
- [x] 3.2 Rewrite the three slash commands onto the same chains; delete
  every ask-first / stop-and-report step.
- [x] 3.3 AGENTS.md NDSTG section generic, ≤35 lines, no 人判.
- [x] 3.4 `test_ndstg_tool.py`: case wordlist absent from all four docs;
  fallback-chain/disposition/escalation phrases present.

## 4. Verify and deliver

- [x] 4.1 pyflakes silent; test_ndstg_tool / test_ndstg_panel /
  test_web_workbench (NDSTG) / test_web_dev_reload green.
- [x] 4.2 `freehand ndstg validate` on shipped demo: 24 PASS, 0 WARN,
  0 FAIL; openspec validate passes (change not archived).
- [x] 4.3 Two commits (A layout, B docs), PR opened with screenshot
  conclusions, not merged.
