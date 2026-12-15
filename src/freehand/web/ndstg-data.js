// NDSTG v4.0 demo project extracted from the real text of 《异兽迷城》 chapters 1-10
// (穿越 / 觉醒者 / 系统出现 / 囚徒困境 / 身份暴露 / 灭口 / 灭口2 / 第一张纸条 / 第二张纸条 /
// 第三张纸条). Every entity state, edge and tick below traces to that text; ambiguous
// readings are conservative and noted in the change design. canvas_pos / viz colors are
// deterministically derived from the extracted facts (no randomness). This is demo data,
// shipped with the repo — it is not session data and the panel labels it as such.
"use strict";
window.freehandNdstgDemo = {
  "schema": "ndstg/4.0-demo",
  "project": {
    "title": "异兽迷城 · 开篇弧（第1-10章原文解构）",
    "source": "《异兽迷城》第1-10章原文解构（演示数据，非真实会话数据）",
    "source_chapters": [1, 10],
    "label_zh": "演示数据：《异兽迷城》第1-10章原文解构，按 NDSTG v4.0 Schema",
    "label_en": "Demo data: extracted from 《异兽迷城》 chapters 1-10, per NDSTG v4.0 Schema"
  },
  "ticks": [
    {
      "tick": 1,
      "scene_id": "SC_0001",
      "narrative_time": {
        "expression": "高阳穿越的第十二年，18岁生日当天傍晚",
        "time_relation": "past_bg",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG"],
      "changed_edges": [],
      "summary": "高阳骑车回家途中被逃跑的精神病男人撞翻，对方抓肩警告“到处都是怪物，别相信任何人”，随即被警察当场击毙。"
    },
    {
      "tick": 2,
      "scene_id": "SC_0001",
      "narrative_time": {
        "expression": "当晚，高阳服安眠药入睡后",
        "time_relation": "past_bg",
        "time_flow": "dream_recall"
      },
      "changed_entities": ["ENT_GAOYANG"],
      "changed_edges": [],
      "summary": "安眠药入睡做梦：梦回宿主4岁那年夏夜，隔门缝看见爷爷房间里不似人类的粗大鳞片手臂；翌日爷爷“离世”、遗体缺臂，无人能见最后一面。"
    },
    {
      "tick": 3,
      "scene_id": "SC_0002",
      "narrative_time": {
        "expression": "两天后，下午2点，达万广场",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG", "ENT_QINGLING"],
      "changed_edges": [],
      "summary": "高阳赴约与李薇薇约会，青灵在旁等候后离开；青灵初次进入图谱。"
    },
    {
      "tick": 4,
      "scene_id": "SC_0002",
      "narrative_time": {
        "expression": "深夜，送李薇薇回家的路上",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG", "ENT_LIWEIVI"],
      "changed_edges": ["EDGE_INT_001"],
      "summary": "高阳追问爷爷与李薇薇奶奶之死，李薇薇手臂皮开肉绽、鳞片触手钻入高阳，自称“你是我遇到的第一个觉醒者”。"
    },
    {
      "tick": 5,
      "scene_id": "SC_0002",
      "narrative_time": {
        "expression": "同一深夜，紧接着",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING", "ENT_LIWEIVI"],
      "changed_edges": ["EDGE_INT_002"],
      "summary": "高阳触到金色六角星，系统激活：姓名高阳、18岁、人类、状态觉醒，天赋【幸运】序列199、符文神迹；李薇薇临死前触手松退，青灵以唐刀从背后刺穿其心脏并收刀入次元空间。"
    },
    {
      "tick": 6,
      "scene_id": "SC_0003",
      "narrative_time": {
        "expression": "同一深夜，高阳逃回家中卧室后",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG", "ENT_QINGLING"],
      "changed_edges": ["EDGE_INT_003"],
      "summary": "高阳处理伤口后研究系统（存活3小时得3个幸运点，六大属性均为10、运气0）；青灵翻窗入室，以投怀送抱的“测试”确认高阳身份（兽无真生殖系统），留下特效药后离去。"
    },
    {
      "tick": 7,
      "scene_id": "SC_0004",
      "narrative_time": {
        "expression": "次日上午，教室",
        "time_relation": "flashback_today",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING"],
      "changed_edges": [],
      "summary": "次日早自习后青灵当众“戏精”质问高阳李薇薇下落，班主任宣布李薇薇深夜遇害（疑抢劫犯所为）、今晚可陪同去殡仪馆告别。"
    },
    {
      "tick": 8,
      "scene_id": "SC_0004",
      "narrative_time": {
        "expression": "同一上午，教室外走廊",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING", "ENT_HUANGQI"],
      "changed_edges": ["EDGE_INT_004"],
      "summary": "走廊里青灵揪住高阳衣领指控其杀人；黄警官（独放三天前开枪击毙精神病人的警察）拦下高阳，以“配合警察问话”为由将其带往另一办公室——囚徒困境。"
    },
    {
      "tick": 9,
      "scene_id": "SC_0005",
      "narrative_time": {
        "expression": "同日上午9点，教导处",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI"],
      "changed_edges": [],
      "summary": "黄警官笔录问询：李薇薇关系、约会分开时间、监控损坏等；高阳以被虫咬掩饰脸伤，黄警官拍肩“节哀顺变”结束问话。"
    },
    {
      "tick": 10,
      "scene_id": "SC_0006",
      "narrative_time": {
        "expression": "同日傍晚7点，殡仪馆灵堂侧茶水间",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING", "ENT_HUANGQI"],
      "changed_edges": ["EDGE_INT_005", "EDGE_INT_007"],
      "summary": "遗体告别会上青灵在茶水间摊牌双重人格（次人格青翎）、兽占万分之九千九百九十九的比例与只杀觉醒者的规则；黄警官突然推门而入，问“你们说的兽，是什么？”。"
    },
    {
      "tick": 11,
      "scene_id": "SC_0006",
      "narrative_time": {
        "expression": "同一时间，茶水间内",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI", "ENT_QINGLING"],
      "changed_edges": ["EDGE_INT_006"],
      "summary": "黄警官以接水掩护试探二人谈话；高阳以求生游戏《怪兽人类合家欢》搪塞，黄警官含笑离去。青灵判断若其为嗔兽必想独食觉醒者，提议“先灭口”。"
    },
    {
      "tick": 12,
      "scene_id": "SC_0007",
      "narrative_time": {
        "expression": "当晚深夜10点，山青区警局对面咖啡馆",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING", "ENT_HUANGQI"],
      "changed_edges": ["EDGE_INT_008"],
      "summary": "青灵与高阳跟踪黄警官至街心公园，高阳出灌木丛喊住黄警官吸引注意，青灵以匕首破坏监控并俯冲出刀。"
    },
    {
      "tick": 13,
      "scene_id": "SC_0007",
      "narrative_time": {
        "expression": "同一深夜，公园腹地",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI", "ENT_QINGLING"],
      "changed_edges": [],
      "summary": "黄警官三枪击落佯攻匕首，又反射性以枪身抵挡青灵的刀——青灵凭此判断其非嗔兽、收刀称“你不是嗔兽”；黄警官自认觉醒者并致谢未杀。"
    },
    {
      "tick": 14,
      "scene_id": "SC_0008",
      "narrative_time": {
        "expression": "凌晨2点，三医院急诊楼及附近麻辣烫夜宵摊",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI", "ENT_GAOYANG", "ENT_QINGLING"],
      "changed_edges": ["EDGE_INT_009", "EDGE_INT_010"],
      "summary": "黄警官手指接好后请二人吃麻辣烫，坦陈击毙的“精神病人”亦是觉醒者（天赋【嗅觉】序列175，因能分辨兽气味而精神崩溃）；自陈天赋【枪神】序列41，透露天赋共199个、" +
        "数字越小越强。"
    },
    {
      "tick": 15,
      "scene_id": "SC_0008",
      "narrative_time": {
        "expression": "同一凌晨，麻辣烫摊旁",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI"],
      "changed_edges": ["EDGE_INT_011"],
      "summary": "黄警官以50位之后序列表与一个问题为条件，请二人替他办件事；写下三张纸条，约定明天下晚自习后拆第一张，完成一件事再拆第二张，务必遵守。"
    },
    {
      "tick": 16,
      "scene_id": "SC_0009",
      "narrative_time": {
        "expression": "半夜至次日白天，高阳家中与学校",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG"],
      "changed_edges": [],
      "summary": "高阳确认家人疑似兽（爷爷必为兽，其余不敢想）；系统结算27个幸运点共30个，全加运气突破30，六大属性各+6（运气30）。"
    },
    {
      "tick": 17,
      "scene_id": "SC_0010",
      "narrative_time": {
        "expression": "下晚自习后，学校附近无摄像头小巷",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING"],
      "changed_edges": [],
      "summary": "青灵取出两件黑色卫衣、鸭舌帽与口罩让二人换装，拆开第一张纸条：将按纸条去青扬大桥东桥头取物。"
    },
    {
      "tick": 18,
      "scene_id": "SC_0011",
      "narrative_time": {
        "expression": "其后夜里，青扬大桥东桥头桥底",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING"],
      "changed_edges": ["EDGE_INT_012"],
      "summary": "青灵以【金属】能力（感知极限20米、控制极限10米/10公斤）从江中拉起长方形铁盒，内藏黑色狙击枪（M82A1，系统观测耗1幸运点）；高阳背上沉重背包。"
    },
    {
      "tick": 19,
      "scene_id": "SC_0012",
      "narrative_time": {
        "expression": "步行约一小时后，粉红酒店前台与501房",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING", "ENT_WANGZIKAI"],
      "changed_edges": ["EDGE_INT_013"],
      "summary": "第二张纸条命二人去粉红酒店五楼朝南房、六点再开第三张；登记需身份证，青灵从王子凯处取到身份证顺利开房，王子凯尾随开601房。"
    },
    {
      "tick": 20,
      "scene_id": "SC_0012",
      "narrative_time": {
        "expression": "次日清晨6点，501房窗边",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_QINGLING", "ENT_HUANGQI"],
      "changed_edges": ["EDGE_INT_014"],
      "summary": "第三张纸条令青灵在6点杀黄警官身边的女人（对准头部或心脏）；2号观光台目标正是黄警官妻子，青灵架狙开枪瞬间王子凯倒挂挡枪中弹。"
    }
  ],
  "chapters": [
    {
      "chapter_id": "CH_0001",
      "title": "穿越",
      "source_chapter": 1,
      "tick_range": [1, 2],
      "scene_ids": ["SC_0001"]
    },
    {
      "chapter_id": "CH_0002",
      "title": "觉醒者",
      "source_chapter": 2,
      "tick_range": [3, 4],
      "scene_ids": ["SC_0002"]
    },
    {
      "chapter_id": "CH_0003",
      "title": "系统出现",
      "source_chapter": 3,
      "tick_range": [5, 6],
      "scene_ids": ["SC_0002", "SC_0003"]
    },
    {
      "chapter_id": "CH_0004",
      "title": "囚徒困境",
      "source_chapter": 4,
      "tick_range": [7, 8],
      "scene_ids": ["SC_0004"]
    },
    {
      "chapter_id": "CH_0005",
      "title": "身份暴露",
      "source_chapter": 5,
      "tick_range": [9, 11],
      "scene_ids": ["SC_0005", "SC_0006"]
    },
    {
      "chapter_id": "CH_0006",
      "title": "灭口",
      "source_chapter": 6,
      "tick_range": [12, 12],
      "scene_ids": ["SC_0007"]
    },
    {
      "chapter_id": "CH_0007",
      "title": "灭口2",
      "source_chapter": 7,
      "tick_range": [13, 14],
      "scene_ids": ["SC_0007", "SC_0008"]
    },
    {
      "chapter_id": "CH_0008",
      "title": "第一张纸条",
      "source_chapter": 8,
      "tick_range": [15, 17],
      "scene_ids": ["SC_0008", "SC_0009", "SC_0010"]
    },
    {
      "chapter_id": "CH_0009",
      "title": "第二张纸条",
      "source_chapter": 9,
      "tick_range": [18, 19],
      "scene_ids": ["SC_0011", "SC_0012"]
    },
    {
      "chapter_id": "CH_0010",
      "title": "第三张纸条",
      "source_chapter": 10,
      "tick_range": [20, 20],
      "scene_ids": ["SC_0012"]
    }
  ],
  "scenes": [
    {
      "scene_id": "SC_0001",
      "title": "夜路警告与梦回爷爷房",
      "source_chapters": [1],
      "narrative_time": {
        "expression": "18岁生日当天傍晚夜路，及当晚安眠药梦境",
        "time_relation": "past_bg",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": false,
      "tick_range": [1, 2],
      "primary_location_id": "LOC_NIGHT_ROAD",
      "participant_ids": ["ENT_GAOYANG"],
      "factual_summary": "高阳骑车回家被穿病号服的“精神病人”撞翻，对方抓肩喊“怪物！到处都是怪物！快跑！别相信任何人”，随即被警察一枪击毙；当晚安眠药做梦回四岁夏夜，隔门缝看见爷爷房内粗大鳞手的怪物，" +
        "翌日爷爷“离世”、遗体缺臂。"
    },
    {
      "scene_id": "SC_0002",
      "title": "约会、夜路倾诉与李薇薇夜袭",
      "source_chapters": [2, 3],
      "narrative_time": {
        "expression": "两天后周末下午至深夜",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": false,
      "temporally_continuous": true,
      "tick_range": [3, 5],
      "primary_location_id": "LOC_DAWAN_PLAZA",
      "participant_ids": ["ENT_GAOYANG", "ENT_LIWEIVI", "ENT_QINGLING"],
      "factual_summary": "高阳赴达万广场与李薇薇约会（青灵在场后离开）；深夜送李薇薇回家途中，高阳坦白爷爷之死的疑点与所见鳞片手臂，李薇薇当场异变：手臂鳞片化触手钻入高阳口鼻耳道，" +
        "掐颈提起，自称“你是我遇到的第一个觉醒者”。"
    },
    {
      "scene_id": "SC_0003",
      "title": "卧室夜访·青灵的测试",
      "source_chapters": [3, 4],
      "narrative_time": {
        "expression": "夜袭后的同一深夜，高阳卧室",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": true,
      "tick_range": [6, 6],
      "primary_location_id": "LOC_GAOYANG_BEDROOM",
      "participant_ids": ["ENT_GAOYANG", "ENT_QINGLING"],
      "factual_summary": "高阳逃回家处理伤口、研究系统：存活3小时得3幸运点，六大属性10、运气0，天赋列表仅序列199可见；青灵翻窗入室压床测试，以“兽没有真正的生殖系统”确认高阳是人，" +
        "留下特效药后悄然离去；妹妹闯入打断。"
    },
    {
      "scene_id": "SC_0004",
      "title": "教室噩耗与走廊对峙",
      "source_chapters": [4],
      "narrative_time": {
        "expression": "次日上午，教室与走廊",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": true,
      "tick_range": [7, 8],
      "primary_location_id": "LOC_CLASSROOM",
      "participant_ids": ["ENT_GAOYANG", "ENT_QINGLING", "ENT_HUANGQI"],
      "factual_summary": "青灵早自习后当众质问高阳、演足悲痛；班主任宣布李薇薇昨夜遇害（初步定性抢劫犯，胸口被刺当场死亡）；警察到校问话，青灵在走廊揪住高阳指控其杀人；黄警官现身，" +
        "以“配合警察”为由将高阳带往另一办公室。"
    },
    {
      "scene_id": "SC_0005",
      "title": "教导处笔录问询",
      "source_chapters": [5],
      "narrative_time": {
        "expression": "同日上午9点，教导处",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": true,
      "tick_range": [9, 9],
      "primary_location_id": "LOC_TEACHING_OFFICE",
      "participant_ids": ["ENT_GAOYANG", "ENT_HUANGQI"],
      "factual_summary": "黄警官单独笔录：核对李薇薇关系、约会轨迹与分开时间，透露分开路段监控恰好损坏、疑熟人作案；高阳以虫咬掩饰脸伤，答“我什么都不知道”式口径；黄警官拍肩“节哀顺变”结束。"
    },
    {
      "scene_id": "SC_0006",
      "title": "殡仪馆茶水间摊牌",
      "source_chapters": [5, 6],
      "narrative_time": {
        "expression": "同日傍晚7点，殡仪馆茶水间",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": true,
      "tick_range": [10, 11],
      "primary_location_id": "LOC_FUNERAL_TEAROOM",
      "participant_ids": ["ENT_GAOYANG", "ENT_QINGLING", "ENT_HUANGQI"],
      "factual_summary": "遗体告别会后，青灵在茶水间坦白双重人格（次人格青翎）、兽与人的比例为一比一万、兽只杀觉醒者的规则，并以刀片抵喉自证；话音未落黄警官推门问“你们说的兽，是什么？”，" +
        "高阳以游戏搪塞，黄警官接水试探后含笑离去，青灵提议先灭口。"
    },
    {
      "scene_id": "SC_0007",
      "title": "街心公园灭口未遂",
      "source_chapters": [6, 7],
      "narrative_time": {
        "expression": "当晚深夜10点后至凌晨，警局对面咖啡馆与街心公园",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": false,
      "temporally_continuous": true,
      "tick_range": [12, 13],
      "primary_location_id": "LOC_PARK",
      "participant_ids": ["ENT_QINGLING", "ENT_GAOYANG", "ENT_HUANGQI"],
      "factual_summary": "青灵与高阳跟踪黄警官（前胎已被匕首扎坏），以咖啡馆靠窗卡座等候后保持五十米尾随至公园；青灵以金属能力折叠监控，高阳出灌木丛喊住黄警官，青灵俯冲出刀——黄警官以枪抵挡而非双臂，" +
        "青灵据此判断其非嗔兽，收刀致谢未杀。"
    },
    {
      "scene_id": "SC_0008",
      "title": "麻辣烫摊的坦白与三张纸条",
      "source_chapters": [7, 8],
      "narrative_time": {
        "expression": "凌晨2点，三医院急诊楼及麻辣烫夜宵摊",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": true,
      "tick_range": [14, 15],
      "primary_location_id": "LOC_MALATANG_STALL",
      "participant_ids": ["ENT_HUANGQI", "ENT_GAOYANG", "ENT_QINGLING"],
      "factual_summary": "黄警官手指接好后请二人吃麻辣烫，坦言被他击毙的“精神病人”是天赋【嗅觉】序列175的觉醒者；自陈【枪神】41，指出青灵兼具【金属】20与【刀神】32，序列表共199个、" +
        "数字越小越强；随即以50位之后序列表与一个问题为价，写下三张纸条并约明晚拆第一张。"
    },
    {
      "scene_id": "SC_0009",
      "title": "家中疑亲与系统加点",
      "source_chapters": [8],
      "narrative_time": {
        "expression": "半夜至次日白天，高阳家中",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": false,
      "tick_range": [16, 16],
      "primary_location_id": "LOC_GAOYANG_HOME",
      "participant_ids": ["ENT_GAOYANG"],
      "factual_summary": "高阳半夜回家后认定爷爷必为兽、其余家人“不敢想”；凌晨三点泡澡进入系统，结算27个幸运点共30个，因运气突破30触发隐藏加成：六大属性各+6（体力18、" +
        "耐力18、力量17、敏捷17、精神17、魅力16、运气30）。"
    },
    {
      "scene_id": "SC_0010",
      "title": "小巷换装与第一张纸条",
      "source_chapters": [8, 9],
      "narrative_time": {
        "expression": "次日下晚自习后，学校附近无摄像头小巷",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": true,
      "tick_range": [17, 17],
      "primary_location_id": "LOC_ALLEY",
      "participant_ids": ["ENT_QINGLING", "ENT_GAOYANG"],
      "factual_summary": "一整天高阳与青灵零交流；晚自习后青灵在无监控小巷取出黑色卫衣、鸭舌帽与口罩让二人换装，拆开第一张纸条——去青扬大桥东桥头用【金属】能力找个东西。"
    },
    {
      "scene_id": "SC_0011",
      "title": "青扬大桥东桥头取铁盒",
      "source_chapters": [9],
      "narrative_time": {
        "expression": "其后夜里，青扬大桥东桥头桥底",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": true,
      "tick_range": [18, 18],
      "primary_location_id": "LOC_QINGYANG_BRIDGE_EAST",
      "participant_ids": ["ENT_QINGLING", "ENT_GAOYANG"],
      "factual_summary": "青灵以【金属】从江中拉起被胶带封死的长方形铁盒（高阳从身后抱住增援约一米，铁盒超感知20米/控制10米10公斤上限）；盒内是拆卸状态的M82A1狙击枪（系统观测：12.7毫米、" +
        "弹匣10发、有效射程1800米、重14kg）。"
    },
    {
      "scene_id": "SC_0012",
      "title": "粉红酒店三纸条与狙杀意外",
      "source_chapters": [9, 10],
      "narrative_time": {
        "expression": "步行一小时后至次日清晨6点，粉红酒店501",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "spatially_unified": true,
      "temporally_continuous": false,
      "tick_range": [19, 20],
      "primary_location_id": "LOC_PINK_HOTEL",
      "participant_ids": ["ENT_QINGLING", "ENT_GAOYANG", "ENT_WANGZIKAI"],
      "factual_summary": "第二张纸条命二人去粉红酒店五楼朝南房、六点再开第三张；因漏带身份证，青灵向王子凯取用其身份证开房，王子凯醋意尾随开601房并倒挂绳索窥探；第三张纸条令6点狙杀2号观光台的黄警官妻子，" +
        "青灵开枪瞬间王子凯挡枪中弹。"
    }
  ],
  "entities": [
    {
      "entity_id": "ENT_GAOYANG",
      "canonical_name": "高阳",
      "aliases": ["高阳同学", "阳阳"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [1, 20],
      "viz_base": {
        "shape": "circle",
        "size": 11,
        "canvas_pos": {
          "x": 0.3,
          "y": 0.42
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "骑车回家被精神病男人撞翻，遭抓肩警告“到处都是怪物，别相信任何人”，目睹其被警察击毙。",
          "type_attrs": {
            "身份": "高三学生，18岁",
            "穿越背景": "穿越第十二年（6岁生日夜穿越至此）",
            "觉醒状态": "未觉醒"
          },
          "custom_attrs": {
            "origin_tag": "孤儿院出身，6岁许愿“找到爸爸妈妈”",
            "luck_points": 0
          },
          "viz_state": {
            "color": "#5b8def",
            "status_tag": "普通人"
          }
        },
        {
          "tick": 3,
          "scene_id": "SC_0002",
          "location_id": "LOC_DAWAN_PLAZA",
          "type": "state",
          "change_summary": "赴达万广场与李薇薇约会，心不在焉；青灵在场旁观后离场。",
          "type_attrs": {
            "身份": "高三学生，18岁",
            "觉醒状态": "未觉醒"
          },
          "viz_state": {
            "color": "#5b8def",
            "status_tag": "赴约中"
          }
        },
        {
          "tick": 4,
          "scene_id": "SC_0002",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "深夜送李薇薇回家途中坦白爷爷之死疑点与所见鳞手，被李薇薇鳞触掐颈提起，濒临被捏爆头颅。",
          "type_attrs": {
            "身份": "高三学生，18岁",
            "觉醒状态": "濒临觉醒（系统即将激活）"
          },
          "viz_state": {
            "color": "#d64541",
            "status_tag": "濒死"
          }
        },
        {
          "tick": 5,
          "scene_id": "SC_0002",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "濒死之际以中指勾到金色六角星，系统激活：姓名高阳、18岁、人类、状态觉醒，天赋【幸运】序列199、符文神迹（被动）；疼痛骤减跌坐，目睹青灵刺杀李薇薇后被令站身后并三遍复述证词。",
          "type_attrs": {
            "身份": "高三学生，18岁",
            "觉醒状态": "觉醒（系统激活）"
          },
          "custom_attrs": {
            "luck_points": 3
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "觉醒者"
          }
        },
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "逃回家处理满脸与手臂伤口，研究系统：存活3小时得3幸运点，体力等六大属性均为10、运气0，天赋列表仅序列199可见余皆隐藏。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒（系统初醒）"
          },
          "custom_attrs": {
            "luck_points": 3
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "觉醒者"
          }
        },
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "在茶水间得知人兽1:10000的比例与“只杀觉醒者”规则，意识到朝夕相处的家人朋友99.99%可能是兽，恐惧缠身；黄警官推门后以游戏搪塞。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒"
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "得知真相"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "半夜回家认定爷爷必为兽、余亲不敢深想；凌晨三点系统结算27点共30幸运点，全加运气突破30，六大属性各+6（运气30），隐藏版面因运气不足未解锁。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒（运气30）"
          },
          "custom_attrs": {
            "luck_points": 30
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "加点运气30"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_LIWEIVI",
      "canonical_name": "李薇薇",
      "aliases": ["薇薇"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [3, 5],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.3,
          "y": 0.68
        }
      },
      "state_timeline": [
        {
          "tick": 3,
          "scene_id": "SC_0002",
          "location_id": "LOC_DAWAN_PLAZA",
          "type": "state",
          "change_summary": "淡绿色毛衣在达万广场等候高阳，挥手招呼“高阳这里”，买教辅材料相赠后逛街约会。",
          "type_attrs": {
            "身份": "高阳青梅竹马，初三时奶奶脑溢血过世",
            "觉醒状态": "未显形（兽未暴露）"
          },
          "custom_attrs": {
            "origin_tag": "幼儿园相识，两家同搬离城"
          },
          "viz_state": {
            "color": "#7fb069",
            "status_tag": "青梅竹马"
          }
        },
        {
          "tick": 4,
          "scene_id": "SC_0002",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "深夜马路上突然异变：手臂皮开肉绽、青灰色鳞片化触手钻入高阳口鼻耳道，掐颈提起，微笑称“你是我遇到的第一个觉醒者”，谢谢并称永不忘记。",
          "type_attrs": {
            "身份": "高阳青梅竹马（兽）",
            "觉醒状态": "嗔兽显形"
          },
          "viz_state": {
            "color": "#b23a48",
            "status_tag": "嗔兽显形"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_QINGLING",
      "canonical_name": "青灵",
      "aliases": ["青灵（青翎）"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [3, 20],
      "viz_base": {
        "shape": "circle",
        "size": 11,
        "canvas_pos": {
          "x": 0.62,
          "y": 0.33
        }
      },
      "state_timeline": [
        {
          "tick": 3,
          "scene_id": "SC_0002",
          "location_id": "LOC_DAWAN_PLAZA",
          "type": "state",
          "change_summary": "马尾女孩单手插袋玩手机，以厌恶眼神看高阳；拒绝同游，只对李薇薇露出温柔笑意后离场。",
          "type_attrs": {
            "身份": "短跑特长生，身高1米67",
            "觉醒状态": "已觉醒（未对高阳明言）"
          },
          "custom_attrs": {
            "origin_tag": "李薇薇挚友，全校公认女神"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "在场"
          }
        },
        {
          "tick": 5,
          "scene_id": "SC_0002",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "自李薇薇身后以唐刀一击刺穿其心脏（不沾血），以指划刃收刀入次元空间，喝退高阳并令其三遍复述“我什么都不知道”后翻墙离去。",
          "type_attrs": {
            "身份": "短跑特长生，身高1米67",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "救援者"
          }
        },
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "翻窗入高阳卧室跳上床测试：投怀送抱试探，见高阳有反应后确认其为人类，丢下特效药叮嘱用完处理掉；妹妹冲入时已飘然离去。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "测试者"
          }
        },
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "茶水间摊牌：自陈双重人格（次人格青翎受李薇薇之死刺激），揭示人兽1:10000比例与兽只杀觉醒者的规则；黄警官推门后关门应对。",
          "type_attrs": {
            "身份": "觉醒者（双重人格）",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "摊牌者"
          }
        },
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "在警局对面咖啡馆等候后尾随黄警官，以金属能力折叠公园监控，待高阳喊住目标后俯冲出刀；因目标以枪抵挡而收刀断定“你不是嗔兽”。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "伏击者"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_HUANGQI",
      "canonical_name": "黄琦",
      "aliases": ["黄警官"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [8, 20],
      "viz_base": {
        "shape": "circle",
        "size": 11,
        "canvas_pos": {
          "x": 0.8,
          "y": 0.55
        }
      },
      "state_timeline": [
        {
          "tick": 8,
          "scene_id": "SC_0004",
          "location_id": "LOC_TEACHING_OFFICE",
          "type": "state",
          "change_summary": "穿警服的寸头男人拦住高阳，自称要其“配合警察问话”，单独带往另一办公室。",
          "type_attrs": {
            "身份": "警察，三十几岁",
            "觉醒状态": "未明示（后自认觉醒者）"
          },
          "custom_attrs": {
            "origin_tag": "三天前开枪击毙“精神病人”的警察"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "警察"
          }
        },
        {
          "tick": 11,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "推门撞见二人私谈“兽”，以接水为掩倚桌试探追问，高阳以求生游戏搪塞后含笑离去。",
          "type_attrs": {
            "身份": "警察",
            "觉醒状态": "未明示"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "试探者"
          }
        },
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "断指接好后请二人吃麻辣烫，自陈是觉醒者（天赋【枪神】41）、击毙的“精神病人”是【嗅觉】175的同类，透露天赋共199个数字越小越强。",
          "type_attrs": {
            "身份": "警察、觉醒者",
            "觉醒状态": "觉醒（枪神41）"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "觉醒者自认"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_WANGZIKAI",
      "canonical_name": "王子凯",
      "aliases": ["小凯"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [19, 20],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.46,
          "y": 0.8
        }
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "在酒店外被青灵拦下，误以为高阳与青灵开房而吃醋，被搜走身份证后尾随开601房。",
          "type_attrs": {
            "身份": "高阳死党，已被强制退学",
            "觉醒状态": "未觉醒（当时未揭）"
          },
          "custom_attrs": {
            "origin_tag": "偷发三百字告白短信整蛊高阳（两天前）"
          },
          "viz_state": {
            "color": "#e07a5f",
            "status_tag": "死党"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_PATIENT",
      "canonical_name": "精神病人（觉醒者）",
      "aliases": ["神经病男人"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [1, 1],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.14,
          "y": 0.42
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "穿破烂血渍病号服撞翻高阳，抓肩嘶喊“怪物！到处都是怪物！快跑！别相信任何人”，随即被子弹贯穿太阳穴击毙。",
          "type_attrs": {
            "身份": "觉醒者（黄警官后揭）",
            "觉醒状态": "暴露后被击毙"
          },
          "custom_attrs": {
            "origin_tag": "天赋【嗅觉】序列175，能分辨兽气味，终至精神崩溃"
          },
          "viz_state": {
            "color": "#b23a48",
            "status_tag": "已击毙"
          },
          "optional_layers": {
            "generic.epistemic": {
              "说明": "其真实身份与天赋在第7章由黄警官揭晓，图谱 tick1 仅呈现原文当场可见的疯癫男人形象。"
            }
          }
        }
      ]
    },
    {
      "entity_id": "LOC_NIGHT_ROAD",
      "canonical_name": "夜路（巷口）",
      "aliases": ["夜路"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [1, 1],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.14,
          "y": 0.6
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "晚自习后高阳骑车的夜路巷口，路灯昏黄，事故后血泊蔓延。",
          "type_attrs": {
            "区域": "山青区",
            "时段": "18岁生日当晚"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_DAWAN_PLAZA",
      "canonical_name": "达万广场",
      "aliases": ["达万商城"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [3, 5],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.3,
          "y": 0.5
        }
      },
      "state_timeline": [
        {
          "tick": 3,
          "scene_id": "SC_0002",
          "location_id": "LOC_DAWAN_PLAZA",
          "type": "state",
          "change_summary": "山青区达万广场，下午2点李薇薇在此等候，青灵在书店买教辅后离开。",
          "type_attrs": {
            "区域": "山青区",
            "时段": "周末下午2点"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_FUNERAL_TEAROOM",
      "canonical_name": "殡仪馆茶水间",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [10, 11],
      "viz_base": {
        "shape": "round_rect",
        "size": 13,
        "canvas_pos": {
          "x": 0.68,
          "y": 0.48
        }
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "灵堂侧面的茶水间，高阳独自倒水时青灵也在；青灵关门摊牌，黄警官随后推门而入问“兽是什么”。",
          "type_attrs": {
            "区域": "山青区殡仪馆",
            "时段": "傍晚7点遗体告别会"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_GAOYANG_BEDROOM",
      "canonical_name": "高阳卧室",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [6, 6],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.3,
          "y": 0.18
        }
      },
      "state_timeline": [
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "高阳家中卧室：他在此处理伤口、触碰六角星研究系统，青灵翻窗入室在此测试其身份。妹妹亦在此打断。",
          "type_attrs": {
            "区域": "高阳家中",
            "时段": "夜袭后同一深夜"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_CLASSROOM",
      "canonical_name": "教室",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [7, 8],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.48,
          "y": 0.5
        }
      },
      "state_timeline": [
        {
          "tick": 7,
          "scene_id": "SC_0004",
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "次日教室：李薇薇座位空着，班主任宣布其遇害；青灵在此当众质问高阳，走廊里又揪领指控。",
          "type_attrs": {
            "区域": "山青区学校",
            "时段": "次日上午早自习后"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_TEACHING_OFFICE",
      "canonical_name": "教导处",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [9, 9],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.8,
          "y": 0.34
        }
      },
      "state_timeline": [
        {
          "tick": 9,
          "scene_id": "SC_0005",
          "location_id": "LOC_TEACHING_OFFICE",
          "type": "state",
          "change_summary": "上午9点教导处：黄警官在此单独向高阳做笔录问询，核对关系、行踪与监控损坏。",
          "type_attrs": {
            "区域": "山青区学校教导处",
            "时段": "上午9点"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_PARK",
      "canonical_name": "街心公园",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [12, 13],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.74,
          "y": 0.68
        }
      },
      "state_timeline": [
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "深夜街心公园腹地：灌木丛茂密、无游客，高阳在此喊住黄警官，青灵在此出刀伏击。",
          "type_attrs": {
            "区域": "山青区街心公园",
            "时段": "深夜10点后"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_MALATANG_STALL",
      "canonical_name": "麻辣烫夜宵摊",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [14, 15],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.8,
          "y": 0.78
        }
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "三医院附近的麻辣烫夜宵摊：黄警官请二人吃夜宵，在此坦陈嗅觉觉醒者往事并写下三张纸条。",
          "type_attrs": {
            "区域": "三医院附近小巷口",
            "时段": "凌晨2点"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_GAOYANG_HOME",
      "canonical_name": "高阳家中",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [16, 16],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.22,
          "y": 0.3
        }
      },
      "state_timeline": [
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "高阳家中：半夜回家后他认定爷爷必为兽；凌晨三点在浴缸进入系统，用30个幸运点全加运气。",
          "type_attrs": {
            "区域": "高阳家",
            "时段": "半夜至次日白天"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_ALLEY",
      "canonical_name": "无摄像头小巷",
      "aliases": [],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [17, 17],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.52,
          "y": 0.62
        }
      },
      "state_timeline": [
        {
          "tick": 17,
          "scene_id": "SC_0010",
          "location_id": "LOC_ALLEY",
          "type": "state",
          "change_summary": "学校附近没有摄像头的小巷：晚自习后青灵在此让二人换上黑色卫衣与鸭舌帽，拆第一张纸条。",
          "type_attrs": {
            "区域": "学校附近",
            "时段": "下晚自习后"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_PINK_HOTEL",
      "canonical_name": "粉红酒店501房",
      "aliases": ["粉红酒店"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [19, 20],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.9,
          "y": 0.66
        }
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "粉红酒店五楼朝南的镜花水月房（501）：青灵在此组装狙击枪、等候6点狙杀，意外挡枪发生于此窗外。",
          "type_attrs": {
            "区域": "粉红酒店五楼",
            "时段": "当晚至次日清晨6点"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_QINGYANG_BRIDGE_EAST",
      "canonical_name": "青扬大桥东桥头",
      "aliases": ["东桥头"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [18, 18],
      "viz_base": {
        "shape": "round_rect",
        "size": 13,
        "canvas_pos": {
          "x": 0.9,
          "y": 0.48
        }
      },
      "state_timeline": [
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "type": "state",
          "change_summary": "连接河东山青区与河西飞扬区的青扬大桥东桥头桥底，江面之下藏有铁盒，深夜货车轰隆而过。",
          "type_attrs": {
            "区域": "离江青扬大桥",
            "时段": "深夜"
          }
        }
      ]
    },
    {
      "entity_id": "RULE_BEAST_AWARENESS",
      "canonical_name": "兽只杀觉醒者规则",
      "aliases": ["别相信任何人"],
      "entity_type": "faction_or_rule",
      "layer": "factual",
      "lifespan_ticks": [10, 20],
      "viz_base": {
        "shape": "hexagon",
        "size": 12,
        "canvas_pos": {
          "x": 0.5,
          "y": 0.16
        }
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "青灵揭示：兽不会伤害未觉醒的人类，它们只杀觉醒者；身边的家人朋友99.99%恐怕都是兽。",
          "type_attrs": {
            "规则": "兽只杀觉醒者",
            "比例": "人兽比约1:10000（万分之一）"
          },
          "viz_state": {
            "color": "#8a3324",
            "status_tag": "核心规则"
          }
        }
      ]
    },
    {
      "entity_id": "RULE_TALENT_SEQUENCE",
      "canonical_name": "天赋序列199规则",
      "aliases": ["序列号199"],
      "entity_type": "faction_or_rule",
      "layer": "factual",
      "lifespan_ticks": [14, 20],
      "viz_base": {
        "shape": "hexagon",
        "size": 12,
        "canvas_pos": {
          "x": 0.5,
          "y": 0.84
        }
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "黄警官透露天赋共199个序列号、数字越小越强；高阳的【幸运】恰为199垫底，青灵的【金属】20与【刀神】32皆列前茅。",
          "type_attrs": {
            "规则": "共199个天赋，数字越小越强",
            "关联": "高阳天赋【幸运】序列199"
          },
          "viz_state": {
            "color": "#37505c",
            "status_tag": "世界规则"
          }
        }
      ]
    }
  ],
  "edges": [
    {
      "edge_id": "EDGE_SPATIAL_001",
      "source_id": "LOC_DAWAN_PLAZA",
      "target_id": "LOC_FUNERAL_TEAROOM",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.5,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "relation_type": "同城动线",
          "direction": "undirected",
          "factual_detail": "高阳与青灵从学校出发赴殡仪馆参加李薇薇遗体告别会，茶水间贴着灵堂。",
          "spatial_relation": {
            "relative_direction": "灵堂侧面，近邻",
            "distance_tier": "同区步行可达（均在山青区）",
            "connectivity": "经学校前往殡仪馆的动线"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_002",
      "source_id": "LOC_FUNERAL_TEAROOM",
      "target_id": "LOC_QINGYANG_BRIDGE_EAST",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.5,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "relation_type": "跨江取物动线",
          "direction": "undirected",
          "factual_detail": "青灵与高阳换装后前往青扬大桥东桥头桥底，以金属能力从江面拉起铁盒。",
          "spatial_relation": {
            "relative_direction": "茶水间（山青区）至大桥东桥头，跨江",
            "distance_tier": "同城跨区（河东山青区至河西飞扬区之间）",
            "connectivity": "经青扬大桥连接河东与河西"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_003",
      "source_id": "LOC_QINGYANG_BRIDGE_EAST",
      "target_id": "ENT_QINGLING",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.2,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "relation_type": "金属感知覆盖",
          "direction": "undirected",
          "factual_detail": "青灵在东桥头以环抱姿势将金属控制距离再拉近约一米，从江水下捞起超限重的铁盒。",
          "spatial_relation": {
            "relative_direction": "桥底河堤至江面之下",
            "distance_tier": "感知20米/控制10米，铁盒超标靠高阳环抱增援",
            "connectivity": "金属能力与桥下江面的空间作用"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_001",
      "source_id": "ENT_LIWEIVI",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#b23a48",
        "width": 2,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 4,
          "scene_id": "SC_0002",
          "relation_type": "袭击",
          "direction": "LIWEIVI->GAOYANG",
          "factual_detail": "李薇薇手臂鳞片化触手钻入高阳口鼻耳道并掐颈提起，令其头颅承受挤压，自称“你是我遇到的第一个觉醒者”。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_002",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_LIWEIVI",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d3c98",
        "width": 2,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 5,
          "scene_id": "SC_0002",
          "relation_type": "刺杀救援",
          "direction": "QINGLING->LIWEIVI",
          "factual_detail": "青灵自李薇薇身后以唐刀刺穿其心脏（刀身不沾血），并以指划刃将唐刀折叠收入次元空间，喝退高阳站到身后。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_003",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d3c98",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "relation_type": "身份测试",
          "direction": "QINGLING->GAOYANG",
          "factual_detail": "卧室夜访：青灵跳上床压制高阳投怀送抱设试，见高阳有生理反应后确认其为人类（兽只会瞬间模仿），留下特效药叮嘱处理掉。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_004",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d3c98",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 8,
          "scene_id": "SC_0004",
          "relation_type": "演戏指控",
          "direction": "QINGLING->GAOYANG",
          "factual_detail": "走廊里青灵揪住高阳衣领，认真演作指控其杀害李薇薇、会让警察严查；高阳由此意识到她在自保卖队友。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_005",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d3c98",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "relation_type": "摊牌告知",
          "direction": "QINGLING->GAOYANG",
          "factual_detail": "茶水间内青灵坦白双重人格、人兽万分之一比例与“只杀觉醒者”规则，并以指尖飞出的刀片抵住高阳脖子自证。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_006",
      "source_id": "ENT_HUANGQI",
      "target_id": "ENT_QINGLING",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#c0392b",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 11,
          "scene_id": "SC_0006",
          "relation_type": "试探盘问",
          "direction": "HUANGQI->QINGLING",
          "factual_detail": "黄警官倚在饮水机旁追问二人刚在聊什么“兽、规则”，高阳以求生游戏搪塞；青灵判断其若为嗔兽必想独食。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_007",
      "source_id": "RULE_BEAST_AWARENESS",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#8a3324",
        "width": 1.5,
        "dash": "2 3"
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "relation_type": "规则揭示",
          "direction": "RULE->GAOYANG",
          "factual_detail": "青灵揭示万分之一的人兽比例与“兽只杀觉醒者”的规则，高阳意识到家人朋友99.99%可能是兽，恐惧缠身。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_008",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_HUANGQI",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d3c98",
        "width": 2,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "relation_type": "跟踪伏击",
          "direction": "QINGLING->HUANGQI",
          "factual_detail": "青灵与高阳在咖啡馆等候、保持五十米尾随黄警官至公园腹地，青灵以金属能力折叠监控，高阳出面喊住黄警官，青灵俯冲出刀。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_009",
      "source_id": "ENT_HUANGQI",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#c0392b",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "relation_type": "坦白告知",
          "direction": "HUANGQI->GAOYANG",
          "factual_detail": "麻辣烫摊上黄警官坦言三天前被他击毙的“精神病人”也是觉醒者（天赋嗅觉175，因闻到自己身边皆是兽而崩溃），向高阳致歉并解释当时的不得不为。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_010",
      "source_id": "ENT_HUANGQI",
      "target_id": "ENT_QINGLING",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#c0392b",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "relation_type": "情报披露",
          "direction": "HUANGQI->QINGLING",
          "factual_detail": "黄警官指出青灵的天赋应为【金属】序列20并拥有【刀神】32，称其很强；并透露天赋共199个、数字越小越强，自己是【枪神】41。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_011",
      "source_id": "ENT_HUANGQI",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#c0392b",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 15,
          "scene_id": "SC_0008",
          "relation_type": "条件委托",
          "direction": "HUANGQI->GAOYANG",
          "factual_detail": "黄警官以50位之后序列表与免费回答一个问题为条件，请二人替他办件事，写下三张纸条约明晚拆第一张、完成一件再拆下一张。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_012",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d3c98",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "relation_type": "协作取物",
          "direction": "QINGLING->GAOYANG",
          "factual_detail": "青灵在东桥头以金属能力拉江中铁盒，令高阳从身后环抱（泰坦尼克号姿势）增援拉力，合力将超标铁盒拔出水面。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_013",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_WANGZIKAI",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d3c98",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "relation_type": "借证开房",
          "direction": "QINGLING->WANGZIKAI",
          "factual_detail": "粉红酒店登记缺身份证，青灵当街拦住王子凯直接搜身取走其身份证，拉高阳登记入住。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_014",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_HUANGQI",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#c0392b",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "relation_type": "狙杀委托执行",
          "direction": "QINGLING->HUANGQI",
          "factual_detail": "第三张纸条命6点在2号观景台杀黄警官身边的女人；青灵从501窗架狙开枪，欲杀目标正是黄警官妻子，枪口瞬间被倒挂的王子凯挡住。"
        }
      ]
    }
  ]
};
