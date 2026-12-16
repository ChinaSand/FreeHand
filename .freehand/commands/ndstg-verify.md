---
description: 只验不改：validate+eval+audit 全跑，输出行号级报告
---

按仓库 `.freehand/skills/ndstg/SKILL.md` 执行，只读不写：不修改任何数据或代码文件。

上下文取自参数：`$ARGUMENTS`（格式 `数据路径 章目录:起-止`）。
缺失按 skill 的参数兜底链解析：数据路径 参数 > 会话最近 validate/audit
路径 > 仓库默认演示数据路径 > `ndstg_project/` 目录探测；章节目录按同一
兜底链 （原文根 = 存放同名书目目录的仓库外根目录，书名取自数据
`project.title`）。无原文可比时只跑 validate+eval 并在报告说明，不跑
audit（`--chapters` 必填，无原文无从构造）。

步骤：
1. `freehand ndstg validate <数据路径>` —— 逐条列 PASS/WARN/FAIL 与定位 id。
2. `freehand ndstg eval <数据路径> --tick N` —— 逐 tick 看切片：每位参与者
   的切片地点等于其状态点 `location_id` 才算一致（默认只切片最后一个 tick，
   范围验收须逐 tick 给 `--tick`）。
3. `freehand ndstg audit <数据路径> --chapters <DIR:START-END>` —— 候选差集含章行号；
   无原文时跳过本步并在报告说明。
4. 输出报告：每条问题一行，带 entity/tick/scene id 与章行号；audit 候选按
   skill 处置规则逐条归类（有行号支撑点名待落数据、纯噪声点名归类）；
   总结论只说合格/不合格与缺口清单，不附修复补丁，不以提问结尾。
