---
description: 只验不改：validate+eval+audit 全跑，输出行号级报告
---

按仓库 `.freehand/skills/ndstg/SKILL.md` 执行，只读不写：不修改任何数据或代码文件。

上下文取自参数：`$ARGUMENTS`（格式 `数据路径 章目录:起-止`）。
缺失按 skill 的参数兜底链解析：数据路径 参数 > 会话最近 validate/audit
路径 > 仓库默认演示数据路径 > `ndstg_project/` 目录探测；无原文可比时只跑
validate+eval 并在报告说明。

步骤：
1. `freehand ndstg validate <数据路径>` —— 逐条列 PASS/WARN/FAIL 与定位 id。
2. `freehand ndstg eval <数据路径>`（必要时 `--tick N`）—— 看当前时空切片地点一致性。
3. `freehand ndstg audit <数据路径> --chapters <DIR:START-END>` —— 候选差集含章行号。
4. 输出报告：每条问题一行，带 entity/tick/scene id 与章行号；audit 候选按
   skill 处置规则逐条归类（有行号支撑点名待落数据、纯噪声点名归类）；
   总结论只说合格/不合格与缺口清单，不附修复补丁，不以提问结尾。
