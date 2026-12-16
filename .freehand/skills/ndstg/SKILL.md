---
name: ndstg
description: 小说原文解构为 NDSTG 时空图谱（解构/图谱/NDSTG/时空）：按 tick/scene/chapter 建模、自检 validate/eval/audit、逐章溯源修正
---

# NDSTG 解构

把小说原文章节解构为带 tick 时间轴的图谱数据（实体、场景、章节、边），
数据只能经 `freehand ndstg` CLI 自检：`validate` 查机检不变量、`eval` 看
某时刻切片、`audit` 对照原文列候选缺漏。三者都是候选报告，不自动改数据。

## 解构流程

1. 索引优先：先读项目 `project.source_chapters` 与章节标题列表定范围；
   大书不全量读，只读本轮章范围，每章先扫标题与首尾段落定位场景切分。
2. 逐章扫描五个维度：人物出场（canonical/aliases）、地点迁移
   （`location_id` 随场景推进）、状态跃迁（身份/觉醒/生死变化点要有状态点）、
   规则陈述（带数字或限定语的台词原句）、道具转移（枪/纸条/铁盒等易主或使用）。
3. 切分场景：Scene 按时空统一性切分——同一地点且时间连续归一场景；
   跨地点或时间断层（梦境/回忆/次日）另起场景，新地点即新主地点。
   确需一个场景跨地点时显式声明 `spatially_unified: false`（如 shipped 的
   SC_0002/SC_0007），不要靠省略声明蒙混。
4. 落 tick：每条事实落到 tick；同一时刻多实体变化共用同一 tick，
   `changed_entities`/`changed_edges` 必须与状态点双向一致。
5. 跑校验闭环（见下），合格再交付。

## Schema 规范

下表「强制」列指 `freehand ndstg validate` 是否机检：强制 = 不合格报 FAIL/WARN；
约定 = validate 不查、靠人工与 audit 候选。

| 对象 | 必备字段 | 约束（强制/约定） |
|---|---|---|
| character | `entity_id, canonical_name, aliases, layer, lifespan_ticks, viz_base, state_timeline[]` | 状态点带 `location_id`（强制：须存在且为地点实体）、`type_attrs`（约定）、`viz_state{color,status_tag?}`（强制 WARN：缺失或类型错报 WARN） |
| location | 同上，状态点 `location_id` 指向自身 | 每次出场要有状态点（约定）；`viz_base.canvas_pos` 决定画布位置（约定） |
| item | 同上 | 道具实体须有持有人转移的状态点（约定）；无 item 实体不是结构错误，靠 audit 道具词候选提示、人工判定是否建实体 |
| faction_or_rule | 同上 | rule 状态点必须记真实揭示事件（章行号）（约定，validate 查不出套话）；禁套话式收束点 |
| tick | `tick, scene_id, narrative_time, changed_entities, changed_edges, summary` | tick 单调连续无缺无重（强制）；`scene_id` 须指向存在场景（强制）；`narrative_time.time_relation` 枚举（约定） |
| scene | `scene_id, tick_range, primary_location_id, participant_ids, source_chapters, factual_summary, spatially_unified, temporally_continuous` | 场景按 `tick_range` 无缝划分全 tick 轴（强制）；主地点须为地点实体（强制）；`participant_ids` 必填且逐项可解析（强制）；参与者区间内无状态点是 WARN 候选，非硬错（见已知坑） |
| chapter | `chapter_id, source_chapter, tick_range, scene_ids, title?` | `tick_range` 恰为成员场景并集（强制）；每章须能解析出章号且不重号（强制）；`scene.source_chapters` 每个数字须有章节对象（强制） |
| edge | `edge_id, source_id, target_id, edge_category, state_timeline[], viz_edge` | `edge_category ∈ {spatial_topology, entity_interaction, rule_application}`（强制枚举）；`spatial_topology` 两端须为地点（强制）；`direction` 可选，出现时边级与状态点级都须 ∈ `{directed, undirected}`（强制）；缺 `direction` 不算错、只是未声明 |
| lifespan | `lifespan_ticks = [首状态 tick, 末状态 tick]` | 状态 tick 严格递增（强制）；状态点 tick 须落在该状态 `scene_id` 的 `tick_range` 内（强制） |

可视化要求：`viz_base{shape,size,canvas_pos{x,y}}` 与边 `viz_edge{color,width,dash}`、
状态点 `viz_state{color,status_tag}`——缺失只 warn，但新数据应补齐（地点缺
`viz_state` 是已知 shipped 痕迹，不要以此放宽新数据）。

## 已知坑

- 出处 ≠ 归属：章号/场景出处不等于实体归属或持有人；道具在谁手要指到行号。
- 推测须 hedge：原文两说并存（如年龄四岁/五岁）两说都记，不裁决。
- 范围外细节禁回填：第 11 章才揭晓的细节（如绳索倒挂）不得写进第 10 章事实。
- 地点须随场景迁：人物跨场景后状态 `location_id` 必须同步，不留在旧地点漂移
  （shipped 数据实有两例：高阳 T2 仍在 SC_0001 夜路主场景却记家中地点、
  黄琦 T8 在 SC_0004 教室场景却记教导处；逐 tick 核对场景主地点）。
  例外：场景显式声明 `spatially_unified: false` 时跨地点合法（如 SC_0002/SC_0007）。
- 总结句须忠于原文措辞：`factual_summary` 禁改写关键动作（原文「轻轻一握拳，
  红点消失」不得写成「折叠监控」）；改写即造假。
- 参与者须与状态点一致（WARN 候选）：列在参与者里而区间内无状态点，validate 只报
  WARN——它分不清「在场但未变」与「从未在场」，人判后决定补状态点还是删参与者，
  不要见 WARN 就无条件补点凑数。
- rule 禁套话：弧段收束句（「规则仍在——…」）不是状态点，必须有真实揭示行。

## 校验闭环

```
freehand ndstg validate <path>        # 机检全过（只有 WARN 可放行）
freehand ndstg eval <path> --tick N   # 看切片：地点一致性、faded
freehand ndstg audit <path> --chapters DIR:START-END   # 原文候选差集
→ 修事实层 → 再 validate（循环）
```

不合格三轮停下报告（附逐条 FAIL 与对应章行号），禁放宽标准凑 PASS。
每条事实须能指到章行号；指不出行号的事实删或降级为推测并 hedge。
