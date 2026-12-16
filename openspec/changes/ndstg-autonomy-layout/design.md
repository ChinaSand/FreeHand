# Design: ndstg-autonomy-layout

Goals: (A) stop frame crowding without touching navigation semantics;
(B) make the NDSTG workflow reusable on any project with no human in the
loop. Two commits: A (panel) then B (docs); this change tracks both.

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

One predicate, used by `ndstgClusterLayout` (ring placement + `focus`
flag) and `ndstgFocusBox` (frame members) so the two can never diverge:

```
focus(e)  <=>  e is the primary anchor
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

For the primary anchor at centre `c` (after clamping), free space
`f = min(c.x, W2-c.x, c.y, c.y-flip…)` — concretely
`f = min(c.x, NDSTG_W2-c.x, c.y, NDSTG_H2-c.y)`.

- Inner radius `r1 = min(158, max(132, f-96))` (x and y both; circular
  rings, replacing the rx/ry ellipse so band maths is exact).
- Band 2 radius `r2 = r1 + 96`.
- Bands by ordered focus index: members 0–5 → band 1, 6+ → band 2
  (shipped two-ring split kept; only the radii now adapt).
- Angles per band size `m`: the shipped ladder (1: −55°; 2: −35°/−145°;
  3: −25°/−90°/−155°; else −90° + k·360°/m).
- Context ring at the member's own anchor: `rc = r1(anchor) + 96`
  (same band-2 radius), even angles starting −90°.

Why circular: character pills are 152 wide × 48 tall; on a circle of
radius r1≥132 with ≤6 members, adjacent centres are ≥ r1 apart
(chord = 2·r1·sin(π/6) = r1 ≥ 132) and every centre is ≥132 from the anchor
centre, clearing the 184×68 card's corner distance (≈99). The ellipse's
104 vertical radius was the collision source.

Pill-centre clamping uses per-kind half-widths (location 92, character 76,
other 24; vertical 34/24/28) against the world inset `m=6`:
`x ∈ [hw+m, W2-hw-m]`, `y ∈ [hh+m, H2-hh-m]`. The old uniform clamp
(72/808, 44/516) let a 152-wide pill centred at 72 spill 4 units past the
left edge — the clipped pill in the screenshot evidence.

### Carried-quiet labels

A node is *quiet* when `state.tick ≠ cursor` and it is not a current-scene
participant (locations never quiet/faded). Rendering: dashed card (existing
`.carried` dash) plus opacity .62, and under `.zoom-low` (k<0.75, which
includes every fit view of the 880×560 world in a drawer) the name/status
texts hide (`display:none`) — the shape and disc initial remain. Hover,
selection and keyboard focus clear quiet immediately: draw() already
toggles `selected`/`hoverId` paths, and the CSS reveals name/status under
`.ndstg-node.selected`, `:hover`, `:focus` and `:focus-within` even in
`.zoom-low`. Participant-carried nodes keep their names at every zoom.

### Frame paint order and title strip

`frameG` currently appends before the node layer, so every node paints over
the title. Fix: append `frameG` after the node layer (viewport children:
spatial, belong, interact, nodes, frame). The dashed rect and progress bar
are `pointer-events:none`; clicks pass through to nodes beneath. A solid
strip (`.ndstg-frame-strip`, fill `var(--side)`, opacity .92) sits behind
the title/tick text inside the frame group, so overlapping geometry can
never strike through the glyphs even where paint order alone leaves them
legible. Title y stays `max(14, box.y-8)`; the strip spans the frame width
at that height.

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

| Deleted case material (in today's docs) | Generic replacement |
|---|---|
| Two named drift examples (person A tick/scene ids, person B tick/scene ids) | Location rule: every tick restates `location_id` from the text's current place; check each state against its scene's primary (exemption: scene declares `spatially_unified: false`, then each tick still names its own place) |
| Age-in-years hedge example | Speculation rule: a proposition the text gives in questioning/speculative/reported voice is recorded as speculation (dual record when the text carries both readings, else epistemic layer naming the source), judged by voice markers, never upgraded to narration fact |
| Out-of-range-tick rope detail | Scope rule: facts from outside the declared chapter range live only as out-of-scope notes; scope comes from the command argument or `project.source_chapters` |
| Monitoring-action summary example (quoted original vs forbidden rewrite) | Summary-fidelity rule: `factual_summary`/`change_summary` reuse only verbs the text performs; verb strength may not exceed the text; an action with no textual verb is not written |
| Two named `spatially_unified: false` scene ids | Scene-splitting rule: one scene per unified place/time stretch; a multi-place scene must declare `spatially_unified: false` explicitly |
| "person judges" participant warning | Participant procedure: no state point in range → search the range's text: entity appears unchanged → keep participant, no fabricated point (carried); entity absent → remove from participants. Verdict goes in the report |
| Named prop examples (gun/note/box words) | Prop-scan dimension stated generically (portable artifacts that change holder or are used) |
| Four/five-year age pair, specific trap wording | Covered by the speculation rule above |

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
  funeral/hotel ticks, ring radii per formula, pairwise disjoint focus
  boxes at T12/T19/T20, world-edge clamping.
- Browser tests (`test_web_workbench.py`, real Chrome): at T12/T19/T20 in
  fit view, visible `.ndstg-node` shape rects pairwise disjoint (focus
  set) or zero-overlap count asserted for all visible pills; frame title
  rect disjoint from every node rect and painted above (later in DOM);
  non-participant carried nodes hide name text at fit zoom and reveal on
  hover/focus, participant carried keep names.
- Doc tests (`test_ndstg_tool.py`): wordlist absent, autonomy phrases
  present, AGENTS.md NDSTG section ≤35 lines.
- `uv run pyflakes src tests .github/scripts` silent; affected suites run
  locally; screenshots at T3/T10/T12/T19/T20 × dark/light inspected by the
  worker, never committed.
