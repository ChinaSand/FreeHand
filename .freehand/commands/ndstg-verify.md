---
description: 只验不改：validate+eval+audit 全跑，输出行号级报告
---

按仓库 `.freehand/skills/ndstg/SKILL.md` 执行，只读不写：不修改任何数据或代码文件。

上下文取自参数：`$ARGUMENTS`（格式 `数据路径 章目录:起-止`；缺失章节参数时只跑 validate+eval 并说明）。

步骤：
1. `freehand ndstg validate <数据路径>` —— 逐条列 PASS/WARN/FAIL 与定位 id。
2. `freehand ndstg eval <数据路径>`（必要时 `--tick N`）—— 看当前时空切片地点一致性。
3. `freehand ndstg audit <数据路径> --chapters <DIR:START-END>` —— 候选差集含章行号。
4. 输出报告：每条问题一行，带 entity/tick/scene id 与章行号；总结论只说合格/不合格，
   不附修复补丁。
