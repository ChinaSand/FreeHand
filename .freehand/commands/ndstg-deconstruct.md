---
description: 按 NDSTG skill 解构 $ARGUMENTS 章范围，跑 validate+audit 输出缺漏清单
---

按仓库 `.freehand/skills/ndstg/SKILL.md` 的流程解构：先读 skill 全文再动手。

范围与路径取自参数：`$ARGUMENTS`（格式 `数据路径 章目录:起-止`，如
`src/freehand/web/ndstg-data.js ~/projects/example_novel/异兽迷城/contents:1-10`）。
参数缺失时先问人要，不要猜目录。

步骤：
1. 索引优先：只读本轮章范围，逐章扫描人物出场/地点迁移/状态跃迁/规则陈述/道具转移五维度。
2. 写入或补齐数据（单文件 `ndstg-data.js` 或目录形态 `manifest.json` 分片），不改 tick 序号语义。
3. 跑 `freehand ndstg validate <数据路径>` 与 `freehand ndstg audit <数据路径> --chapters <章目录:范围>`。
4. 输出缺漏清单：validate 的 FAIL/WARN 逐条 + audit 候选（未命名人名、道具词、规则行）逐条，
   每条附章行号；候选≠错误，标注哪些已落数据、哪些待人判定。
