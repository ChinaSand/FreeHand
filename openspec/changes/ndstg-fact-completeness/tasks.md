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
| 3 | Li parents at hall (ch5:131-135) | Not modelled as entities (unnamed, no later role); noted in LOC_HALL state + SC_0006 summary |
| 4 | Homeroom/math teacher (ch4:161-205; ch5:135,141) | Modelled: ENT_TEACHER T7/T10 |
| 5 | Liu stallholder, lost one (ch7:47-81) | Modelled: ENT_LIUDAYE T14 + chi rule |
| 6 | Fat clerk (ch9:105-135,177-187) | Modelled: ENT_FATCLERK T19 |
| 7 | Qingling cousin, method source (ch10:85-101) | Modelled: ENT_COUSIN T20 + RULE_DISCRIMINATION |
| 8 | Chi-beast rule (ch6:49-57) | Modelled: RULE_CHI_BEAST T11/T14 |
| 9 | Qingling/Qingling-persona dominance timing | Hedged: T8 summary corrected; no dominance claim before ch5 self-disclosure (ch5:161-169) |
| 10 | Smell-175 = shot patient (ch7:89-99) | Modelled: EDGE_INT_PATIENT_HUANG at T14; T1 keeps on-scene image only |
| 11 | Lookout woman (ch10:75,139-141: "he wife?") | Not modelled (speculation only); hedged in RULE_BEAST_AWARENESS T20, LOC_LOOKOUT T20, SC_0012 |
| 12 | Two nurses in headline (ch1:71) | Not modelled (unnamed victims, headline only); noted in Gao T1 + SC_0001 |
| 13 | Luck system: passive, 60min/+1, six attrs, hidden list/panel (ch3:59-241; ch8:69-159) | Modelled: RULE_LUCK_SYSTEM T5/T6/T16 incl. 12/12/11/11/10/10 float then all +6 |
| 14 | Attribute add process ch8 (float, luck 30, hidden panel locked) | Modelled: Gao T16 + RULE_LUCK_SYSTEM T16 |
| 15 | Geography: Lijiang, east/west, 9 districts, Shanqing/Feiyang (ch9:3-11) | Modelled in LOC_QINGYANG_BRIDGE_EAST/LOC_LOOKOUT/LOC_NIGHT_ROAD attrs |
| 16 | Cousin discrimination detail (ch10:81-101: male instant vs slow, female tacit) | Modelled: RULE_DISCRIMINATION T6 (ch4 form) + T20 (ch10 form) |
| 17 | Condom etc. traces in 501 (ch10:51-61) | Not an item entity (disposable disguise trace); noted in SC_0012 summary; phone/ID modelled instead |
| 18 | Props: Tang sword/dagger/pistol/iron box/sniper/slips/medicine/phone/ID (throughout) | Modelled: 9 ITEM_* entities with holder-transfer states |
| 19 | Places: hall vs tearoom, cafe, police gate, hospital ER, lookout, 601 (ch5-10) | Modelled: 6 LOC_* + spatial edges; co-located pairs share scenes with unified=false |
| 20 | Per-chapter hooks (ch1 warning … ch10 shadow blocks rifle) | Covered by existing tick summaries + backfilled states; no hook dropped |
| 21 | Interiority/motive (fear, suspicion reasoning, "if shooter were grandma…") | Optional layer, not fact layer: lives in summaries/T16 inference wording; not counted as missing facts |
| 22 | Ch11 facts (rope descent, Wang awakening) | Excluded by scope; T20 notes boundary only |

Audit after backfill: person candidates 31 → 19, all generic fragments
(金属/白色/儿子/方面/江面/万分之/白菜/马上/马尾/常人/文种/曾经/毛巾/白布/谢谢/高中/高考);
儿子 = generic kin word for Gao himself (ch8:171-183), no missed person.
Prop hits (枪/刀/匕首/铁盒/纸条/药/手机/身份证/子弹) all have ITEM_* entities
except 子弹 (ammunition, inside pistol/sniper states) and 绳子 (0 hits in ch1-10).

## 4. Verification and PR

- [x] 4.1 `freehand ndstg validate` 21 PASS / 0 WARN / 0 FAIL; eval slices
  checked; audit above; pyflakes clean; `pytest -q
  tests/test_ndstg_tool.py tests/test_ndstg_panel.py` (107 passed);
  browser test counts updated (run on CI / `--require-browser`).
- [x] 4.2 OpenSpec `ndstg-fact-completeness` validates; not archived.
- [x] 4.3 Commit, push, open PR (not merged) with ledger in body.
