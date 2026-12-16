---
description: 按最近 validate/audit 只修事实层，修完复验 validate+eval+audit 三连
---

按仓库 `.freehand/skills/ndstg/SKILL.md` 的已知坑与校验闭环执行本命令。

上下文取自参数：`$ARGUMENTS`（数据路径；缺失时取会话里最近跑过的 validate/audit 路径，再缺失先问人）。

规则：
1. 只修事实层：实体/状态/边/参与者/地点/方向等事实字段；禁改 tick 序号语义
   （不增删重排 tick，不改 scene tick_range 的归属含义），禁把推测写成定论。
2. 每处修改先指到原文行号再落笔；指不到行号的「修正」不做，改为报告。
3. 修完复验三连并贴原文：`freehand ndstg validate <path>`、`freehand ndstg eval <path>`、
   `freehand ndstg audit <path> --chapters <最近 audit 的章节参数>`。
4. 三轮仍不合格停下报告，不放宽 validate 标准。
