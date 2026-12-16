---
name: ndstg
description: 小说原文解构为 NDSTG 时空图谱（解构/图谱/NDSTG/时空）：按 tick/scene/chapter 建模、自检 validate/eval/audit、逐章溯源修正
---

# NDSTG 解构

把小说原文章节解构为带 tick 时间轴的图谱数据（实体、场景、章节、边），
数据只能经 `freehand ndstg` CLI 自检：`validate` 查机检不变量、`eval` 看
某时刻切片、`audit` 对照原文列候选缺漏。三者都是候选报告，不自动改数据。

agent 全程自主完成解构-校验-修复闭环，过程中不问人；完成即给出合格/缺口
结论。仅当多候选无法区分、或范围涉及不可逆删除时，用一条带选项的单条
问题收敛确认，其余情况一律按下方兜底链与判定程序自行处置。

## 参数兜底链

命令参数缺失时按序解析，不猜目录、不先问人：

- 数据路径：参数 > 会话最近 validate/audit 路径 > 仓库默认演示数据路径
  > 仓库根探测 `ndstg_project/` 目录（有 `manifest.json` 即命中）。
- 章节目录：参数 > 原文根探测（书名取自数据 `project.title` / `project.label_zh`
  或已命中目录名）> 数据 `project.source_chapters` 对应文件在原文根下搜索 >
  无原文时只跑 validate+eval 并在报告说明。原文根定义为「存放各书同名
  书目目录的仓库外根目录」，按序探测：AGENTS.md 约定的仓库外小说原文根 >
  仓库同级目录（仓库父目录下与书名同名的目录）> 已命中目录的父目录；
  命中后在其下找同名书目目录，目录内须含章节文件（`contents/` 或平铺
  章节文本均可）。三处皆无以「无原文」处置，不猜第三个不相干路径。

## 解构流程

1. 索引优先：先读项目 `project.source_chapters` 与章节标题列表定范围；
   大书不全量读，只读本轮章范围，每章先扫标题与首尾段落定位场景切分。
2. 逐章扫描五个维度：人物出场（canonical/aliases）、地点迁移
   （`location_id` 随场景推进）、状态跃迁（身份/生死变化点要有状态点）、
   规则陈述（带数字或限定语的台词原句）、道具转移（易主或被使用的道具）。
3. 切分场景：Scene 按时空统一性切分——同一地点且时间连续归一场景；
   跨地点或时间断层（梦境/回忆/次日）另起场景，新地点即新主地点。
   确需一个场景跨地点时显式声明 `spatially_unified: false`，不要靠省略
   声明蒙混；声明后每一 tick 仍须按原文当前位置更新 `location_id`，
   声明只是豁免「主地点单一」这一条，不豁免逐人定位。
4. 落 tick：每条事实落到 tick；同一时刻多实体变化共用同一 tick，
   `changed_entities`/`changed_edges` 必须与状态点双向一致。禁增删重排 tick
   或改序号语义；确需重排时全链同步 `changed_entities`/状态点/`tick_range`。
5. 跑校验闭环（见下），合格再交付。

## Schema 规范

下表「强制」列指 `freehand ndstg validate` 是否机检：强制 = 不合格报 FAIL/WARN；
约定 = validate 不查、靠本 skill 的判定程序与 audit 候选。

| 对象 | 必备字段 | 约束（强制/约定） |
|---|---|---|
| character | `entity_id, canonical_name, aliases, layer, lifespan_ticks, viz_base, state_timeline[]` | 状态点带 `location_id`（强制：须存在且为地点实体）、`type_attrs`（约定）、`viz_state{color,status_tag?}`（强制 WARN：viz_state 缺失、类型错、或 color/status_tag 皆缺时报 WARN；二者有其一即过） |
| location | 同上，状态点 `location_id` 指向自身 | 每次出场要有状态点（约定）；`viz_base.canvas_pos` 决定画布位置，两地点画布坐标过近由 validate 的 `NDSTG_CANVAS_OVERLAP` 报 WARN（强制 WARN） |
| item | 同上 | 道具实体须有持有人转移的状态点（约定）；无 item 实体不是结构错误，靠 audit 道具词候选提示，按处置程序判定是否建实体 |
| faction_or_rule | 同上 | rule 状态点必须锚定真实揭示行（约定，validate 查不出套话）；弧段收束句不算状态点 |
| tick | `tick, scene_id, narrative_time, changed_entities, changed_edges, summary` | tick 单调连续无缺无重（强制）；`scene_id` 须指向存在场景（强制）；`narrative_time.time_relation` 枚举（约定） |
| scene | `scene_id, tick_range, primary_location_id, participant_ids, source_chapters, factual_summary, spatially_unified, temporally_continuous` | 场景按 `tick_range` 无缝划分全 tick 轴（强制）；主地点须为地点实体（强制）；`participant_ids` 必填且逐项可解析（强制）；参与者区间内无状态点是 WARN 候选，非硬错（按判定程序处置） |
| chapter | `chapter_id, source_chapter, tick_range, scene_ids, title?` | `tick_range` 恰为成员场景并集（强制）；每章须能解析出章号且不重号（强制）；`scene.source_chapters` 每个数字须有章节对象（强制） |
| edge | `edge_id, source_id, target_id, edge_category, state_timeline[], viz_edge` | `edge_category ∈ {spatial_topology, entity_interaction, rule_application}`（强制枚举）；`spatial_topology` 两端须为地点（强制）；`direction` 可选，出现时边级与状态点级都须 ∈ `{directed, undirected}`（强制）；缺 `direction` 不算错、只是未声明 |
| lifespan | `lifespan_ticks = [首状态 tick, 末状态 tick]` | 状态 tick 严格递增（强制）；状态点 tick 须落在该状态 `scene_id` 的 `tick_range` 内（强制） |

可视化要求：`viz_base{shape,size,canvas_pos{x,y}}` 与边 `viz_edge{color,width,dash}`、
状态点 `viz_state{color,status_tag?}`——机检为 WARN（viz_state 须含 color 或
status_tag 之一），新数据应补齐，不要以既有缺失放宽新数据。

## 判定程序（通用规则，不靠个案）

- 出处 ≠ 归属：来源章节与分片归属是两条独立轴线。某事实的出处章节行号
  不证明它属于当前分片、场景或持有人；持有人/归属须另指一行原文。
- 推测须 hedge：原文带疑问、推测、转述语气的叙述记为推测状态点，语气词与
  视角是判定依据；原文两说并存则两说都记，不裁决；来源方不同则分记或在
  epistemic 层标明来源方。把推测写成定论是造假。
- 范围外禁回填：本轮范围外章节的细节只记范围外注记，不写进本弧事实；
  范围由命令参数或数据 `project.source_chapters` 声明。范围外才揭晓的
  细节不得倒填进更早的场景/状态。
- 总结句忠实：`factual_summary`/`change_summary` 只能转写原文已有的动作与
  状态，动词强度不得超过原文；原文的轻微动作不得改写为更强的完成动作，
  关键动作禁换词。
- 地点迁移：逐 tick 按原文当前位置更新 `location_id`。validate 的 drift 检查
  是 WARN 级：参与者状态点 `location_id` ≠ 场景主地点时报
  `NDSTG_LOCATION_DRIFT` WARN，场景显式声明 `spatially_unified: false` 时
  该 WARN 不报。分叉处置：原文确为多地点场景 → 声明 `spatially_unified: false`
  并逐 tick 标对各自地点；原文为单地点而状态点记错 → 修状态点，不靠声明
  消 WARN。声明不豁免定位，只豁免单一主地点这一项检查。
- 参与者无状态点（WARN 候选）的处置：区间内无状态点的参与者，查原文该
  区间——「出现」指具身在场（有动作/对白/被描写位置），仅被提及、被复指、
  别名出现不算在场。具身出现但状态未变 → 保留参与者、不补造状态点（carried
  语义由渲染层表达）；区间内从未具身出现（仅提及或从未出现）→ 移出参与者表。
  结论写进报告，不提问。
- rule 状态点必须锚定真实揭示行：带行号的陈述行、揭示该规则存在的原文行
  才算状态点；弧段收束句、泛化复述套话不算，宁可缺状态点也不造套话点。
- audit 候选逐条处置：有原文行号支撑即落数据（建实体/补状态点/补边）；
  纯噪声（复指、通用词、已建模实体的别名）在报告中点名并归类，不留置。

## 校验闭环

```
freehand ndstg validate <path>        # 机检全过（只有 WARN 可放行）
freehand ndstg eval <path> --tick N   # 看切片：地点一致性、faded
freehand ndstg audit <path> --chapters DIR:START-END   # 原文候选差集
→ 修事实层 → 再 validate（循环）
```

完成标准：validate 0 FAIL + eval 口径一致 + audit 候选逐条处置完毕，三者
齐备才算完成。eval 口径一致指当前场景切片一致：切片中每位参与者的地点
等于其状态点 `location_id`（`freehand ndstg eval <path> --tick N` 逐 tick
核对，不只看默认的最后一个 tick）。audit 需原文（`--chapters` 必填）：
无原文时只跑 validate+eval 并在报告说明，跳过 audit 不算处置未完。
修不动的条目在报告中逐字说明证据缺口并继续其余项，不整体停摆。同类问题
三轮无进展时在报告中升级说明并继续可独立完成的部分，不放宽标准凑 PASS、
不删除原文事实凑 PASS。每条事实须能指到章行号；指不出行号的事实删或降级
为推测并 hedge。完成即给出结论（合格或缺口清单），不以提问结尾。
