# Design: ndstg-autonomy-layout

Goals: (A) stop frame crowding without touching navigation semantics;
(B) make the NDSTG workflow reusable on any project with no human in
the loop. Two commits: A (panel) then B (docs); this change tracks
both.

Design-only case exemption: shipped-data names, scene/tick ids and
measured coordinates quoted in this design file below are evidence for
this change only. They are exempt from the generic-docs rule because
design files are never synced into `openspec/specs/`; the spec deltas
of this change carry no case material (the main-spec frame requirement
is not restated in this change precisely so its case-titled scenario
stays out of the deltas; the frame semantics this change alters are
stated as an ADDED requirement with placeholder scenarios).

## A. Layout

### Baseline measurement (before)

World-box measurement over the shipped demo (character half-extent 76×24,
location 92×34, other 24×28 — the geometry `ndstgFocusBox` uses):

| Tick | Focus members (old) | Focus collisions | All-graph overlapping pairs |
|---|---|---|---|
| 3 | 5 | 1 | 14 |
| 10 | 7 | 3 | 28 |
| 12 | 5 | 1 | 21 |
| 19 | 9 | 3 | 43 |
| 20 | 15 | 6 | 45 |

Two geometry defects cause most of it: the inner ring (rx150/ry104) passes
*through* the 184×68 anchor card (an arc point at 100° sits ≈29 units above
centre, inside the card), and clamped members pile onto the card when the
anchor is near a world edge (hotel anchor at x=723: ring members clamp to
x≤808, some at 28 units from the anchor centre).

### Focus membership predicate

The same predicate, implemented in both `ndstgClusterLayout` (ring
placement + `focus` flag) and `ndstgFocusBox` (frame members) — two
implementations of one rule, kept aligned by tests, not one shared
call. The primary-anchor arm is appearance-gated: the cluster only
contains the anchor once it has appeared, and the frame box reads the
raw `primary_location_id` but joins it only when present in the
layout.

```
focus(e)  <=>  e is the primary anchor AND it has appeared
            OR (e ∈ scene.participant_ids
                AND anchorOf(e) == scene.primary_location_id)
anchorOf(e) = state.location_id if that anchor is present at this tick,
              else the primary anchor   (no-location states anchor there)
```

Consequences on shipped data: the funeral tick drops from 7 to 4 members
(two participants anchored at the hall render as context there); the hotel
ticks drop from 15/9 to 5/4 (the lookout participant anchors at the lookout
platform). Cross-place participants keep their belonging edge to their own
anchor — the honest expression the scene's `spatially_unified: false`
already declares.

### Ring formula

For an anchor at centre `c` (the unclamped `toWorld(canvas_pos)`
point; only pill centres ever clamp), free space
`f = min(c.x, NDSTG_W2-c.x, c.y, NDSTG_H2-c.y)`.

These radii are *preferred* radii, not construction guarantees: the
search starts there, rotates in 5° steps at a radius before growing
the radius level by level, avoids anchor cards and placed pills, and
keeps context outside the frozen frame zone. On shipped data the
result is disjoint; arbitrary crowded data can still degrade (see
fallbacks below) — disjointness is a scenario outcome pinned by
tests, not a theorem.

- Preferred inner radius `r1 = min(158, max(132, f-96))` (x and y both;
  circular rings, replacing the rx/ry ellipse so band maths is exact).
- Preferred band-2 radius `r2 = r1 + 96`.
- Bands by ordered focus index: members 0–5 → band 1, 6+ → band 2
  (shipped two-ring split kept; only the radii now adapt).
- Angles per band size `m`: the shipped ladder (1: −55°; 2: −35°/−145°;
  3: −25°/−90°/−155°; else −90° + k·360°/m).
- Preferred context ring at the member's own anchor:
  `rc = r1(anchor) + 96` (same band-2 radius), even angles starting
  −90°. (No-anchor entities use recorded spots; a full world falls
  back to a grid cell — both are degraded, never silent.)

Why circular: character pills are wide; on a circle of radius
r1≥132 with ≤6 members, adjacent centres are ≥ r1 apart
(chord = 2·r1·sin(π/6) = r1 ≥ 132) and every centre is ≥132 from the
anchor centre, clearing the 184×68 card's corner distance (≈99). The
ellipse's 104 vertical radius was the collision source.

Pill-centre clamping uses per-kind half-widths against the world
inset `m=6`: `x ∈ [hw+m, W2-hw-m]`, `y ∈ [hh+m, H2-hh-m]` — location
92×34, other 24×28, and characters from the same name-length formula
as the rendered pill (`ndstgHalf` derives from `ndstgCharHalfW`), so
clamp, frame zone and frame box all use one half-extent; a fixed 76
under-clamps long names. The old uniform clamp (72/808, 44/516) let a
152-wide pill centred at 72 spill 4 units past the left edge — the
clipped pill in the screenshot evidence.

Fallbacks (never silent): when the ring search finds no clean spot,
strict-zone context walks a world grid; if the world is full it takes
the least-colliding cell outside the zone. The final ladder fallback
is flagged `in-frame` when it lands in the zone, else `overlap`; grid
fallbacks are flagged `far-from-anchor`. Every placement records its
kind on the layout (`layout.degraded`) and the panel shows a one-line
notice when the count is > 0. A per-pass probe budget caps search
cost (draw runs on hover/focus/scrub) and trips the same flagging.

### Carried-quiet labels

Exactly as coded (two layers). JS adds `.quiet` when ALL of: the node
is non-location, non-faded (current slice state tick ≤ lifespan end),
state tick ≠ cursor, the entity is not a current-scene participant,
AND (k < 0.75 OR k within 0.02 of this frame's fit scale while that
fit scale is < 2 — a clamp-capped fit at 2 must not stay "fit" at max
zoom or names could never return). CSS under `.quiet` hides pill name
and status until hover/selection/keyboard focus reveals them.
Separately, the `.zoom-low` rule hides status text (and item/rule
labels) for EVERY node below 0.75, participants included; the
participant exemption covers the pill name only, because participants
never receive `.quiet`. Fit is not always < 0.75 (tight frames fit at
k≈1.8–1.9 in a drawer), which is why the JS side keys on fit scale as
well as the 0.75 threshold. While any quiet node exists the zoom row
shows a hint with the hidden-label count. Participant-carried nodes
keep their pill names at every zoom.

### Frame paint order and title strip

`frameG` appended before the node layer, so every node painted over
the title. Fix: append `frameG` after the node layer (viewport
children: spatial, belong, interact, nodes, frame). The whole frame
group is non-interactive (`pointer-events:none` on the group);
clicks pass through to nodes beneath. A solid strip
(`.ndstg-frame-strip`, fill `var(--side)`, opacity .92) sits behind
the title/tick text inside the frame group, sized to the shown title
text plus the tick chip (not the full frame width), so overlapping
geometry can never strike through the glyphs even where paint order
alone leaves them legible. Title y stays `max(14, box.y-8)`. Long
titles truncate with an ellipsis inside the smaller of strip and
world, always keeping the scene id; the full title rides on
`<title>`/aria-label and tests assert all three (shown ends with …,
id present, full text in the attribute, tick chip disjoint).

### Anchor dimming

Anchors that are neither the primary nor hosting a current participant get
`.anchor-dim`: card opacity .45, stroke `var(--hair)`, name fill
`var(--faint)`. Primary and participant-hosting anchors keep full strength.
Hover/focus/selection restore full opacity (same reveal selectors as quiet
labels). The class is computed in draw() from the current scene + layout
anchors, not from data.

### Data `canvas_pos` micro-adjustments

Only if crowded location pairs still warn after the layout change; keep
geography (relative directions between places) intact. Validate must stay
24 PASS / 0 WARN / 0 FAIL. (Expected: none needed — the shipped pairs
already satisfy `NDSTG_CANVAS_OVERLAP`; the crowding was ring geometry,
not anchor positions.)

### Regression surface

Transport, rail, detail, pan/zoom (`zoom-low` threshold .75), keyboard
(Enter/Space/Escape, Tab order = entity declaration order) unchanged.
`ndstgFocusBox` keeps its return shape (`members` now the tightened set);
existing tests pinning the old 7-member funeral box are updated to the new
predicate with the reason named.

## B. Generic + autonomous workflow

### Case-to-rule mapping (design-only; never enters SKILL.md)

Each deleted case maps to one generic rule + decision procedure:

- Two named drift examples → Location rule: every tick restates `location_id` from the text's
  current place; states checked against the scene primary (exemption: scene declares
  `spatially_unified: false`, each tick still names its own place).
- Age hedge example → Speculation rule: questioning/speculative/reported voice is recorded as
  speculation, judged by voice markers; dual record when both readings present, else epistemic
  source naming; never upgraded to narration fact.
- Out-of-scope detail → Scope rule: facts outside the declared chapter range live only as
  out-of-scope notes; scope comes from the command argument or `project.source_chapters`.
- Summary rewrite example → Summary-fidelity rule: `factual_summary`/`change_summary` reuse only
  verbs the text performs; verb strength may not exceed the text.
- Named multi-place scenes → Scene rule: one scene per unified place/time stretch; a multi-place
  scene must declare `spatially_unified: false` explicitly.
- Participant WARN 'human decides' → Participant procedure: no state point in range → search the
  text; embodied appearance unchanged → keep participant, no fabricated point (carried); never
  embodied → remove. Verdict goes in the report.
- Named prop examples → Prop scan stated generically (portable artifacts that change holder or are used).

### Test wordlist (tests only)

`tests/test_ndstg_tool.py` carries `CASE_WORDLIST`: every canonical name and
alias from the shipped demo, the book title, the two named scene ids as
literal patterns, chapter/tick-number patterns (`第\s*\d+\s*章`, `T\d+`,
`SC_\d+`, `CH_\d+`), and the concrete event words from the deleted cases.
The test asserts none of them appear in SKILL.md, the three commands, or the
AGENTS.md NDSTG section, and asserts the autonomy key phrases exist:
fallback-chain steps, candidate disposition, three-round escalation
wording, completion-without-question. The wordlist is derived from the
mapping table above; it lives in the test file only.

### Fallback chains (canonical text in SKILL.md, referenced by commands)

Data path: argument → most recent validate/audit path in this session →
shipped demo path (`src/freehand/web/ndstg-data.js`) → `ndstg_project/`
probe in the working tree.
Chapter directory: argument → convention probe (same-named book directory
under the out-of-repo originals root named in AGENTS.md) →
`project.source_chapters` file search.
Ask exactly one consolidated question, with options, only when multiple
candidates remain indistinguishable or the pending action deletes data
irreversibly. Everything else is decided and the decision recorded in the
report.

### Completion bar

Done = validate 0 FAIL + eval consistent with the declared scope + every
audit candidate disposed (modelled with a line anchor, or named as noise
with its class). An ungroundable item is reported with its evidence gap
and the remaining items continue. Same-class failure three rounds running
→ escalate that class in the report, continue the independent remainder.
The final message states the verdict (合格/缺口清单） and never ends with a
question.

## Verification

- Node-helper tests (`test_ndstg_panel.py`): tightened membership at the
  crowded ticks of the shipped demo data (as pinned in the tests), ring
  radii per formula, pairwise disjoint focus boxes at those ticks,
  world-edge clamping.
- Browser tests (`test_web_workbench.py`, real Chrome): at the crowded
  ticks in fit view, visible `.ndstg-node` shape rects pairwise disjoint
  (focus
  set) or zero-overlap count asserted for all visible pills; frame title
  rect disjoint from every node rect and painted above (later in DOM);
  non-participant carried nodes hide name text at fit zoom and reveal on
  hover/focus, participant carried keep names.
- Doc tests (`test_ndstg_tool.py`): wordlist absent, autonomy phrases
  present, AGENTS.md NDSTG section ≤35 lines.
- `uv run pyflakes src tests .github/scripts` silent; affected suites run
  locally; screenshots at the crowded ticks × dark/light inspected by
  the worker, never committed.
