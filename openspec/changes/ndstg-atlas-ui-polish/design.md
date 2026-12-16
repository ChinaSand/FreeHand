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
| 4400×2000 world canvas, div transform | SVG viewBox 880×560 (authored positions remapped ×1.405 horizontally / ×1.455 vertically so pills/cards have room), one `<g>` transform for pan/zoom |
| Drag location cards to edit, localStorage persist | Rejected: data is read-only demo; positions from `canvas_pos` only. Nodes never draggable |
| Wheel zoom 0.4–1.5 (FCS has no pinch) | Wheel zoom 0.4–2.0 around pointer + button controls (−/pct/+/fit) |
| Sliding window 前2后3, off-window characters unmounted | Rejected: 20 entities total — window culling buys nothing; all entities render, faded after lifespan (existing semantics) |
| Location anchors: `sceneNumber <= maxVisible` — window-based, can appear before the cursor reaches them | FreeHand-adapted: a location renders once any state point ≤ cursor tick exists, then forever. Rules are NOT anchors (normal appear/fade rule) |
| Characters are per-chapter instances, duplicated per chapter | Rejected: FreeHand entities are single instances; migration is expressed by the node moving between anchors (position migration is equivalent in intent to the FCS cross-chapter migration edge, without a second node; qualified — no instance history is drawn) |
| Focus arc above anchor (single at +215,-24; 2 @ -129.6°/-50.4° rx205; 3 @ -135°/-45°/90° rx225; ≥4 from -135° rx245+) | Loosely inspired, FreeHand values: focus angles 1@-55°, 2@-35°/-145°, 3@-25°/-90°/-155°, ≥4 from -90° step 360/n, rx150/ry104; context ring rx232/ry164 centred on the anchor (FCS context is box-relative/outside-frame — divergence: FreeHand context nodes can fall inside the focus frame) |
| Focus frame: exact bbox of the focus-location group, dashed blue border-2, title + progress | FreeHand diverges on membership: frame = primary anchor + every entity clustered at that anchor (all primary-anchor members count as focus in `ndstgClusterLayout`) + scene participants anchored elsewhere; edge geometry is NOT included in the bbox (drop any "exact incl. edges" reading). Dashed `var(--link)` frame, padding 16, title "焦点子图 · 第X章 SNN · 场景名", mono "Tick n/total", 2px `var(--link)` progress; fit centres frame |
| Spatial corridor: dashed green small arrows, label >180px; edges show once both anchors have appeared in the window | Adapted: quadratic arcs, dashed (`viz_edge.dash`), arrowheads, `var(--ok)` highlight when the scene primary location is an endpoint, mid-arc pill with `relative_direction` when arc > 180 units. Divergence: FreeHand also requires an edge state point at/before the cursor (`ndstgEdgeAt`), so a spatial arc can lag its anchors' first appearance |
| Belonging edges: dashed straight lines, one per (entity, associated location), flow animation in focus, mid pill | Adapted: one dashed quadratic per entity to its *current* anchor only (bow 0.12), flow animation while in focus (off under `prefers-reduced-motion`), pill at ~65% along the arc showing the status tag on focus/hover/select |
| Interaction edges: quadratic avoiding anchor cards, sine offset by index, arrow by semantic colour, click jumps scene | Adopted simplified: control point = midpoint + perpendicular bow `clamp(dist*0.22, 18, 70) * (idx odd ? -1 : 1)` + 27-unit endpoint lift when an endpoint sits within 170 units of its anchor (focus ring distance is 104–150, so focus pairs lift; distant pairs do not); arrowheads in `viz_edge.color`; click → jump to the edge's current state's scene start + select source. Divergence: data `entity_interaction` edges only (FCS also builds co-presence matches) |
| Transport: Play/Pause amber while playing, restart = `onTickChange(1)`, prev/next scene, 1-tick range, readout SNN · Tick n/total | Adopted with FreeHand extension: the scene-bound clamp and restart-clears-bound are FreeHand additions (FCS has no bound). Accent = `var(--amber)` background while playing (theme token); readout mono tabular "SC_0012 · Tick 19/20" |
| Three-track table (w-32 label column, minmax(150px,1fr)) over the sliding-window `visibleScenes` only, entity track chips | Deliberate divergence: FreeHand rail lists EVERY scene/entity (20 total, no window culling). Two rows (scene/location), no label column, `minmax(132px, 1fr)`; entity track replaced by participant chips. Rail alignment claim = two-row shape + playhead only |
| Chapter badge strip / chapter navigation | Rail column header shows "第X章"/"Ch.N" (first chapter containing the scene); no separate chapter chrome — the rail *is* the navigation. PREV/NEXT scene buttons cover stepping |
| Avatar pill h-8: colour initial + name 11px semibold + chapter mono sub | Adapted in SVG with deviation: rounded rect 38 tall, disc initial, name 12px, **status tag** 10px (not chapter); locations: pin icon + name (names >7 chars truncated with ellipsis; full name in `<title>`/aria), 56 tall; rules: hexagon + text label. Focus-box half-extents per code: location 92×34, character 76×24, rule 24×28 |
| Narrative signal lanes (foreshadow/suspense/reveal cards) | Skipped: demo data has no signals; structure reserved by keeping detail/state blocks separate |
| Cross-chapter migration edges (violet arcs between per-chapter instances) | Absent by design: single-instance model; position migration expresses the move (equivalent in intent, not identical — no instance history drawn) |
| Scene-bound clamp + restart-clears-bound | FreeHand extension, no FCS counterpart (FCS restart = `onTickChange(1)`) |
| Anchor persistence mechanism | Renderer special-case in `draw()` (locations render once any state ≤ tick exists, never faded); `ndstgVisible` unchanged, still reports lifespan fading |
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
Angles/radii are FreeHand's own values (see the adaptation table), loosely
inspired by the FCS tier-0 layout. Location entities themselves sit at their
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
before its first state point it stays hidden (no teleporting-in of future places).
This differs from FCS, where `sceneNumber <= maxVisible` lets an anchor appear
before the cursor reaches it (the window includes future scenes); FreeHand
adapted the rule to first appearance at/before the cursor. Rules keep the
old rule (faded after lifespan) — they are concepts, not places. This changes the
browser test's tick-1 expectation (3 visible nodes become 4: +夜路 already there…
tick 1 states: 高阳/精神病人/夜路 already visible; the change shows at later ticks
where locations previously faded/hid). `ndstgVisible` itself is untouched; the
renderer treats `entity_type === "location"` specially. Tests updated accordingly.

### Focus box (`ndstgFocusBox`, pure, exported)

Focus group = primary anchor + non-location entities whose current state
`location_id` is the primary anchor OR who are participants of the current scene.
Edge geometry is deliberately NOT part of the bbox (FreeHand divergence from the
FCS "focus-location participants only" definition is the other half: any
participant counts, wherever anchored). Box = bbox over member node centres
extended by per-kind half-extents (location 92×34, character 76×24, rule 24×28,
as in code) + 16px padding, clamped to the world. Returns null when no scene
contains the tick. Progress (single source of truth, frame bar and rail playhead
alike): `span > 0 ? (tick − start) / span : 1`, clamped [0,1] — first tick of a
multi-tick scene = 0, last = 1, single-tick scene (span 0) = 1 (complete).
`fitView` computes scale in world units (`min(880/box.w, 560/box.h) * 0.88`,
clamped 0.4–2.0) and centres the frame; scene jumps refit, per-tick drags do not.

## Known limitations (screenshot self-check, tick 10 / SC_0006)

- At fit zoom, belonging-edge pills can still overlap anchor cards (they sit at
  ~65% along the arc); pan/zoom separates them.
- Context-ring nodes can fall inside the focus frame (anchor-centred rings) and
  context spatial arcs cross the frame — the frame is a focus aid, not a clip.
- First screenful (source + transport + canvas + rail head) needs a tall-enough
  drawer (~660px+); shorter drawers scroll the rail/state below the fold by design.
- Long location names truncate to 7 chars + ellipsis on the anchor card; the full
  name stays in `<title>`/aria and the detail panel.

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
columns. Column = button: line1 "SNN · 第X章" (chapter = first chapter whose
`scene_ids` contains the scene; 回次 appears only as the rail's chapter label),
line2 "T{a}-{b}", line3 truncated scene title;
location row: colour dot + primary location name. Current column (scene at tick)
gets `.on` + a vertical playhead line positioned by tick-in-scene progress.
Click → scene start (bound). Rail auto-scrolls current column into view on tick
change (`scrollIntoView({inline:'nearest'})`, guarded during user scroll is
unnecessary at this size). Scenes with an invalid `tick_range` are skipped
and reported in the panel's skipped note (no silent vanishing).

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
  char 11px theme-safe (`var(--bg)` on the data colour disc); name 12px semibold anchored start after disc; status tag 10px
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
  carry the chapter number and are the navigation; a select duplicates it and truncates titles.
