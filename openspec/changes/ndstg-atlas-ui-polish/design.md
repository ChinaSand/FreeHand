# Design: FCS-aligned NDSTG atlas panel (narrow-drawer adaptation)

## Context

Reference product (read in source, paths under FancyCreativesStudio/):
`src/components/canvas/WorkflowCanvas.tsx` (0-layer sandbox: 4400×2000 world,
drag pan, wheel zoom 0.4–1.5, zoom controls, permanent location anchors, focus
subgraph dashed frame with progress bar, avatar-pill character nodes clustered above
their location, three edge classes with pills), `src/utils/spatiotemporalLayout.ts`
(`computePersistentAppearedLocationIds`, `computeTier0GraphLayout` primary-location
clustering, front-2/back-3 sliding window), `src/components/shell/UnifiedTimelinePanel.tsx`
(transport bar + three-track aligned table), `src/types/spatiotemporal.ts` contract.

FreeHand constraints: the panel lives in a 340–900px drawer (default ~42%),
`#drawer-body` padding 14px/18px; data is a bounded demo (20 entities: 6 character,
12 location, 2 faction_or_rule; 12 scenes, 10 chapters, 20 ticks, 17 edges of which
3 spatial_topology / 14 entity_interaction); every non-location state point carries
`location_id` (verified against `ndstg-data.js`); pure helpers are frozen in
semantics and covered by `tests/test_ndstg_panel.py`.

## FCS → FreeHand adaptation table

| FCS (full-width workspace) | FreeHand landing (narrow drawer) |
|---|---|
| 4400×2000 world canvas, div transform | SVG viewBox 880×560 (authored positions remapped ×1.375/×1.4 so pills/cards have room), one `<g>` transform for pan/zoom |
| Drag location cards to edit, localStorage persist | Rejected: data is read-only demo; positions from `canvas_pos` only. Nodes never draggable |
| Wheel zoom 0.4–1.5 + pinch | Wheel zoom 0.4–2.0 around pointer + button controls (−/pct/+/fit); no pinch (mouse-first panel) |
| Sliding window 前2后3, off-window characters unmounted | Rejected: 20 entities total — window culling buys nothing; all entities render, faded after lifespan (existing semantics) |
| Location anchors permanent once appeared | Adopted: location (and rule) nodes render once any state point ≤ tick exists, forever (see deviations) |
| Characters are per-chapter instances, duplicated per chapter | Rejected: FreeHand entities are single instances; migration is expressed by the node moving between anchors (position migration ≡ FCS cross-chapter migration edge, without a second node) |
| Focus arc above anchor (1 right-upper, 2/3 fixed angles, ≥4 ellipse rx≈245) | Adopted scaled: single 60° (right-upper), 2 at 45°/105°, 3 at 35°/90°/145°, ≥4 ellipse rx 120 ry 84 starting 20°; context ring rx 210 ry 150 |
| Focus frame: exact bbox, solid blue border-2, title + progress | Dashed `var(--link)` frame, padding 16, title pill "焦点子图 · 第X章 SNN · 场景名", mono "Tick n/total" chip, 2px `var(--link)` progress inside top edge; fit centres frame |
| Spatial corridor: dashed green small arrows, label >180px | Quadratic arcs, dashed (`viz_edge.dash`), arrowhead markers, highlight via `var(--ok)` stroke width 2 when scene primary location is an endpoint; pill with `relative_direction` when arc length > 180 units |
| Belonging edges: dashed straight, flow animation in focus, mid pill | Adopted: dashed quadratic (bow 0.12), `tier0-edge-flow` dashoffset animation while in focus (stops under `prefers-reduced-motion`), pill shows location name/status on focus/hover/select |
| Interaction edges: quadratic avoiding anchor cards, sine offset by index, arrow by semantic colour, click jumps scene | Adopted simplified: control point = midpoint + perpendicular bow `clamp(dist*0.22, 18, 70) * (idx odd ? -1 : 1)` + endpoint-lift when an endpoint sits within 90 units of its anchor centre; arrowheads in `viz_edge.color`; click → jump to edge's scene start + select source |
| Transport: Play/Pause amber while playing, restart, prev/next scene, 1-tick range, readout SNN · Tick n/total | Adopted: accent = `var(--amber)` background while playing (theme token, not a baked amber); readout mono tabular "SC_0012 · Tick 19/20" |
| Three-track table w-32 label column, columns minmax(150px,1fr), entity track chips | Two rows only (scene / location), no label column, columns `minmax(132px, 1fr)`; entity track replaced by participant chips in the state block |
| Chapter badge strip / chapter navigation | Rail column header shows "第X回" (chapter of the scene chosen by tick); no separate chapter chrome — the rail *is* the navigation. PREV/NEXT scene buttons cover stepping |
| Avatar pill h-8: colour initial + name 11px semibold + mono sub | Adopted in SVG: rounded rect ≥28 tall, initial disc, name 12px, status 10px under/beside; locations: pin icon + name, ≥48 tall; rules: hexagon + text label |
| Narrative signal lanes (foreshadow/suspense/reveal cards) | Skipped: demo data has no signals; structure reserved by keeping detail/state blocks separate |
| Drawer resizable 128–340px | N/A: panel scrolls inside `#drawer-body` as before |

Coordinator-decided tiers honoured: lightweight pan/zoom (no node dragging) and
transport + scene rail (no full three-track table).

## Layout decisions

### Cluster layout (`ndstgClusterLayout`, pure, exported)

Inputs: project, tick. For each entity with a state at tick (existing
`ndstgStateAt`): anchor id = `state.location_id` if it names a location entity,
else the current scene's `primary_location_id`, else the entity's own recorded
position (only locations-without-states and degenerate data). Group by anchor;
within a group, focus members first (current scene participants whose state is at
this anchor, or all members when the anchor is the scene's primary location),
ordered by participant order then declaration order; context members after.
Angles follow the FCS recipe above. Location entities themselves sit at their
recorded `canvas_pos` remapped into the 880×560 world (deterministic, never
random, stable across reloads). Rules without `location_id` join the primary
anchor as context ring members — the legend says so. Output: `Map<id, {x, y, anchorId, focus}>`.

Node screen positions are *derived per tick*, so replay naturally migrates nodes;
the renderer sets `transform: translate(...)` on each node group with a 280ms CSS
transition (disabled under reduced motion), giving the migration animation for free.

### Persistence deviation (brief-stated, recorded here)

Existing spec says a location renders normally only with a state point ≤ tick and
fades after `lifespan_ticks` ends; the FCS-alignment brief requires anchors to
persist forever once appeared. FCS semantics win for locations: a location that
has appeared renders at full presence (anchor card, never faded, never hidden);
before its first state point it stays hidden (no teleporting-in of future places —
FCS anchors also only appear after first appearance in the window). Rules keep the
old rule (faded after lifespan) — they are concepts, not places. This changes the
browser test's tick-1 expectation (3 visible nodes become 4: +夜路 already there…
tick 1 states: 高阳/精神病人/夜路 already visible; the change shows at later ticks
where locations previously faded/hid). `ndstgVisible` itself is untouched; the
renderer treats `entity_type === "location"` specially. Tests updated accordingly.

### Focus box (`ndstgFocusBox`, pure, exported)

Focus group = primary anchor + non-location entities whose current state
`location_id` is the primary anchor OR who are participants of the current scene,
plus edges between group members visible at tick. Box = bbox over member node
centres (anchors use card half-extents 88×28, pills 64×16, hexagons r) + 16px
padding, clamped to the world. Returns null when no scene contains the tick.
Progress = `(tick − range[0]) / max(1, range[1] − range[0])` clamped [0,1].

### Pan/zoom

State `{k, x, y}` on the `<g>` viewport transform. Pointer drag on the SVG
background (not on nodes/edges/buttons) pans with grab→grabbing cursors; wheel
zooms 0.4–2.0 around the pointer (preventDefault, `{passive:false}`); controls
bottom-right inside the canvas wrap: −, percent readout (tabular), +, fit. Fit =
frame the focus box if one exists else the whole world, centred, clamped so the
frame never overflows the container. Node clicks suppress the tiny drag that
ends on the node itself (movement threshold 3px). Zoom < 0.75 hides secondary
rule/faded text labels (pill names scale with the transform and stay).

### Transport + scene-bound semantics (kept, extended)

`chosenScene` bound logic unchanged (drag/play clamp). Scene rail click and
prev/next buttons set `chosenScene` and jump to its first tick. Back-to-start
(RotateCcw `rewind` icon) clears the bound and jumps to `minTick`. Range drag
while bound clamps inside (existing behaviour); the readout always names the
*dERIVED* scene at the cursor (`ndstgSceneAt`), which may differ from the bound
scene only via the range after a clear. Play restarts at bound start when at the
end (existing).

### Scene rail

One horizontally scrolling grid: header row omitted (title attr), two rows of
columns. Column = button: line1 "SNN · 第X回" (chapter = first chapter whose
`scene_ids` contains the scene), line2 "T{a}-{b}", line3 truncated scene title;
location row: colour dot + primary location name. Current column (scene at tick)
gets `.on` + a vertical playhead line positioned by tick-in-scene progress.
Click → scene start (bound). Rail auto-scrolls current column into view on tick
change (`scrollIntoView({inline:'nearest'})`, guarded during user scroll is
unnecessary at this size).

### Edges rendering

All edges are `<path>` built once at creation with endpoints computed from the
*tick-20 anchor positions* — wait: endpoints move per tick. Edge paths are rebuilt
in `draw()` from current cluster positions (cheap: 17 edges), and the 280ms node
transition does not apply (paths snap; nodes glide — acceptable, edges follow at
next tick; during play ticks step every 700ms so motion reads as stepping).
Hit paths: same `d`, `stroke: transparent`, `stroke-width: 14`, `pointer-events:
stroke`, `data-edge`. Interaction click → scene of the edge's current state
(`state.scene_id`) start tick + select source. Belonging click → select entity.
Spatial click → select target location.

Belonging edges replace nothing in data — they are synthesised per entity per
draw (entity → its anchor), exactly one per non-location entity with a state.

### Node forms (SVG)

- Location anchor card: `g` at centre, rect 176×56 rx 10 fill `var(--side)`
  stroke `var(--hair)`; pin glyph (existing `icon("pin")` paths drawn as SVG
  `<path>` scaled 0.75) in type colour; name 13px below-right of pin; frame role
  only. Focus anchor (scene primary) stroke `var(--link)` 1.5px, others hairline;
  appears-at-tick anchors fade in via opacity class (no animation lib).
- Character pill: rect w = 56 + name.length*13 (min 96), h 30, rx 15, fill
  `var(--raised)` stroke hairline; disc r 10 at left with viz colour, initial
  char 11px white; name 12px semibold anchored start after disc; status tag 10px
  `var(--faint)` under name? Height budget: pill 30 covers one text line; status
  goes under the pill as tiny text only in focus/selected (else pill = name only,
  status in detail/list). Rule from spec: "名 11px + 状态小字" — two-line pill
  h 36 when status present adds height variance; keep h 36 always for stability:
  name line + status line (· joins tag). ≥28 satisfied.
- Rule hexagon: polygon r from mapped size (10–19 → keep 16), label text under
  node (the one SVG-label case), faded ghost: fill none stroke faint.

Faded (post-lifespan) characters/rules: pill fill none, stroke dashed faint,
text faint — beyond-opacity separation as before.

### Spacing / tokens

4px grid throughout `.ndstg-*`; radius ≤10px (cards), pills 15px (pill shape, not
chrome). Colours: `--ink/--soft/--faint/--hair/--fill/--side/--raised/--link/--ok/--amber`;
data viz colours only where the data supplies them (node discs, interaction
edges, type dots). No gradients, glows or emoji. Flow animation:
`@keyframes ndstg-flow { to { stroke-dashoffset: -20; } }` on belonging focus
edges, disabled under `prefers-reduced-motion`.

## Rejected alternatives

- **Keep per-entity recorded positions, add focus frame only**: rejected by the
  brief — migration *is* the dynamic story; static scatter was the core complaint.
- **FCS sliding window**: rejected (20 entities; culling saves nothing and breaks
  the "locations persist as sandbox" reading).
- **HTML foreignObject cards**: keeps flex/grid layout inside nodes, but hit-testing
  and transform transitions get fiddly, and text scaling under zoom blurs layout
  math shared with edge endpoints. Pure SVG keeps one coordinate system.
- **Three-track rail incl. entity track**: rejected per brief tier; participant
  chips in the state block cover click-to-select for the current scene.
- **Chapter `<select>`**: rejected in the earlier draft too — rail columns already
  carry 回次 and are the navigation; a select duplicates it and truncates titles.
