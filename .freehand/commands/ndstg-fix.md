---
description: 按最近 validate/audit 只修事实层，修完复验 validate+eval+audit 三连
---

按仓库 `.freehand/skills/ndstg/SKILL.md` 的判定程序与校验闭环执行本命令。

上下文取自参数：`$ARGUMENTS`（数据路径）。缺失按参数兜底链解析：
会话最近 validate/audit 路径 > 仓库默认演示数据路径 > `ndstg_project/`
目录探测；章节参数缺失时按章节目录兜底链解析原文根。仅当多候选无法
区分、或修复涉及不可逆删除时，用一条带选项的单条问题收敛确认。

规则：
1. 只修事实层：实体/状态/边/参与者/地点/方向等事实字段；禁改 tick 序号语义
   （不增删重排 tick，不改 scene tick_range 的归属含义），禁把推测写成定论。
2. 每处修改先指到原文行号再落笔；指不到行号的「修正」不做，改为报告。
3. audit 候选逐条自行判定：有原文行号支撑即落数据；纯噪声在报告中点名
   并归类，不留用户选。参与者无状态点、地点漂移等 WARN 按 skill 判定
   程序处置，结论写进报告。
4. 修完复验三连并贴原文：`freehand ndstg validate <path>`、
   `freehand ndstg eval <path>`、`freehand ndstg audit <path> --chapters <路径>`。
5. 完成标准三齐才算完成；同类问题三轮无进展时在报告中升级说明并继续
   可独立完成的部分，不放宽 validate 标准、不删除原文事实凑 PASS。
   报告以合格/缺口结论结尾，不以提问结尾。
