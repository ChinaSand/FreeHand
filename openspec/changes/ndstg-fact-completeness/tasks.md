# Tasks

## 1. Ledger (stage A: inventory before data)

- [x] 1.1 Read chapters 1-10 line-by-line (1982 lines) and the shipped
  20-entity data; extract four ledgers (people / places+moves / props /
  rules+events) with chapter:line anchors.
- [x] 1.2 Diff against shipped data; every "known must-check" item from the
  brief ticked in §3 below. No data edited before this ledger existed.

## 2. Backfill (stage B: reuse existing ticks)

- [x] 2.1 New characters: grandparents, parents, sister, teacher, Liu
  stallholder, hotel clerk, cousin (hedged beast-identity for family).
- [x] 2.2 New places: funeral hall, cafe, police gate, hospital ER, lookout
  platform, room 601 (+ bridge/hall states); five scenes declare
  `spatially_unified: false`.
- [x] 2.3 New items: Tang sword, dagger, Huang pistol, iron box, M82A1,
  three slips, medicine, phone, Wang ID card — each with holder states.
- [x] 2.4 New rules: luck system (ch3 + ch8 float/add/30/hidden panel),
  chi-beast (ch6 + ch7 Liu), discrimination method (ch4 test + ch10 cousin
  version); smell-175 same-person edge at T14.
- [x] 2.5 Fix Qingling T8 persona over-claim (dominance unmarked in text).

## 3. Reconciliation ledger (100% = modelled OR accounted below)

| # | Fact (anchor) | Disposition |
|---|---|---|
| 1 | Gao family five (ch1:9-31 breakfast; ch8:41-49 suspicion) | Modelled: ENT_FAMILY_GRANDPA/GRANDMA/DAD/MOM + ENT_SISTER, states T1/T2/T6/T16, kin edges; beast-identity hedged as Gao's inference (T16) |
| 2 | Wang confession prank backstory (ch2:7-31,135) | Modelled: Wang T19 custom+summary, SC_0002 summary |
| 3 | Li parents at hall (ch5:131-135; present at T10-T11) | Modelled after review: ENT_LI_PARENTS hedged entity (unnamed) T10/T11 states + EDGE_INT_TEACHER_LIPARENTS; previously omitted, review ruled 100% bar requires acting across T10-11 |
| 4 | Homeroom/math teacher (ch4:161-205; ch5:135,141) | Modelled: ENT_TEACHER T7/T10 |
| 5 | Liu stallholder, lost one (ch7:47-81) | Modelled: ENT_LIUDAYE T14 + chi rule |
| 6 | Fat clerk (ch9:105-135,177-187) | Modelled: ENT_FATCLERK T19 |
| 7 | Qingling cousin, method source (ch10:85-101) | Modelled: ENT_COUSIN T20 + RULE_DISCRIMINATION |
| 8 | Chi-beast rule (ch6:49-57) | Modelled: RULE_CHI_BEAST T11/T14 |
| 9 | Qingling/Qingling-persona dominance timing | Hedged: T8 summary corrected; no dominance claim before ch5 self-disclosure (ch5:161-169) |
| 10 | Smell-175 = shot patient (ch7:89-99) | Modelled: EDGE_INT_PATIENT_HUANG at T14; T1 keeps on-scene image only |
| 11 | Lookout woman (ch10:129-141; “他老婆？” ch10:139-141) | Modelled after review as hedged ENT_LOOKOUT_WOMAN (identity 推测为黄警官妻子, T20 only, LOC_LOOKOUT) + EDGE_INT_014 retarget; wife-suspicion motive clause ch10:141 in RULE_BEAST_AWARENESS T20 |
| 12 | Two nurses in headline (ch1:71) | Not modelled (unnamed victims, headline only); noted in Gao T1 + SC_0001 |
| 13 | Luck system: passive, 60min/+1, six attrs, hidden list/panel (ch3:59-241; ch8:69-159) | Modelled: RULE_LUCK_SYSTEM T5/T6/T16 incl. 12/12/11/11/10/10 float then all +6 |
| 14 | Attribute add process ch8 (float, luck 30, hidden panel locked) | Modelled: Gao T16 + RULE_LUCK_SYSTEM T16 |
| 15 | Geography: Lijiang divides city, east/west, 9 districts, Shanqing = east district 5, Feiyang (ch9:3-11) | Modelled: clauses added to LOC_QINGYANG_BRIDGE_EAST summary+attrs and LOC_LOOKOUT attrs (T18/T20) |
| 16 | Cousin discrimination detail (ch10:81-101: male instant vs slow, female tacit) | Modelled: RULE_DISCRIMINATION T6 (ch4 form) + T20 (ch10 form) |
| 17 | Condom etc. traces in 501 (ch10:51-61) | Not an item entity; purpose clause “制造行为逻辑痕迹防兽怀疑”(ch10:51) recorded in SC_0012 summary; no false T19/T20 pointer |
| 18 | Props: Tang sword/dagger/pistol/iron box/sniper/slips/medicine/phone/ID (throughout) | Modelled: 9 ITEM_* entities; per-item truth: Tang sword 青灵 (T5/T13 self-held, sheaths); dagger 青灵 (T6/T12, T6 placement inferred by text, not asserted as pre-planned); pistol T1 未明示→ch4 黄琦, broken T13; ironbox+sniper T18 高阳背负 (青灵取出/装包)→T19 青灵; slips 黄琦→青灵 T15; drug 青灵→高阳 T6→used T7; phone 高阳 (T2/T9 reference/T19; T3 Wang prank misuse not physical transfer; T6 Gao→sister money transfer event, phone holder still Gao); ID Wang→青灵 T19 |
| 19 | Places: hall vs tearoom, cafe, police gate, hospital ER, lookout, 601 (ch5-10) | Modelled: 6 LOC_* + spatial edges; 5 scenes unified=false (incl. SC_0001); canvas respread grid >=0.21/0.11; LOC_GAOYANG_HOME T1 anchor state; 601 floor not stated (no 六楼) |
| 20 | Per-chapter hooks (ch1 warning … ch10 shadow blocks rifle) | Covered by existing tick summaries + backfilled states; no hook dropped |
| 21 | Interiority/motive (fear, suspicion reasoning, "if shooter were grandma…") | Optional layer, not fact layer: lives in summaries/T16 inference wording; not counted as missing facts |
| 22 | Ch11 facts (rope descent, Wang awakening) | Excluded by scope; T20 notes boundary only |
| 23 | Review fixes (PR #6): renderer item diamond, carried/faded edge styling, retrospective edges, validation checks LOCATION_ANCHOR/CANVAS_OVERLAP/EDGE_ENDPOINT, audit suppression logging, fact wording (T16 hedge, cousin de-claim, sister T1, pistol attr, chi hedge, luck inconsistency note) | Done in commit 2 on this branch |

Audit after backfill: person candidates 31 → 19, all generic fragments
(金属/白色/儿子/方面/江面/万分之/白菜/马上/马尾/常人/文种/曾经/毛巾/白布/谢谢/高中/高考);
儿子 = generic kin word for Gao himself (ch8:171-183), no missed person.
Prop hits (枪/刀/匕首/铁盒/纸条/药/手机/身份证/子弹) all have ITEM_* entities
except 子弹 (ammunition, inside pistol/sniper states) and 绳子 (0 hits in ch1-10).

## 4. Verification and PR

- [x] 4.1 `freehand ndstg validate` 24 PASS / 0 WARN / 0 FAIL (21 + 3 review checks); eval slices checked (carried flagged); audit above; pyflakes clean; `pytest -q tests/test_ndstg_tool.py tests/test_ndstg_panel.py` (112 passed); browser atlas tests pass locally incl. item points/fill + anchor non-overlap; screenshots in /tmp only (not committed).
- [x] 4.2 OpenSpec `ndstg-fact-completeness` validates; not archived.
- [x] 4.3 Commit, push, open PR (not merged) with ledger in body.
