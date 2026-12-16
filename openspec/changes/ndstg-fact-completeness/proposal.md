# NDSTG fact completeness: chapters 1-10 to 100% ledger coverage

## Why

The shipped demo (`src/freehand/web/ndstg-data.js`, 20 entities / 12 scenes /
20 ticks / 16 edges) validates structural invariants but omits facts the
chapter 1-10 text states outright: the whole Gao family (grandparents,
parents, sister), the homeroom teacher, Liu the stallholder, the pink-hotel
clerk, Qingling's cousin (source of the discrimination method), every prop
as an entity (Tang sword, dagger, pistol, iron box, sniper rifle, three
slips, medicine, phone, ID card), the chi-beast rule, the luck-system rule,
the discrimination rule, same-person identity for the smell-talent-175 man,
and locations the plot uses (funeral hall, cafe, police gate, hospital ER,
lookout platform, room 601). `audit` surfaces them as person/prop candidates;
the requirement is that every ledger line is either modelled or explicitly
accounted for as not modelled, with chapter:line anchors.

## What Changes

- **Data only** (`ndstg-data.js`): reuse the existing 20 ticks and 12
  scenes (no tick renumbering); add 27 entities (9 characters, 6 locations,
  9 items, 3 rules, then 2 review-fix entities: Li parents + lookout woman) from 20 to 49, 16 edges from 16 to 33, and missing state
  points on existing entities at the tick that already contains the change.
  New totals after review fixes: 49 entities (17 character / 18 location /
  9 item / 5 rule), 33 edges (25 interaction / 8 spatial). Scenes
  SC_0001 (already shipped false) and five more scenes
  SC_0002/SC_0006/SC_0007/SC_0008/SC_0012 declare `spatially_unified: false`
  (they span the added places). Hedged inferences stay hedged: family beast-identity, the
  lookout woman's identity as Huang's wife, and which Qingling persona
  dominates at each tick are recorded as inferences, never facts.
- **Tests**: count/expectation updates in `tests/test_ndstg_tool.py`
  (49/33), `tests/test_ndstg_panel.py` (item type present, tick-1 nodes,
  tick-10 live edges), `tests/test_web_workbench.py` (49 nodes, Item legend,
  14 polygons = 9 item diamonds + 5 rule hexagons, 17 discs, 18 pins,
  tick-1 visible 10, v10 live/faded sets, item points/fill checks, anchor
  non-overlap).

Out of scope: tick/scene/chapter restructuring, `runtime/`, prompt/tool
text, chapter 11+ facts (rope descent, Wangzikai awakening), modelling
unnamed victims or pure interiority (ledgered below as not modelled /
optional layer).

## Capabilities

### Modified Capabilities
- `ndstg-mechanism`: shipped-demo scenario counts (49 entities / 33 edges); three new checks: location anchor debut (FAIL), location canvas overlap (WARN), edge endpoint lifespan (FAIL).
- `ndstg-atlas-panel`: legend now includes Item; item diamond rendering, carried-state styling, two-ring clusters.

## Impact

- `src/freehand/web/ndstg-data.js` (data), three test files above,
  `openspec/specs/ndstg-mechanism/spec.md` and
  `openspec/specs/ndstg-atlas-panel/spec.md` deltas in this change.
  Validate reports 24 PASS / 0 WARN / 0 FAIL after review-fix checks; audit person candidates drop
  from 31 to 19 generic fragments (none a missed person; see tasks ledger).
