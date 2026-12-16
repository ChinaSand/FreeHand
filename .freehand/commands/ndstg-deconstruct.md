---
description: 按 NDSTG skill 解构 $ARGUMENTS 章范围，跑 validate+audit 输出缺漏清单
---

按仓库 `.freehand/skills/ndstg/SKILL.md` 的流程解构：先读 skill 全文再动手。

范围与路径取自参数：`$ARGUMENTS`（格式 `数据路径 章目录:起-止`）。
参数缺失按 skill 的参数兜底链解析：数据路径 参数 > 会话最近的
validate/audit 路径 > 仓库默认演示数据路径 > `ndstg_project/` 目录探测；
章节目录 参数 > 仓库外原文根下同名书目目录探测 > 数据
`project.source_chapters` 对应文件搜索。仅当多候选无法区分、或范围涉及
不可逆删除时，用一条带选项的单条问题收敛确认，其余按兜底链自行处置。

步骤：
1. 索引优先：只读本轮章范围，逐章扫描人物出场/地点迁移/状态跃迁/规则陈述/道具转移五维度。
2. 写入或补齐数据（单文件 `ndstg-data.js` 或目录形态 `manifest.json` 分片），不改 tick 序号语义。
3. 跑 `freehand ndstg validate <数据路径>` 与 `freehand ndstg audit <数据路径> --chapters <章目录:范围>`。
4. 输出缺漏清单：validate 的 FAIL/WARN 逐条 + audit 候选逐条，每条附章行号。
   audit 候选逐条处置：有原文行号支撑即落数据，纯噪声在报告中点名归类；
   结论按 skill 判定程序写进报告，不留置待决问题。
5. 完成标准三齐（validate 0 FAIL + eval 一致 + 候选处置完毕）才交付；缺口
   逐条写明证据缺口；报告以结论结尾，不以提问结尾。
