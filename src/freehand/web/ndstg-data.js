// NDSTG v4.0 demo project deconstructed from the real text of 《异兽迷城》 chapters 1-10
// (穿越 / 觉醒者 / 系统出现 / 囚徒困境 / 身份暴露 / 灭口 / 灭口2 / 第一张纸条 / 第二张纸条 /
// 第三张纸条). Facts trace to chapter:line anchors inline; hedged inferences stay hedged
// (family beast-identity, Huang wife identity, Qingling dominance timing). canvas_pos / viz
// colors are deterministically derived from the extracted facts. Demo data shipped with the
// repo — it is not session data and the panel labels it as such.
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_PATIENT",
          "LOC_NIGHT_ROAD",
          "ITEM_PISTOL",
          "ENT_FAMILY_DAD",
          "ENT_FAMILY_MOM",
          "LOC_GAOYANG_HOME",
          "ENT_FAMILY_GRANDPA",
          "ENT_FAMILY_GRANDMA",
          "ENT_SISTER"
        ],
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
      "changed_entities": ["ENT_GAOYANG", "ENT_FAMILY_GRANDPA", "ENT_FAMILY_GRANDMA", "ENT_SISTER", "ITEM_PHONE"],
      "changed_edges": ["EDGE_KIN_GRANDPA", "EDGE_KIN_GRANDMA"],
      "summary": "安眠药入睡做梦：梦回幼年夏夜（第1章作四岁、第2章转述作五岁，两说并存），隔门缝似看见爷爷房间里不似人类的粗大手臂—" +
        "—鳞片细节为高阳第2章向李薇薇的转述，非第1章梦境原文；翌日爷爷“离世”、遗体疑似残缺（原文仅“仿佛有一只手是残缺的”" +
        "），无人能见最后一面。"
    },
    {
      "tick": 3,
      "scene_id": "SC_0002",
      "narrative_time": {
        "expression": "两天后，下午2点，达万广场",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG", "ENT_LIWEIWEI", "ENT_QINGLING", "LOC_DAWAN_PLAZA", "ITEM_PHONE"],
      "changed_edges": [],
      "summary": "高阳赴约与李薇薇约会，青灵在旁等候后离开。"
    },
    {
      "tick": 4,
      "scene_id": "SC_0002",
      "narrative_time": {
        "expression": "深夜，送李薇薇回家的路上",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG", "ENT_LIWEIWEI"],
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_LIWEIWEI",
          "ENT_QINGLING",
          "LOC_DAWAN_PLAZA",
          "ITEM_TANGDAO",
          "RULE_LUCK_SYSTEM"
        ],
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_QINGLING",
          "LOC_GAOYANG_BEDROOM",
          "ENT_SISTER",
          "ITEM_DAGGER",
          "ITEM_DRUG",
          "RULE_LUCK_SYSTEM",
          "RULE_DISCRIMINATION",
          "ITEM_PHONE"
        ],
      "changed_edges": ["EDGE_INT_003", "EDGE_KIN_SISTER"],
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
      "changed_entities": ["ENT_QINGLING", "LOC_CLASSROOM", "ENT_TEACHER", "ITEM_DRUG"],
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
      "changed_entities": ["ENT_GAOYANG", "ENT_HUANGQI", "ENT_QINGLING", "LOC_CLASSROOM"],
      "changed_edges": ["EDGE_INT_004"],
      "summary": "走廊里青灵揪住高阳衣领指控其杀人；黄警官（三天前深夜开枪击毙“精神病人”、把高阳“救”下的警察，第4章点名黄琦）拦下高阳，以“配合警察问话”为由将其带往另一办公室——囚徒困境。"
    },
    {
      "tick": 9,
      "scene_id": "SC_0005",
      "narrative_time": {
        "expression": "同日上午9点，教导处",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG", "ENT_HUANGQI", "LOC_TEACHING_OFFICE", "ITEM_PHONE"],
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_HUANGQI",
          "ENT_QINGLING",
          "LOC_FUNERAL_TEAROOM",
          "RULE_BEAST_AWARENESS",
          "LOC_HALL",
          "ENT_TEACHER",
          "ENT_LI_PARENTS"
        ],
      "changed_edges": [

          "EDGE_INT_005",
          "EDGE_INT_007",
          "EDGE_SPATIAL_001",
          "EDGE_SPATIAL_003",
          "EDGE_INT_TEACHER_LIPARENTS"
        ],
      "summary": "遗体告别会上青灵在茶水间摊牌双重人格（次人格青翎）、人兽比例为1:10000（10000个兽中才有1个人，接触者99.99%为兽）" +
        "与只杀觉醒者的规则；黄警官突然推门而入，问“你们说的兽，是什么？”。"
    },
    {
      "tick": 11,
      "scene_id": "SC_0006",
      "narrative_time": {
        "expression": "同一时间，茶水间内",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI", "ENT_QINGLING", "LOC_FUNERAL_TEAROOM", "RULE_CHI_BEAST", "ENT_LI_PARENTS"],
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_HUANGQI",
          "ENT_QINGLING",
          "LOC_PARK",
          "LOC_CAFE",
          "LOC_POLICE_GATE",
          "ITEM_DAGGER"
        ],
      "changed_edges": ["EDGE_INT_008", "EDGE_SPATIAL_006", "EDGE_SPATIAL_007"],
      "summary": "青灵与高阳跟踪黄警官至街心公园，高阳出灌木丛喊住黄警官吸引注意，青灵以金属控制令监控失效（第6章：两秒后轻轻一握拳，" +
        "监控红点消失）并俯冲出刀。 咖啡馆靠窗卡座蹲守、警局门口前胎被匕首远程扎坏（第6章:69-75,113）。"
    },
    {
      "tick": 13,
      "scene_id": "SC_0007",
      "narrative_time": {
        "expression": "同一深夜，公园腹地",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI", "ENT_QINGLING", "LOC_PARK", "ITEM_TANGDAO", "ITEM_PISTOL"],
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_HUANGQI",
          "ENT_QINGLING",
          "LOC_MALATANG_STALL",
          "RULE_TALENT_SEQUENCE",
          "LOC_HOSPITAL",
          "ENT_LIUDAYE",
          "RULE_CHI_BEAST"
        ],
      "changed_edges": [

          "EDGE_INT_009",
          "EDGE_INT_010",
          "EDGE_INT_PATIENT_HUANG",
          "EDGE_INT_LIUDAYE_HUANG",
          "EDGE_SPATIAL_005"
        ],
      "summary": "黄警官手指接好后请二人吃麻辣烫，坦陈击毙的“精神病人”亦是觉醒者（天赋【嗅觉】序列175，因能分辨兽气味而精神崩溃）；自陈天赋【枪神】序列41，透露天赋共199个、数字越小越强。"
    },
    {
      "tick": 15,
      "scene_id": "SC_0008",
      "narrative_time": {
        "expression": "同一凌晨，麻辣烫摊旁",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_HUANGQI", "LOC_MALATANG_STALL", "ITEM_PAPERSLIPS"],
      "changed_edges": ["EDGE_INT_011"],
      "summary": "黄警官以50位之后序列表与两个问题为条件（他先出一个问题，青灵接过纸条时改口“事成之后，我要问两个问题”），请二人替他办件事；" +
        "写下三张纸条，约定明天下晚自习后拆第一张，完成一件事再拆第二张，务必遵守。"
    },
    {
      "tick": 16,
      "scene_id": "SC_0009",
      "narrative_time": {
        "expression": "半夜至次日白天，高阳家中与学校",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": [

          "ENT_GAOYANG",
          "LOC_GAOYANG_HOME",
          "ENT_FAMILY_GRANDPA",
          "ENT_FAMILY_GRANDMA",
          "ENT_FAMILY_DAD",
          "ENT_FAMILY_MOM",
          "ENT_SISTER",
          "RULE_LUCK_SYSTEM",
          "RULE_TALENT_SEQUENCE"
        ],
      "changed_edges": ["EDGE_KIN_DAD", "EDGE_KIN_MOM"],
      "summary": "高阳推测家人疑似兽（推测爷爷必为兽，其余不敢想）；系统结算新得27个幸运点共30个，眼下面板先浮动至12/12/11/11/10/10，" +
        "再全加运气突破30使六项各+6（运气30），隐藏版面因运气不够未解锁。"
    },
    {
      "tick": 17,
      "scene_id": "SC_0010",
      "narrative_time": {
        "expression": "下晚自习后，学校附近无摄像头小巷",
        "time_relation": "present",
        "time_flow": "normal"
      },
      "changed_entities": ["ENT_GAOYANG", "ENT_QINGLING", "LOC_ALLEY", "ITEM_PAPERSLIPS"],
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_QINGLING",
          "LOC_QINGYANG_BRIDGE_EAST",
          "ITEM_IRONBOX",
          "ITEM_SNIPER",
          "ITEM_PAPERSLIPS"
        ],
      "changed_edges": ["EDGE_INT_012", "EDGE_SPATIAL_002"],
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
      "changed_entities": [

          "ENT_QINGLING",
          "ENT_WANGZIKAI",
          "LOC_PINK_HOTEL",
          "LOC_ROOM601",
          "ENT_FATCLERK",
          "ITEM_IRONBOX",
          "ITEM_SNIPER",
          "ITEM_PHONE",
          "ITEM_WANG_ID"
        ],
      "changed_edges": ["EDGE_INT_013", "EDGE_INT_FATCLERK_QINGLING", "EDGE_INT_WANG_CALL", "EDGE_SPATIAL_004"],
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
      "changed_entities": [

          "ENT_GAOYANG",
          "ENT_QINGLING",
          "ENT_WANGZIKAI",
          "LOC_PINK_HOTEL",
          "RULE_BEAST_AWARENESS",
          "RULE_TALENT_SEQUENCE",
          "LOC_LOOKOUT",
          "ENT_COUSIN",
          "ITEM_SNIPER",
          "ITEM_PAPERSLIPS",
          "RULE_DISCRIMINATION",
          "ENT_LOOKOUT_WOMAN"
        ],
      "changed_edges": ["EDGE_INT_014", "EDGE_INT_QINGLING_COUSIN", "EDGE_SPATIAL_008"],
      "summary": "第三张纸条令青灵在6点杀黄警官身边的女人（对准头部或心脏）；2号观光台（沿江风光带）目标女人经二人推测为黄警官妻子，" +
        "青灵架狙开枪瞬间一个黑影从天而降挡住枪口，子弹打中人影——是王子凯（第10章至此收束，绳索倒挂细节见第11章，不在本次解构范围）" +
        "。"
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
      "tick_range": [3, 5],
      "scene_ids": ["SC_0002"]
    },
    {
      "chapter_id": "CH_0003",
      "title": "系统出现",
      "source_chapter": 3,
      "tick_range": [3, 6],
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
      "tick_range": [12, 13],
      "scene_ids": ["SC_0007"]
    },
    {
      "chapter_id": "CH_0007",
      "title": "灭口2",
      "source_chapter": 7,
      "tick_range": [12, 15],
      "scene_ids": ["SC_0007", "SC_0008"]
    },
    {
      "chapter_id": "CH_0008",
      "title": "第一张纸条",
      "source_chapter": 8,
      "tick_range": [14, 17],
      "scene_ids": ["SC_0008", "SC_0009", "SC_0010"]
    },
    {
      "chapter_id": "CH_0009",
      "title": "第二张纸条",
      "source_chapter": 9,
      "tick_range": [18, 20],
      "scene_ids": ["SC_0011", "SC_0012"]
    },
    {
      "chapter_id": "CH_0010",
      "title": "第三张纸条",
      "source_chapter": 10,
      "tick_range": [19, 20],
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
      "spatially_unified": false,
      "temporally_continuous": false,
      "tick_range": [1, 2],
      "primary_location_id": "LOC_NIGHT_ROAD",
      "participant_ids": [

          "ENT_GAOYANG",
          "ENT_FAMILY_GRANDPA",
          "ENT_FAMILY_GRANDMA",
          "ENT_FAMILY_DAD",
          "ENT_FAMILY_MOM",
          "ENT_SISTER"
        ],
      "factual_summary": "高阳骑车回家被穿病号服的“精神病人”撞翻，对方抓肩喊“怪物！到处都是怪物！快跑！别相信任何人”，随即被警察一枪击毙；" +
        "当晚安眠药做梦回四岁夏夜，隔门缝看见爷爷房内粗大鳞手的怪物，翌日爷爷“离世”、遗体仿佛有一只手残缺（ch1:111 仿佛，" +
        "高阳疑问式回顾）。 原生家庭五口（爷爷奶奶爸妈妹妹）于穿越清晨饭桌首现（第1章:9-31）；梦境段地点记LOC_GAOYANG_HOME。" +
        "新闻两名护士为标题所指无名受害者，不建实体（第1章:71）。"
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
      "participant_ids": ["ENT_GAOYANG", "ENT_LIWEIWEI", "ENT_QINGLING"],
      "factual_summary": "高阳赴达万广场与李薇薇约会（青灵在场后离开）；深夜送李薇薇回家途中，高阳坦白爷爷之死的疑点与所见鳞片手臂，李薇薇当场异变：" +
        "手臂鳞片化触手钻入高阳口鼻耳道，掐颈提起，自称“你是我遇到的第一个觉醒者”。 约会前情：两天前王子凯偷手机冒充高阳发三百字告白整蛊，" +
        "李薇薇回“我答应你”后约见（第2章:7-31,135）。夜路段location记LOC_NIGHT_ROAD（与T4/T5状态一致）" +
        "，广场段记LOC_DAWAN_PLAZA，spatially_unified=false。"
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
      "participant_ids": ["ENT_GAOYANG", "ENT_QINGLING", "ENT_SISTER"],
      "factual_summary": "高阳逃回家处理伤口、研究系统：存活3小时得3幸运点，六大属性10、运气0，天赋列表仅序列199可见；青灵翻窗入室压床测试，" +
        "以“兽没有真正的生殖系统”确认高阳是人，留下特效药后悄然离去；妹妹闯入打断。"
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
      "factual_summary": "青灵早自习后当众质问高阳、演足悲痛；班主任宣布李薇薇昨夜遇害（初步定性抢劫犯，胸口被刺当场死亡）；警察到校问话，青灵在走廊揪住高阳指控其杀人；" +
        "黄警官现身，以“配合警察”为由将高阳带往另一办公室。"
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
      "spatially_unified": false,
      "temporally_continuous": true,
      "tick_range": [10, 11],
      "primary_location_id": "LOC_FUNERAL_TEAROOM",
      "participant_ids": ["ENT_GAOYANG", "ENT_QINGLING", "ENT_HUANGQI", "ENT_TEACHER", "ENT_LI_PARENTS"],
      "factual_summary": "遗体告别会后，青灵在茶水间坦白双重人格（次人格青翎）、人兽比例为1:10000（10000个兽中才有1个人）、兽只杀觉醒者的规则，" +
        "并以刀片抵喉自证；话音未落黄警官推门问“你们说的兽，是什么？”，高阳以游戏搪塞，黄警官接水试探后含笑离去，青灵提议先灭口。" +
        " 场景分记灵堂（LOC_HALL）与茶水间（LOC_FUNERAL_TEAROOM）两地点，spatially_unified=false；" +
        "李薇薇父母黑西装礼服站棺旁鞠躬（ENT_LI_PARENTS，hedged 建模）。"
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
      "factual_summary": "青灵与高阳跟踪黄警官（前胎已被匕首扎坏），以咖啡馆靠窗卡座等候后保持五十米尾随至公园；青灵以金属能力折叠监控，高阳出灌木丛喊住黄警官，" +
        "青灵俯冲出刀——黄警官以枪抵挡而非双臂，青灵据此判断其非嗔兽，收刀致谢未杀。"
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
      "spatially_unified": false,
      "temporally_continuous": true,
      "tick_range": [14, 15],
      "primary_location_id": "LOC_MALATANG_STALL",
      "participant_ids": ["ENT_HUANGQI", "ENT_GAOYANG", "ENT_QINGLING"],
      "factual_summary": "黄警官手指接好后请二人吃麻辣烫，坦言被他击毙的“精神病人”是天赋【嗅觉】序列175的觉醒者；自陈【枪神】41，指出青灵兼具【金属】20与【刀神】32，" +
        "序列表共199个、数字越小越强；随即以50位之后序列表与一个问题为价，写下三张纸条并约明晚拆第一张。"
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
      "participant_ids": ["ENT_GAOYANG", "ENT_FAMILY_DAD", "ENT_FAMILY_MOM", "ENT_SISTER"],
      "factual_summary": "高阳半夜回家后推测爷爷必为兽（高阳推测）、其余家人“不敢想”（推测层）；次日清晨饭桌爸妈对王子凯交往的态度分歧（第8章:171-185，" +
        "家人状态点补于此场景tick16）；凌晨三点泡澡进入系统，结算27个幸运点共30个，面板先浮动至12/12/11/11/10/10，" +
        "再全加运气突破30使六项各+6（运气30；精神浮动10+6≠17 原文自相不一致照录），隐藏版面因运气不够未解锁。"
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
      "factual_summary": "青灵以【金属】从江中拉起被胶带封死的长方形铁盒（高阳从身后抱住增援约一米，铁盒超感知20米/控制10米10公斤上限）" +
        "；盒内是拆卸状态的M82A1狙击枪（系统观测：12.7毫米、弹匣10发、有效射程1800米、重14kg）。"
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
      "spatially_unified": false,
      "temporally_continuous": false,
      "tick_range": [19, 20],
      "primary_location_id": "LOC_PINK_HOTEL",
      "participant_ids": ["ENT_QINGLING", "ENT_GAOYANG", "ENT_WANGZIKAI", "ENT_FATCLERK", "ENT_LOOKOUT_WOMAN"],
      "factual_summary": "第二张纸条命二人去粉红酒店五楼朝南房、六点再开第三张；因漏带身份证，青灵向王子凯取用其身份证开房，王子凯尾随开601房（" +
        "601楼层原文未叙）；第三张纸条令6点狙杀2号观光台的女人（二人推测为黄警官妻子，未确证，见ENT_LOOKOUT_WOMAN）" +
        "，青灵开枪瞬间一个黑影从天而降挡住枪口，子弹打中人影——王子凯。 本场景分记501房（LOC_PINK_HOTEL）" +
        "与601房（LOC_ROOM601）、2号观光台（LOC_LOOKOUT）三地点，spatially_unified=false；" +
        "青灵在501制造痕迹：洗澡、撕开安全套用卫生纸包好放进书包带走，目的“一切痕迹都要符合行为逻辑，不能引起任何兽的怀疑”" +
        "（第10章:51-61），痕迹细节记于本场景与T19青灵状态，不另立道具实体。"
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
          "change_summary": "骑车回家被精神病男人撞翻，遭抓肩警告“到处都是怪物，别相信任何人”，目睹其被警察击毙；次日新闻标题称其“杀死两名护士夜逃”" +
            "（第1章:71，两名护士为无名受害者不建实体，理由见台账）。原生家庭：温馨五口之家（奶奶爸妈妹妹），6岁孤儿院穿越附此家。",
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
          "tick": 2,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "当晚服安眠药入睡做梦：梦回幼年夏夜，隔门缝似见爷爷房内不似人类的粗大手臂——此为梦中印象，鳞片细节见第2章向李薇薇的转述。",
          "type_attrs": {
            "身份": "高三学生，18岁",
            "觉醒状态": "未觉醒"
          },
          "viz_state": {
            "color": "#5b8def",
            "status_tag": "做噩梦"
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
          "tick": 8,
          "scene_id": "SC_0004",
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "在教室走廊被青灵揪住衣领指控杀人，黄警官拍肩以配合警察问话为由将其带往另一办公室。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒"
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "被带往问话"
          }
        },
        {
          "tick": 9,
          "scene_id": "SC_0005",
          "location_id": "LOC_TEACHING_OFFICE",
          "type": "state",
          "change_summary": "在教导处坐下接受黄警官单独笔录，答与李薇薇是青梅竹马、昨天下午一直在一起、快十一点分开，并称最后一段路监控可证。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒"
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "笔录问询"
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
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "随青灵打车跟踪黄警官至街心公园，潜入灌木丛后听青灵指挥走出喊住他分散注意。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒"
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "喊住目标"
          }
        },
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "吃麻辣烫间接受黄警官坦白：得知被击毙的“精神病人”也是觉醒者、天赋共199个，一度误认青灵天赋已无可比。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒"
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "听坦白"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "半夜回家后推测爷爷必为兽（高阳推测，非定论）、余亲不敢深想；凌晨三点泡澡进入系统：结算新得27个幸运点、账面共30个。" +
            "面板先反映身体机能自然浮动（体力12、耐力12、力量11、敏捷11、精神10、魅力10），再用30个幸运点全加运气—" +
            "—运气突破30触发“所有属性值获得6点永久加成”（六项各+6，运气30），随后隐藏版面因运气不够未能解锁。此为两次面板读数，" +
            "不是一次加满。第8章:41-45 高阳推测爷爷必为兽。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒（运气30，六项各+6）",
            "隐藏版面": "已触发但运气不够，未解锁（第8章）"
          },
          "custom_attrs": {
            "luck_points": 30
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "加点运气30"
          }
        },
        {
          "tick": 17,
          "scene_id": "SC_0010",
          "location_id": "LOC_ALLEY",
          "type": "state",
          "change_summary": "下晚自习后到学校附近无摄像头小巷，换上青灵取出的黑色卫衣、鸭舌帽与口罩，准备拆第一张纸条出发。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒"
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "换装出发"
          }
        },
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "type": "state",
          "change_summary": "在东桥头从身后环抱青灵往江面方向增援约一米，助其拉起江中铁盒，事后背上青灵递来的背包。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒"
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "环抱增援"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "在501房窗边目睹青灵开枪狙杀、黑影挡枪的瞬间，弧段至此收束（第10章末）。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "觉醒（运气30）"
          },
          "custom_attrs": {
            "luck_points": 30
          },
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "弧段收束"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_LIWEIWEI",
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
          "change_summary": "淡绿色毛衣在达万广场等候高阳，挥手招呼“这里，高阳这里！”，买教辅材料相赠后逛街约会。",
          "type_attrs": {
            "身份": "高阳青梅竹马，初三时奶奶脑溢血过世",
            "觉醒状态": "未显形（兽未暴露）"
          },
          "custom_attrs": {
            "origin_tag": "幼儿园相识，后一起搬来离城（第2章）"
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
        },
        {
          "tick": 5,
          "scene_id": "SC_0002",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "被青灵唐刀自背后刺穿心脏身亡：临死前触手松退缩回手臂，胸膛殷红，仍向高阳伸手“你……是我……的……”。",
          "type_attrs": {
            "身份": "嗔兽（李薇薇本体）",
            "觉醒状态": "死亡"
          },
          "viz_state": {
            "color": "#b23a48",
            "status_tag": "已死亡"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_QINGLING",
      "canonical_name": "青灵",
      "aliases": ["青灵（青翎）", "青翎"],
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
          "change_summary": "翻窗入高阳卧室跳上床测试：投怀送抱试探，见高阳抵抗质疑后确认其为人类（“你要没反应，才杀你”，兽没有真正的生殖系统），丢下特效药叮嘱用完处理掉；妹妹冲入时已飘然离去。",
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
          "tick": 7,
          "scene_id": "SC_0004",
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "早自习后当众高声质问高阳李薇薇下落、电话微信皆不通，演足悲痛后地面甩头离开；班主任宣布李薇薇遇害时激动起立。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "演戏中"
          }
        },
        {
          "tick": 8,
          "scene_id": "SC_0004",
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "走廊里揪住高阳衣领认真指控其杀人、要让警察严查，斥其装傻；实为自保演戏（次人格青翎已于第5章自陈存在，此刻是否青翎主导原文未明示，不先行定论）。",
          "type_attrs": {
            "身份": "觉醒者（双重人格）",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "指控中"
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
          "tick": 11,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "黄警官离去后判断：其若为嗔兽必想独食觉醒者、灵堂百人中不止一只嗔兽才是他未动手的理由，遂提议“我们还有机会，先灭口”。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "决意灭口"
          }
        },
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "在警局对面咖啡馆等候后尾随黄警官，以金属控制令路灯监控失效（第6章：轻轻一握拳，红点消失），待高阳喊住目标后俯冲出刀；因目标以枪抵挡而收刀断定“你不是嗔兽”。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "伏击者"
          }
        },
        {
          "tick": 13,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "俯冲出刀抵住黄警官喉结，因其以枪抵挡（人类才会用坚固外物）断定“你不是嗔兽”，收刀退后两步。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "收刀"
          }
        },
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "被黄警官点出【金属】20与【刀神】32双天赋时面不改色吃鱼丸；追问序列表完整信息，获允后仍冷淡以对。",
          "type_attrs": {
            "身份": "觉醒者（双天赋，见第8章系统确认）",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "身份被点破"
          }
        },
        {
          "tick": 17,
          "scene_id": "SC_0010",
          "location_id": "LOC_ALLEY",
          "type": "state",
          "change_summary": "取出两件黑色卫衣、鸭舌帽与口罩命高阳换装，自己几下褪去制服换好，拆开第一张纸条：去青扬大桥东桥头用【金属】找东西。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "换装拆条"
          }
        },
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "type": "state",
          "change_summary": "在东桥头以【金属】从江中拉起铁盒（感知20米、控制10米/10公斤上限，靠高阳环抱增援），划开胶带取出M82A1，命高阳背上背包。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "取到狙击枪"
          }
        },
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "在粉红酒店前台因无身份证受阻，当街逮住王子凯搜身取走身份证，拉高阳登记入住501“镜花水月”房。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "借证开房"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "清晨6点从501窗边以情趣椅架狙射向2号观光台，扣动扳机瞬间黑影挡枪——子弹打中“王子凯”（第10章至此收束）。",
          "type_attrs": {
            "身份": "觉醒者",
            "觉醒状态": "已觉醒"
          },
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "开枪狙杀"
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
      "lifespan_ticks": [8, 15],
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
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "穿警服的寸头男人拦住高阳，自称要其“配合警察问话”，单独带往另一办公室。",
          "type_attrs": {
            "身份": "穿警服的警察，三十几岁（第4章初见）",
            "觉醒状态": "未明示（后自认觉醒者）"
          },
          "custom_attrs": {
            "origin_tag": "三天前深夜开枪击毙“精神病人”并把高阳带离现场的警察（第4章）"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "警察"
          }
        },
        {
          "tick": 9,
          "scene_id": "SC_0005",
          "location_id": "LOC_TEACHING_OFFICE",
          "type": "state",
          "change_summary": "教导处单独对高阳做笔录：核对关系、约会与分开时间，透露分开路段监控损坏、疑熟人作案，始终盯视高阳面部找破绽；拍肩“节哀顺变”结束。",
          "type_attrs": {
            "身份": "警察",
            "觉醒状态": "未明示"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "问询中"
          }
        },
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "在茶水间外听见谈话后推门而入，笑问“你们说的兽，是什么啊？”，当场撞见青灵摊牌后的局面。",
          "type_attrs": {
            "身份": "警察",
            "觉醒状态": "未明示"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "撞见摊牌"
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
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "深夜回警局后被二人尾随至街心公园，在公园腹地被高阳喊住，微笑问“高阳？这么晚了你怎么在这？”。",
          "type_attrs": {
            "身份": "警察",
            "觉醒状态": "未明示"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "被尾随"
          }
        },
        {
          "tick": 13,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "三枪击落佯攻匕首，以枪身抵挡青灵的刀（非双臂），被判断非嗔兽；自认觉醒者，致谢青灵未杀。",
          "type_attrs": {
            "身份": "警察、觉醒者",
            "觉醒状态": "觉醒（自认）"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "觉醒者自认"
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
        },
        {
          "tick": 15,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "以50位之后序列表与两个问题为条件请二人办事，掏便签写下三张纸条折好交给青灵，约明晚自习后拆第一张。",
          "type_attrs": {
            "身份": "警察、觉醒者",
            "觉醒状态": "觉醒（枪神41）"
          },
          "viz_state": {
            "color": "#e0a458",
            "status_tag": "委托纸条"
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
          "change_summary": "第5章已确立：金发唇钉、高中同学，一周前第N次把隔壁班男生脑袋打开花后被强制退学，今天来办退学手续；称高阳是他唯一朋友，" +
            "开跑车上学（家里有钱）。第9章酒店外被青灵拦下，误以为高阳与青灵开房而吃醋，被搜走身份证后尾随开601房；第2章回溯其偷手机冒充高阳发三百字告白整蛊李薇薇。" +
            "第5章:77-119；第9章:145-173。",
          "type_attrs": {
            "身份": "高阳死党，已被强制退学",
            "觉醒状态": "未觉醒（当时未揭）"
          },
          "custom_attrs": {
            "origin_tag": "两天前（第2章叙述时点）借高阳手机以微信冒充高阳发三百字“深情告白”整蛊李薇薇"
          },
          "viz_state": {
            "color": "#e07a5f",
            "status_tag": "死党"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "从天而降挡住枪口、子弹打中人影——第10章末揭示此人是王子凯；其倒挂绳索过程见第11章，不在本次解构范围。",
          "type_attrs": {
            "身份": "高阳死党（501窗外挡枪者）",
            "觉醒状态": "未觉醒（当时未揭）"
          },
          "viz_state": {
            "color": "#e07a5f",
            "status_tag": "挡枪中弹"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_PATIENT",
      "canonical_name": "精神病人",
      "aliases": ["神经病男人", "神经病", "精神病"],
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
            "身份": "穿破烂血渍病号服的中年男人（第1章当场所见）",
            "觉醒状态": "被警察当场击毙"
          },
          "custom_attrs": {},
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
          "x": 0.1,
          "y": 0.3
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "事故现场"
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
          "x": 0.34,
          "y": 0.3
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "约会等待"
          }
        },
        {
          "tick": 5,
          "scene_id": "SC_0002",
          "location_id": "LOC_DAWAN_PLAZA",
          "type": "state",
          "change_summary": "约会当晚，广场一带已无剧情停留；场景于此转至回家马路（夜袭）。",
          "type_attrs": {
            "区域": "山青区",
            "时段": "周末下午至深夜"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "转往夜路"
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
          "x": 0.58,
          "y": 0.3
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "茶水间摊牌"
          }
        },
        {
          "tick": 11,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "黄警官接水试探后含笑离去，茶水间对峙结束；二人随后商议先灭口。",
          "type_attrs": {
            "区域": "山青区殡仪馆",
            "时段": "傍晚7点遗体告别会后"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "试探结束"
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
          "x": 0.34,
          "y": 0.14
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "卧室夜访"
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
          "x": 0.12,
          "y": 0.47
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "噩耗教室"
          }
        },
        {
          "tick": 8,
          "scene_id": "SC_0004",
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "走廊对峙后二人被警察叫往办公室，教室时段结束。",
          "type_attrs": {
            "区域": "山青区学校",
            "时段": "次日上午"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "走廊对峙"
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
          "x": 0.82,
          "y": 0.14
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "笔录问询"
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
          "x": 0.36,
          "y": 0.64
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "公园伏击"
          }
        },
        {
          "tick": 13,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "青灵收刀断定黄警官非嗔兽，公园伏击以未杀收场，转至三医院。",
          "type_attrs": {
            "区域": "山青区街心公园",
            "时段": "凌晨"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "收刀转场"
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
          "x": 0.24,
          "y": 0.82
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "夜宵摊坦白"
          }
        },
        {
          "tick": 15,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "黄警官写三张纸条成交后起身结账离摊，夜宵摊时段结束。",
          "type_attrs": {
            "区域": "三医院附近小巷口",
            "时段": "凌晨2点后"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "纸条交付"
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
      "lifespan_ticks": [1, 16],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.1,
          "y": 0.14
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "高阳家中（老屋子厅堂）：穿越清晨饭桌，五口之家在此首现（奶奶上座、爸妈妹妹在座）；幼年夏夜爷爷奶奶房亦在此。地点自T1起作场景锚点，" +
            "T16为其后系统加点时点状态。第1章:9-17,27,85。",
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "家中首现"
          },
          "type_attrs": {
            "区域": "高阳家"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "高阳家中：半夜回家后他认定爷爷必为兽；凌晨三点在浴缸进入系统，用30个幸运点全加运气。",
          "type_attrs": {
            "区域": "高阳家",
            "时段": "半夜至次日白天"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "家中系统"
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
          "x": 0.12,
          "y": 0.64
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "小巷换装"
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
          "x": 0.84,
          "y": 0.64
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
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "酒店开房"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "清晨501房窗边开枪瞬间黑影挡枪，本弧在501窗外收束（倒挂过程见第11章）。",
          "type_attrs": {
            "区域": "粉红酒店五楼",
            "时段": "次日清晨6点"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "清晨狙击"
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
          "x": 0.82,
          "y": 0.3
        }
      },
      "state_timeline": [
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "type": "state",
          "change_summary": "连接河东山青区与河西飞扬区的青扬大桥东桥头桥底，江面之下藏有铁盒，深夜货车轰隆而过。 离城被离江截断分河东河西共9区、山青区为河东第5区、青扬大桥连山青-飞扬（第9章:3-9）。",
          "type_attrs": {
            "区域": "离江截断离城为河东/河西；离城分9区，山青区为河东第5区；青扬大桥连河东山青区-河西飞扬区（第9章:3-9）",
            "时段": "深夜"
          },
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "桥下取盒"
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
            "比例": "人:兽 = 1:10000（10000个兽中才有1个人；接触者约99.99%为兽）"
          },
          "viz_state": {
            "color": "#8a3324",
            "status_tag": "核心规则"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "第10章执行语境：青灵讲述表哥判别法后二人按万分之一推断黄警官老婆大概率是兽；2号观光台女人经二人推测为黄警官妻子（" +
            "原文仅“他老婆？”与青灵点头，第10章:139-141），且青灵推测其可能已察觉黄警官觉醒者身份起疑、黄警官决定除掉她以防万一借二人手（" +
            "第10章:141，推测）。妻子身份与兽性均为推测，女人实体ENT_LOOKOUT_WOMAN以 hedged 建模、" +
            "仅T20在场。高阳代入若枪下是奶奶/爸妈/妹妹一幕为心理活动（见台账），不入事实层。",
          "type_attrs": {
            "规则": "兽只杀觉醒者",
            "比例": "人:兽 = 1:10000（10000个兽中才有1个人；接触者约99.99%为兽）"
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
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "第8章系统读数补全序列条文：刀神32符文种类伤害、满级命中/破防与永久加成（体力+400力量+800敏捷+1000魅力+400）" +
            "；枪神41符文种类伤害、满级97.3%命中、开枪12次/秒、永久加成（体力+300力量+700敏捷+800魅力+300）" +
            "。属系统后台读数，非黄警官口述。第8章:99-115。",
          "type_attrs": {
            "规则": "共199个天赋，数字越小越强",
            "关联": "高阳天赋【幸运】序列199"
          },
          "viz_state": {
            "color": "#37505c",
            "status_tag": "满级条文读数"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "青灵以20号【金属】能力取出的狙击枪在本tick架狙开枪，高阳199号【幸运】在旁（第9章取枪、第10章开枪）。",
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
    },
    {
      "entity_id": "LOC_HALL",
      "canonical_name": "灵堂与冰棺区",
      "aliases": ["灵堂", "冰棺区", "殡仪馆灵堂"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [10, 10],
      "viz_base": {
        "shape": "round_rect",
        "size": 13,
        "canvas_pos": {
          "x": 0.58,
          "y": 0.14
        }
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_HALL",
          "type": "state",
          "change_summary": "山青区殡仪馆灵堂：李薇薇遗照在祭台上，遗体着黑色寿衣、面部妆容平躺于带冷冻功能的透明玻璃棺内，四周簇拥白色花卉；李薇薇父母（" +
            "ENT_LI_PARENTS）站棺旁向吊唁者鞠躬，班主任带学生上香后绕棺一周。第5章:123-135,137-141。" +
            "茶水间在其侧面。",
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "遗体告别中"
          },
          "type_attrs": {
            "区域": "山青区殡仪馆"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_CAFE",
      "canonical_name": "警局对面咖啡馆",
      "aliases": ["咖啡馆"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [12, 12],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.6,
          "y": 0.47
        }
      },
      "state_timeline": [
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_CAFE",
          "type": "state",
          "change_summary": "山青区警局对面咖啡馆靠窗卡座：高阳青灵在此点吃食饮料、拿课本作业假装学习消磨时间，观察黄警官出警局、远程扎坏其警车前胎（第6章:69-75,113）。",
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "蹲守卡座"
          },
          "type_attrs": {
            "区域": "山青区"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_POLICE_GATE",
      "canonical_name": "警局门口",
      "aliases": ["警察局门口", "山青区警局"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [12, 12],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.84,
          "y": 0.47
        }
      },
      "state_timeline": [
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_POLICE_GATE",
          "type": "state",
          "change_summary": "山青区警局门口：黄警官开车回警局，深夜从此出门赴警车处发现前胎被扎（青灵远程操控匕首所为）；靠窗卡座的二人由咖啡馆保持五十米尾随其穿马路进街心公园。" +
            "第6章:69-75,111-119。",
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "被尾随起点"
          },
          "type_attrs": {
            "区域": "山青区"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_HOSPITAL",
      "canonical_name": "三医院急诊楼",
      "aliases": ["三医院"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [14, 14],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.56,
          "y": 0.82
        }
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_HOSPITAL",
          "type": "state",
          "change_summary": "凌晨2点山青区三医院急诊楼：黄警官被切落的两根手指在此接好包扎，高阳青灵在大厅等候；黄警官出来后提议去吃点东西，三人转至医院附近麻辣烫摊（" +
            "同场景SC_0008）。第7章:35-47。",
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "手指接好"
          },
          "type_attrs": {
            "区域": "山青区"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_LOOKOUT",
      "canonical_name": "2号观光台沿江风光带",
      "aliases": ["2号观景台", "沿江风光带", "河堤"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [20, 20],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.36,
          "y": 0.47
        }
      },
      "state_timeline": [
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_LOOKOUT",
          "type": "state",
          "change_summary": "清晨6点沿江风光带2号观光台（离江沿岸；离城被离江截断分河东/河西共9区，山青区为河东第5区，第9章:3-7）：文艺知性女人（" +
            "红长裙白披肩）在此眺望江面，黄警官运动服跑步至此、女人递水擦汗；第三张纸条命在此杀“我身边的女人”对准头部或心脏——" +
            "目标身份仅推测为黄警官妻子。第10章:115,129-141。",
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "狙击目标点（推测）"
          },
          "type_attrs": {
            "区域": "离江沿岸（河东山青区第5区一带）"
          }
        }
      ]
    },
    {
      "entity_id": "LOC_ROOM601",
      "canonical_name": "粉红酒店601房",
      "aliases": ["601房", "601电竞房"],
      "entity_type": "location",
      "layer": "factual",
      "lifespan_ticks": [19, 19],
      "viz_base": {
        "shape": "round_rect",
        "size": 12,
        "canvas_pos": {
          "x": 0.6,
          "y": 0.64
        }
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_ROOM601",
          "type": "state",
          "change_summary": "粉红酒店601房：王子凯揪住胖子前台头发逼问出501房号后在此开601房；第10章电话中自称在601电竞房（大投屏、" +
            "立体环绕音响）。第9章:177-187；第10章:21。原文未叙601在几楼（501为五楼朝南系文本明示）。",
          "viz_state": {
            "color": "#9aa5b1",
            "status_tag": "尾随开房"
          },
          "type_attrs": {
            "区域": "粉红酒店（501为五楼朝南，文本明示；601楼层未叙）"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_FAMILY_GRANDPA",
      "canonical_name": "爷爷",
      "aliases": [],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [1, 16],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.16,
          "y": 0.18
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "穿越清晨家庭背景：五口之家长辈（爷爷），与奶奶同住老屋；本tick仅家庭在场背景，爷爷房异象见T2梦境回溯。第1章:27,85。",
          "viz_state": {
            "color": "#8a8f98",
            "status_tag": "家庭背景"
          },
          "type_attrs": {
            "身份": "高阳爷爷"
          }
        },
        {
          "tick": 2,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "梦回四岁（第1章）/五岁（第2章转述）两说并存的夏夜：隔门缝似见爷爷房内不似人类的粗大手臂（鳞片形态细节为第2章向李薇薇转述）" +
            "；翌日“离世”，高阳疑问式回顾“官方死因心脏病？为什么会少一只手”（第1章:113），白布下仿佛一只手残缺（第1章:111）" +
            "，高阳妹妹未见最后一面。第1章:83-115；第2章:141,165-173。推测层：高阳第8章推测“爷爷必为兽”（" +
            "第8章:43），属高阳推断非定论，见T16后继状态。",
          "viz_state": {
            "color": "#8a8f98",
            "status_tag": "梦中疑兽（推测）"
          },
          "type_attrs": {
            "身份": "高阳爷爷（已故）",
            "生死": "已离世（死因存疑）"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "第8章高阳复盘：从宿主四岁那晚经历几乎确定爷爷是兽（不知哪一种）。属高阳推断，原文两说并存，不裁决。第8章:41-45。",
          "viz_state": {
            "color": "#8a8f98",
            "status_tag": "疑似兽（推测）"
          },
          "type_attrs": {
            "身份": "高阳爷爷（已故）",
            "生死": "已离世"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_FAMILY_GRANDMA",
      "canonical_name": "奶奶",
      "aliases": [],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [1, 16],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.16,
          "y": 0.28
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "穿越清晨饭桌：慈眉善目的老奶奶坐背靠屋门上座，伸手摸妹妹头打圆场“先送哥哥再送妹妹”。第1章:9,17。",
          "viz_state": {
            "color": "#8a8f98",
            "status_tag": "饭桌奶奶"
          },
          "type_attrs": {
            "身份": "高阳奶奶"
          }
        },
        {
          "tick": 2,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "四岁夏夜梦境中其与爷爷同处一房（第1章:85 梦境背景），但梦中只见爷爷房粗大手臂；其安危未明，成年时点和蔼可亲（第1章:27）" +
            "。原文第1-10章未叙奶奶死亡事件，不臆测。第8章高阳推测“奶奶跟爷爷在一个房间，恐怕也是兽无疑”——推测。第8章:45。",
          "viz_state": {
            "color": "#8a8f98",
            "status_tag": "推测同室（推测）"
          },
          "type_attrs": {
            "身份": "高阳奶奶"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "第8章高阳推测奶奶恐怕也是兽（同爷爷一室）。推测层，不裁决。第8章:45。",
          "viz_state": {
            "color": "#8a8f98",
            "status_tag": "疑似兽（推测）"
          },
          "type_attrs": {
            "身份": "高阳奶奶"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_FAMILY_DAD",
      "canonical_name": "爸爸",
      "aliases": ["父亲"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [1, 16],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.22,
          "y": 0.14
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "穿越清晨饭桌：高大健壮男人（小腹略隆、发际线略高）笑问高阳“要不要爸送”，被妹妹抢着要送幼儿园，奶奶打圆场“先送哥哥再送妹妹”。第1章:9-17。",
          "type_attrs": {
            "身份": "高阳父亲（穿越后家庭）"
          },
          "viz_state": {
            "color": "#7d8590",
            "status_tag": "饭桌父亲（幼）"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "第8章饭桌早晨：父亲咬油条，对高阳与王子凯交往持支持态度（“小凯这种阶层的朋友可以用”），朝高阳使眼色让他表态；被母亲斥“" +
            "扭曲价值观”。原文未定其人或兽，高阳仅“不愿多想”。第8章:171-185。",
          "viz_state": {
            "color": "#7d8590",
            "status_tag": "饭桌父亲"
          },
          "type_attrs": {
            "身份": "高阳父亲"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_FAMILY_MOM",
      "canonical_name": "妈妈",
      "aliases": ["母亲"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [1, 16],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.22,
          "y": 0.24
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "穿越清晨饭桌：三十来岁女人（朴素睡衣未施粉黛）催高阳快吃别迟到；爷爷离世次日她抱着高阳哭着说“你爷爷走了”。第1章:11,101。",
          "type_attrs": {
            "身份": "高阳母亲（穿越后家庭）"
          },
          "viz_state": {
            "color": "#7d8590",
            "status_tag": "饭桌母亲（幼）"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "第8章饭桌早晨：母亲训高阳夜不归宿、斥其与退学的王子凯鬼混学坏；高阳以与王子凯唱K谎称搪塞。原文未定其人或兽。第8章:165-173。",
          "viz_state": {
            "color": "#7d8590",
            "status_tag": "饭桌母亲"
          },
          "type_attrs": {
            "身份": "高阳母亲"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_SISTER",
      "canonical_name": "妹妹",
      "aliases": ["老妹"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [1, 16],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.24,
          "y": 0.34
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "穿越清晨饭桌：大眼睛小女孩（约四五岁）气鼓鼓喊“爸爸要送我去幼儿园”，趴桌扒小米粥。第1章:9,15。",
          "viz_state": {
            "color": "#7fb069",
            "status_tag": "饭桌妹妹"
          },
          "type_attrs": {
            "身份": "高阳妹妹（幼年）"
          }
        },
        {
          "tick": 2,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "次日十点家中：高阳从梦中惊醒，妹妹坐在床头歪头问“老哥，做噩梦啦？”；高阳问怎么在他房间，妹妹嫌弃说太阳晒屁股老妈让叫起床，" +
            "随后走出房间。第1章:129-141。（穿越清晨饭桌早餐见T1状态；爷爷离世时兄妹未见最后一面见T2爷爷状态与第1章:105。" +
            "）",
          "viz_state": {
            "color": "#7fb069",
            "status_tag": "幼年妹妹"
          },
          "type_attrs": {
            "身份": "高阳妹妹（幼年）"
          }
        },
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "夜袭后深夜在沙发刷手机，见满脸伤痕的高阳进玄关，以“cos丧尸特效妆”打趣搪塞；青灵离室后她踢门闯入卧室，坏笑打趣“" +
            "哥你该不会在那个吧”，索要498元lo裙生日礼物，威胁告诉爸妈他满脸血，直至高阳转账息事宁人。第3章:143-155；" +
            "第4章:87-125。",
          "viz_state": {
            "color": "#7fb069",
            "status_tag": "索礼打趣"
          },
          "type_attrs": {
            "身份": "高阳妹妹"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "第8章凌晨三点家人早已睡下（高阳泡澡进系统时未提妹妹具体状态，仅“家人早已睡下”）；其人或兽原文未定。第8章:61-63。",
          "viz_state": {
            "color": "#7fb069",
            "status_tag": "熟睡家人之一"
          },
          "type_attrs": {
            "身份": "高阳妹妹"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_TEACHER",
      "canonical_name": "班主任（数学老师）",
      "aliases": ["班主任", "数学老师"],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [7, 10],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.48,
          "y": 0.34
        }
      },
      "state_timeline": [
        {
          "tick": 7,
          "scene_id": "SC_0004",
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "数学老师兼班主任（塌鼻梁高度近视眼镜）：早自习后进教室宣布李薇薇昨夜遇害（深夜回家时遇害、初步断定抢劫犯、胸口被刺当场死亡）" +
            "；组织当晚赴殡仪馆告别；点名青灵高阳去办公室配合警察问话。第4章:161-205。",
          "viz_state": {
            "color": "#d9a441",
            "status_tag": "宣布噩耗"
          },
          "type_attrs": {
            "身份": "班主任兼数学老师"
          }
        },
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_HALL",
          "type": "state",
          "change_summary": "傍晚殡仪馆：班主任带几名学生给李薇薇上香、与父母握手，绕玻璃棺走一圈后告别仪式结束；高阳在灵堂侧茶水间喝水时班主任正与父母交谈。第5章:125-141。",
          "viz_state": {
            "color": "#d9a441",
            "status_tag": "带队吊唁"
          },
          "type_attrs": {
            "身份": "班主任兼数学老师"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_LIUDAYE",
      "canonical_name": "刘大爷",
      "aliases": [],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [14, 14],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.8,
          "y": 0.88
        }
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "三医院附近麻辣烫摊主，六十多岁精神矍铄：黄警官称其为迷失者（痴兽）——对不想听到的内容自动忽略（黄警官以“猪肺很脆再来一份”" +
            "打掩护，刘大爷只应“咋啦”）。其痴兽身份为黄警官当场判定，原文未以他人证实。第7章:47-81。",
          "viz_state": {
            "color": "#a67c52",
            "status_tag": "迷失者（判定）"
          },
          "type_attrs": {
            "身份": "麻辣烫摊主（黄警官判定：迷失者/痴兽）"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_FATCLERK",
      "canonical_name": "胖子前台",
      "aliases": [],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [19, 19],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.9,
          "y": 0.56
        }
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "粉红酒店前台胖子（二十七八岁、jojo头像T恤、头发稀疏满脸油光，埋头玩手游）：查得五楼朝南最后一间“镜花水月”房（" +
            "自动水床、情趣椅、鸳鸯浴缸、天花镜），拒无身份证开房并推销户外场所；后被王子凯揪头发逼问出501房号并为其开601房。" +
            "第9章:105-135,177-187。",
          "viz_state": {
            "color": "#c9ada7",
            "status_tag": "前台核房"
          },
          "type_attrs": {
            "身份": "粉红酒店前台"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_COUSIN",
      "canonical_name": "青灵表哥",
      "aliases": [],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [20, 20],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.55,
          "y": 0.22
        }
      },
      "state_timeline": [
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "仅于第10章被青灵转述（人不在501房、未在场；location_id 记叙事所在场景地点，非其本人所在地）。青灵很小就觉醒，" +
            "遇见的第一个人类是表哥；表哥与很多女孩睡过，直到与人类女孩发生关系后才察觉异常并觉醒。高阳推测“如果表哥不觉醒，也就不会死”" +
            "（ch10:91 高阳语，非青灵述）。其判别法（男性兽瞬间反应/男性人慢慢反应、女性只可意会不可言传、从未与人类发生关系者不会察觉）" +
            "由表哥口传青灵，为第4章男性测试与第10章生理差异说的出处。第10章:85-101。表哥姓名与生死细节原文未叙。",
          "viz_state": {
            "color": "#9b7ede",
            "status_tag": "判别法来源"
          },
          "type_attrs": {
            "身份": "青灵表哥（仅被转述）",
            "生死": "未叙（高阳推测其已死）"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_TANGDAO",
      "canonical_name": "唐刀",
      "aliases": [],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [5, 13],
      "viz_base": {
        "shape": "diamond",
        "size": 9,
        "canvas_pos": {
          "x": 0.6,
          "y": 0.26
        }
      },
      "state_timeline": [
        {
          "tick": 5,
          "scene_id": "SC_0002",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "青灵自李薇薇身后以唐刀一击刺穿其心脏，刀身银白不沾一滴血；青灵以指划刃将近150cm唐刀折叠收入次元空间。第3章:95-115。持有人：青灵。",
          "viz_state": {
            "color": "#a8b8c8",
            "status_tag": "青灵刺杀"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        },
        {
          "tick": 13,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "青灵俯冲以唐刀抵住黄警官喉结，因其以枪抵挡而收刀；刀刃不沾血，唐刀在其手中折叠消失。第7章:13-27。",
          "viz_state": {
            "color": "#a8b8c8",
            "status_tag": "收刀消失"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_DAGGER",
      "canonical_name": "匕首",
      "aliases": [],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [6, 12],
      "viz_base": {
        "shape": "diamond",
        "size": 8,
        "canvas_pos": {
          "x": 0.58,
          "y": 0.3
        }
      },
      "state_timeline": [
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "高阳枕头底下藏着一把锋利小巧的匕首——青灵卧室测试前已置于枕下（原文只写发现匕首，青灵测试后扬手收回并以“你要没反应才杀你”" +
            "解释）。穿好衣服后轻轻一扬手，匕首飞回其手并旋转消失。第4章:41-55。持有人：青灵。",
          "viz_state": {
            "color": "#b8a888",
            "status_tag": "枕下发现"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        },
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "青灵远程操控匕首扎坏黄警官警车前胎；公园伏击时她掷出三把匕首佯攻，被黄警官三枪击落火星。第6章:113；第7章:5-9。持有人：青灵。",
          "viz_state": {
            "color": "#b8a888",
            "status_tag": "扎胎佯攻"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_PISTOL",
      "canonical_name": "黄琦配枪",
      "aliases": ["配枪"],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [1, 13],
      "viz_base": {
        "shape": "diamond",
        "size": 9,
        "canvas_pos": {
          "x": 0.78,
          "y": 0.62
        }
      },
      "state_timeline": [
        {
          "tick": 1,
          "scene_id": "SC_0001",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "第1章当场：子弹射入精神病人太阳穴贯穿头骨——开枪者原文当时未点名，仅称“几名警察冲上来”；第4章揭晓开枪者为黄琦（" +
            "第4章:247）。此处仅记枪弹事件与归属（黄琦）分属两处出处，不得混写。第1章:47-67。",
          "viz_state": {
            "color": "#5c4a3a",
            "status_tag": "击毙开枪"
          },
          "type_attrs": {
            "持有人": "未明示（T1当场无主，第4章揭晓为黄琦）",
            "状态": "开枪击毙精神病人"
          }
        },
        {
          "tick": 13,
          "scene_id": "SC_0007",
          "location_id": "LOC_PARK",
          "type": "state",
          "change_summary": "公园伏击：黄警官拔出腰间配枪三枪击落佯攻匕首，又以枪身抵挡青灵的唐刀，被唐刀切成两半、两根手指被切落——枪身毁损，青灵据此判定其非嗔兽。第7章:5-15,27-29。",
          "viz_state": {
            "color": "#5c4a3a",
            "status_tag": "斩断于唐刀"
          },
          "type_attrs": {
            "持有人": "黄琦",
            "状态": "被唐刀斩断"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_IRONBOX",
      "canonical_name": "铁盒",
      "aliases": [],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [18, 19],
      "viz_base": {
        "shape": "diamond",
        "size": 9,
        "canvas_pos": {
          "x": 0.93,
          "y": 0.42
        }
      },
      "state_timeline": [
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "type": "state",
          "change_summary": "青灵以金属能力从江中拉起长方形铁盒（胶带封死，超感知20米/控制10米10公斤上限，靠高阳环抱增援约一米）；划开胶带见内藏拆卸状态M82A1，" +
            "青灵取出背包套盒命高阳背上。第9章:43-69,83-87。T18持有人记高阳背负。",
          "viz_state": {
            "color": "#6b7c8d",
            "status_tag": "江中拉起"
          },
          "type_attrs": {
            "持有人": "高阳背负（青灵取出/装包）"
          }
        },
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "粉红酒店501房：青灵反锁房门拉上窗帘，打开铁盒稍微研究后把狙击枪组装好。第10章:7。",
          "viz_state": {
            "color": "#6b7c8d",
            "status_tag": "于501组装枪"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_SNIPER",
      "canonical_name": "狙击枪M82A1",
      "aliases": ["M82A1", "狙击枪", "黑色狙击枪"],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [18, 20],
      "viz_base": {
        "shape": "diamond",
        "size": 10,
        "canvas_pos": {
          "x": 0.82,
          "y": 0.42
        }
      },
      "state_timeline": [
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "type": "state",
          "change_summary": "铁盒内拆卸状态的黑色狙击枪，整齐镶嵌内盒；系统观测耗1幸运点：M82A1半自动反器材步枪、12.7毫米、弹匣10发、" +
            "有效射程1800米、重14kg。第9章:69-81。归属：高阳推测黄琦筹备已久一直藏此待机（第9章:81 高阳推测）" +
            "；青灵取出背包命高阳背上（第9章:83-87）。T18持有人记高阳背负，青灵取出/装包。",
          "viz_state": {
            "color": "#3a3f44",
            "status_tag": "铁盒内现形"
          },
          "type_attrs": {
            "持有人": "高阳背负（青灵取出/装包）",
            "预置": "高阳推测黄琦预置"
          }
        },
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "501房内青灵组装好狙击枪，待次日清晨6点执行第三张纸条。第10章:7。",
          "viz_state": {
            "color": "#3a3f44",
            "status_tag": "501组装完成"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "清晨6点青灵将情趣椅推到窗边架起狙击枪（消音器），对准2号观光台目标扣动扳机；枪口瞬间被从天而降的黑影挡住，子弹打中人影——王子凯。第10章:123-155,161-163。",
          "viz_state": {
            "color": "#3a3f44",
            "status_tag": "开枪挡枪"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_PAPERSLIPS",
      "canonical_name": "三张纸条",
      "aliases": ["三张纸条"],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [15, 20],
      "viz_base": {
        "shape": "diamond",
        "size": 9,
        "canvas_pos": {
          "x": 0.74,
          "y": 0.78
        }
      },
      "state_timeline": [
        {
          "tick": 15,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "麻辣烫摊：黄警官从制服口袋掏出便签纸和笔写下三张纸条折好，嘱明天下晚自习拆第一张、完成一件再拆第二张、完成两件再看第三张，" +
            "务必遵守；交青灵后青灵塞进校服前胸口袋。第8章:27-33。",
          "viz_state": {
            "color": "#e8d5a3",
            "status_tag": "纸条交付"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        },
        {
          "tick": 17,
          "scene_id": "SC_0010",
          "location_id": "LOC_ALLEY",
          "type": "state",
          "change_summary": "小巷出发前青灵从口袋拿出第一张纸条打开：去青扬大桥东桥头用金属能力找个东西。第8章:213；第9章:19-21。",
          "viz_state": {
            "color": "#e8d5a3",
            "status_tag": "第一张拆开"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        },
        {
          "tick": 18,
          "scene_id": "SC_0011",
          "location_id": "LOC_QINGYANG_BRIDGE_EAST",
          "type": "state",
          "change_summary": "取到狙击枪后青灵打开第二张纸条（久久没说话），递给高阳看：去粉红酒店五楼朝南房间、六点再打开第三张。第9章:89-103。",
          "viz_state": {
            "color": "#e8d5a3",
            "status_tag": "第二张拆开"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "清晨近6点青灵拿出口袋里的第三张纸条递给高阳看：6点窗外沿江风光带2号观光台杀我身边的女人对准头部或心脏。第10章:109-115。",
          "viz_state": {
            "color": "#e8d5a3",
            "status_tag": "第三张现形"
          },
          "type_attrs": {
            "持有人": "青灵"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_DRUG",
      "canonical_name": "特效药",
      "aliases": ["蓝药水"],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [6, 7],
      "viz_base": {
        "shape": "diamond",
        "size": 8,
        "canvas_pos": {
          "x": 0.36,
          "y": 0.26
        }
      },
      "state_timeline": [
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "青灵丢给高阳一小瓶特效药（普通蓝药水外形），叮嘱用完处理掉别让任何人看到；高阳藏进被子。第4章:71-75。持有人：青灵→高阳。",
          "viz_state": {
            "color": "#2e9e7b",
            "status_tag": "交付蓝药水"
          },
          "type_attrs": {
            "持有人": "高阳"
          }
        },
        {
          "tick": 7,
          "scene_id": "SC_0004",
          "location_id": "LOC_CLASSROOM",
          "type": "state",
          "change_summary": "当夜用药后次日伤口愈合得差不多、只剩红色痕迹像蚊虫叮咬挠伤，掩去脸伤来历（黄警官9点问询时高阳称虫咬）。第4章:131；第5章:15-17。",
          "viz_state": {
            "color": "#2e9e7b",
            "status_tag": "伤愈掩伤"
          },
          "type_attrs": {
            "持有人": "高阳（已用）"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_PHONE",
      "canonical_name": "手机",
      "aliases": [],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [2, 19],
      "viz_base": {
        "shape": "diamond",
        "size": 8,
        "canvas_pos": {
          "x": 0.32,
          "y": 0.52
        }
      },
      "state_timeline": [
        {
          "tick": 2,
          "scene_id": "SC_0001",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "惊醒后十点手机微信响起（李薇薇回复“我答应你”）。第1章:145-147；第2章:23。持有人：高阳。整蛊前情（王子凯两天前偷高阳手机冒充告白）见T3转移状态。",
          "viz_state": {
            "color": "#5b7fd9",
            "status_tag": "微信响起"
          },
          "type_attrs": {
            "持有人": "高阳"
          }
        },
        {
          "tick": 3,
          "scene_id": "SC_0002",
          "location_id": "LOC_DAWAN_PLAZA",
          "type": "state",
          "change_summary": "回溯转移（两天前）：王子凯（高阳死党）偷了高阳的手机，给李薇薇发一段长达三百字的“深情告白”整蛊高阳；高阳发现时已无法撤回、" +
            "补发解释无果，李薇薇两天未回、学校故意躲他后微信回复“我答应你”。第2章:5-31,135。持有人：高阳→王子凯（冒用）" +
            "→高阳。",
          "viz_state": {
            "color": "#5b7fd9",
            "status_tag": "王子凯冒用告白"
          },
          "type_attrs": {
            "持有人": "高阳（王子凯曾冒用）"
          }
        },
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "卧室夜：妹妹掏出手机展示lo裙（只要498、立省198），以“告诉爸妈你满脸血”威胁；高阳拿起手机从下个月生活费转几百块给妹妹息事宁人，" +
            "妹妹拿着手机欢快跑走。第4章:107-127。持有人：高阳→妹妹（转账）。注：转账经高阳手机发出，付款方持有人仍记高阳，" +
            "收款方妹妹另用其手机。",
          "viz_state": {
            "color": "#5b7fd9",
            "status_tag": "转妹妹生活费"
          },
          "type_attrs": {
            "持有人": "高阳（向妹妹转账）"
          }
        },
        {
          "tick": 9,
          "scene_id": "SC_0005",
          "location_id": "LOC_TEACHING_OFFICE",
          "type": "state",
          "change_summary": "教导处笔录：黄警官称“由于查案需要，我看了李薇薇的微信记录，你跟她表白，她答应了”（第5章:59）——警方查看的是李薇薇一方微信记录，" +
            "非高阳手机；高阳手机在此仅作对话背景，不单独记持有人转移。第5章:59。",
          "viz_state": {
            "color": "#5b7fd9",
            "status_tag": "笔录看微信记录"
          },
          "type_attrs": {
            "持有人": "高阳（背景；警方看李薇薇微信）"
          }
        },
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "第10章王子凯来电劝阻高阳（自601电竞房“冲动是魔鬼”），高阳挂断。第10章:13-23。持有人：高阳（来电方王子凯）。",
          "viz_state": {
            "color": "#5b7fd9",
            "status_tag": "王子凯劝阻来电"
          },
          "type_attrs": {
            "持有人": "高阳"
          }
        }
      ]
    },
    {
      "entity_id": "ITEM_WANG_ID",
      "canonical_name": "身份证（王子凯）",
      "aliases": ["王子凯身份证"],
      "entity_type": "item",
      "layer": "factual",
      "lifespan_ticks": [19, 19],
      "viz_base": {
        "shape": "diamond",
        "size": 8,
        "canvas_pos": {
          "x": 0.8,
          "y": 0.7
        }
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "粉红酒店前台：高阳青灵均忘带/未带身份证，胖子拒开房；青灵当街搜王子凯身取出其身份证，在前台登记入住501。第9章:129-173。持有人：王子凯→青灵（借用开房）。",
          "viz_state": {
            "color": "#c9a86a",
            "status_tag": "借证登记"
          },
          "type_attrs": {
            "持有人": "青灵（借用）"
          }
        }
      ]
    },
    {
      "entity_id": "RULE_LUCK_SYSTEM",
      "canonical_name": "幸运系统规则",
      "aliases": [],
      "entity_type": "faction_or_rule",
      "layer": "factual",
      "lifespan_ticks": [5, 16],
      "viz_base": {
        "shape": "hexagon",
        "size": 11,
        "canvas_pos": {
          "x": 0.38,
          "y": 0.08
        }
      },
      "state_timeline": [
        {
          "tick": 5,
          "scene_id": "SC_0002",
          "location_id": "LOC_NIGHT_ROAD",
          "type": "state",
          "change_summary": "系统激活读数：姓名高阳、18岁、人类、状态觉醒、天赋幸运序列199、符文种类神迹；幸运为被动天赋无法使用。第3章:45-65。",
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "系统激活"
          },
          "type_attrs": {
            "规则": "幸运被动不可使用"
          }
        },
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "存活3小时得3幸运点：天赋拥有者每多存活60分钟多得1个幸运点；幸运点永久提升任意属性；六维面板体力耐力力量敏捷精神魅力各10、" +
            "运气0；幸运是天赋运气是属性值；天赋不可更换；天赋列表198-1全部隐藏（系统无法展示未探索信息）。第3章:189-241。",
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "幸运规则成文"
          },
          "type_attrs": {
            "规则": "存活60分钟+1点，六维面板，列表隐藏"
          }
        },
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "location_id": "LOC_GAOYANG_HOME",
          "type": "state",
          "change_summary": "结算新得27个幸运点共30个；面板先自然浮动至12/12/11/11/10/10（身体机能浮动，第8章:75-81）" +
            "，再全加运气突破30触发全部属性+6（终值18/18/17/17/17/16、运气30，第8章:137-145；注精神浮动10+6≠17，" +
            "原文数值自相不一致，照录不校正）；另触发隐藏版面但运气不够未解锁；系统附带刀神/枪神满级条文读数（见RULE_TALENT_SEQUENCE T16）" +
            "。第8章:69-159。",
          "viz_state": {
            "color": "#f2c14e",
            "status_tag": "运气30+隐藏版面"
          },
          "type_attrs": {
            "规则": "运气突破30触发+6，隐藏版面未解锁"
          }
        }
      ]
    },
    {
      "entity_id": "RULE_CHI_BEAST",
      "canonical_name": "痴兽（迷失者）规则",
      "aliases": [],
      "entity_type": "faction_or_rule",
      "layer": "factual",
      "lifespan_ticks": [11, 14],
      "viz_base": {
        "shape": "hexagon",
        "size": 11,
        "canvas_pos": {
          "x": 0.66,
          "y": 0.2
        }
      },
      "state_timeline": [
        {
          "tick": 11,
          "scene_id": "SC_0006",
          "location_id": "LOC_FUNERAL_TEAROOM",
          "type": "state",
          "change_summary": "青灵分流黄警官两种可能之二：痴兽又称迷失者，自以为是人类把自己都欺骗了，就算觉醒者出现在面前也不会伤害觉醒者，通常自动忽略关键信息、" +
            "自动修正大脑逻辑和记忆——若黄警官是痴兽则安全，但青灵不赌此概率。第6章:49-57。",
          "viz_state": {
            "color": "#7fb069",
            "status_tag": "痴兽分流"
          },
          "type_attrs": {
            "规则": "痴兽不伤觉醒者，自动忽略修正"
          }
        },
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "location_id": "LOC_MALATANG_STALL",
          "type": "state",
          "change_summary": "黄警官当场判定刘大爷为迷失者，对不想听到的内容自动忽略（第7章:73-81）。刘大爷痴兽身份仅黄警官当场判定，原文未以他人证实，" +
            "不作定论。黄警官本人已被青灵判非嗔兽、后自认觉醒者，故痴兽假设落空于其人。",
          "viz_state": {
            "color": "#7fb069",
            "status_tag": "迷失者实证"
          },
          "type_attrs": {
            "规则": "刘大爷为黄警官判定之迷失者（未证实）"
          }
        }
      ]
    },
    {
      "entity_id": "RULE_DISCRIMINATION",
      "canonical_name": "人兽判别法（表哥口传）",
      "aliases": [],
      "entity_type": "faction_or_rule",
      "layer": "factual",
      "lifespan_ticks": [6, 20],
      "viz_base": {
        "shape": "hexagon",
        "size": 11,
        "canvas_pos": {
          "x": 0.5,
          "y": 0.3
        }
      },
      "state_timeline": [
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "location_id": "LOC_GAOYANG_BEDROOM",
          "type": "state",
          "change_summary": "第4章男性生理测试版：兽没有真正的生殖系统，青灵以投怀送抱测试高阳——有反应则确认人类、无反应才杀（女性确认“得真做”" +
            "，麻烦很多）。此为判别法早期形态，完整表述见第10章表哥口传版。第4章:51-67。",
          "viz_state": {
            "color": "#c0392b",
            "status_tag": "卧室测试版"
          },
          "type_attrs": {
            "规则": "男性生理反应初判（第4章形态）"
          }
        },
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_PINK_HOTEL",
          "type": "state",
          "change_summary": "第10章完整版（青灵转述表哥）：兽无真正人类生殖系统但可模仿、细微差异；男性兽模仿生殖系统瞬间完成反应，男性人类慢慢完成反应—" +
            "—男性好分辨；女性兽只可意会不可言传；若从未跟人类发生关系，跟兽发生多少次都不会察觉，只要有一次就能察觉不对。第10章:81-101。",
          "viz_state": {
            "color": "#c0392b",
            "status_tag": "表哥完整版"
          },
          "type_attrs": {
            "规则": "男性瞬间vs慢慢，女性只可意会"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_LI_PARENTS",
      "canonical_name": "李薇薇父母",
      "aliases": [],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [10, 11],
      "viz_base": {
        "shape": "circle",
        "size": 10,
        "canvas_pos": {
          "x": 0.6,
          "y": 0.46
        }
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "location_id": "LOC_HALL",
          "type": "state",
          "change_summary": "灵堂棺旁：李薇薇父母身穿黑西装和黑礼服站在棺材旁，不断朝前来吊唁的人鞠躬；妻子止不住哭泣，丈夫扶着妻子满脸悲怆。班主任带学生上香后与父母握手交谈。" +
            "第5章:129-141。父母仅以角色出场、无姓名，作 hedged 实体建模（在场行动见文本）。",
          "viz_state": {
            "color": "#7d8590",
            "status_tag": "棺旁鞠躬"
          },
          "type_attrs": {
            "身份": "李薇薇父母（无姓名）"
          }
        },
        {
          "tick": 11,
          "scene_id": "SC_0006",
          "location_id": "LOC_HALL",
          "type": "state",
          "change_summary": "茶水间对峙期间父母仍在灵堂棺旁（黄警官离茶水间后青灵透过门缝看向灵堂）；T11以灵堂在场续记，父母未入茶水间。第6章:57。",
          "viz_state": {
            "color": "#7d8590",
            "status_tag": "灵堂在场"
          },
          "type_attrs": {
            "身份": "李薇薇父母（无姓名）"
          }
        }
      ]
    },
    {
      "entity_id": "ENT_LOOKOUT_WOMAN",
      "canonical_name": "观光台女人（推测为黄警官妻子）",
      "aliases": [],
      "entity_type": "character",
      "layer": "factual",
      "lifespan_ticks": [20, 20],
      "viz_base": {
        "shape": "circle",
        "size": 9,
        "canvas_pos": {
          "x": 0.86,
          "y": 0.42
        }
      },
      "state_timeline": [
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "location_id": "LOC_LOOKOUT",
          "type": "state",
          "change_summary": "清晨2号观光台：气质文艺知性女人（红长裙白披肩）眺望江面；黄警官跑步至此，她递矿泉水、顺手拿毛巾替他擦汗，动作亲切自然，" +
            "短暂交谈后含情脉脉目送其离开。高阳问“他老婆？”青灵点头看法相同：“她老婆可能察觉到他的觉醒者身份……黄警官决定除掉她，" +
            "以防万一，所以想借我们的手”（推测）。身份仅推测为黄警官妻子，原文未确证，不作定论。第10章:129-141。",
          "viz_state": {
            "color": "#c9a0a0",
            "status_tag": "目标女人（推测）"
          },
          "type_attrs": {
            "身份": "观光台女人（推测：黄警官妻子，未确证）"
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
          "factual_detail": "回溯动线（atemporal/回顾）：高阳青灵自学校出发赴殡仪馆参加告别会（第4章班主任组织、第5章抵达）；达万广场与殡仪馆均在山青区。" +
            "边在T10茶水间场景回顾成立，两端地点不在同tick同场，故标 retrospective。",
          "spatial_relation": {
            "relative_direction": "灵堂侧面，近邻",
            "distance_tier": "同区步行可达（均在山青区）",
            "connectivity": "经学校前往殡仪馆的动线"
          },
          "retrospective": true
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
          },
          "retrospective": true
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_001",
      "source_id": "ENT_LIWEIWEI",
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
          "direction": "directed",
          "factual_detail": "李薇薇手臂鳞片化触手钻入高阳口鼻耳道并掐颈提起，令其头颅承受挤压，自称“你是我遇到的第一个觉醒者”。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_002",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_LIWEIWEI",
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
          "direction": "directed",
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
          "direction": "directed",
          "factual_detail": "卧室夜访：青灵跳上床压制高阳投怀送抱设试，见高阳抵抗并质疑后起身穿衣，枕下匕首飞回其手——她事后解释“你要没反应，才杀你”" +
            "（兽没有真正的生殖系统，确认高阳是人），留下特效药叮嘱处理掉（判别依据按第4章原文，不提前引用第10章的生理反应说法）" +
            "。"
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
          "direction": "directed",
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
          "direction": "directed",
          "factual_detail": "茶水间内青灵坦白双重人格、人兽1:10000比例（10000个兽中才有1个人）与“只杀觉醒者”规则，并以指尖飞出的刀片抵住高阳脖子自证。"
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
          "direction": "directed",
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
          "direction": "directed",
          "factual_detail": "青灵揭示1:10000的人兽比例（10000个兽中才有1个人）与“兽只杀觉醒者”的规则，高阳意识到家人朋友99.99%可能是兽，恐惧缠身。"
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
          "direction": "directed",
          "factual_detail": "青灵与高阳在咖啡馆等候、保持五十米尾随黄警官至公园腹地，青灵以金属控制令监控失效，高阳出面喊住黄警官，青灵俯冲出刀。"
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
          "direction": "directed",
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
          "direction": "directed",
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
          "direction": "directed",
          "factual_detail": "黄警官以50位之后序列表与两个问题为条件（他先出一个问题，青灵接过纸条时改口两个问题），请二人替他办件事，写下三张纸条约明晚拆第一张、完成一件再拆下一张。"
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
          "direction": "directed",
          "factual_detail": "青灵在东桥头以金属能力拉江中铁盒，令高阳从身后环抱（《泰坦尼尼号》海报姿势（原文如此））增援拉力，合力将超标铁盒拔出水面。"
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
          "direction": "directed",
          "factual_detail": "粉红酒店登记缺身份证，青灵当街拦住王子凯直接搜身取走其身份证，拉高阳登记入住。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_014",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_LOOKOUT_WOMAN",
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
          "direction": "directed",
          "factual_detail": "第三张纸条命6点在2号观景台杀“我身边的女人”对准头部或心脏；青灵从501窗架狙开枪，目标为观光台女人（经二人推测为黄警官妻子，" +
            "未确证，见ENT_LOOKOUT_WOMAN）。枪口瞬间被黑影挡住，子弹打中人影——王子凯（第10章只写黑影从天而降，" +
            "绳索倒挂见第11章，不回填）。第10章:115,139-155,161-163。"
        }
      ]
    },
    {
      "edge_id": "EDGE_KIN_GRANDPA",
      "source_id": "ENT_GAOYANG",
      "target_id": "ENT_FAMILY_GRANDPA",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#8a8f98",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 2,
          "scene_id": "SC_0001",
          "relation_type": "祖孙（梦境疑窥）",
          "direction": "directed",
          "factual_detail": "梦回幼年夏夜隔门缝似见爷爷房粗大手臂；翌日爷爷离世未见最后一面。第1章:83-115。关系为祖孙，兽性推测见爷爷状态点。"
        }
      ]
    },
    {
      "edge_id": "EDGE_KIN_GRANDMA",
      "source_id": "ENT_GAOYANG",
      "target_id": "ENT_FAMILY_GRANDMA",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#8a8f98",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 2,
          "scene_id": "SC_0001",
          "relation_type": "祖孙",
          "direction": "directed",
          "factual_detail": "奶奶为高阳祖母，幼年同住老屋；第8章高阳推测其疑似兽（同爷爷一室），推测层。第1章:9-27；第8章:45。"
        }
      ]
    },
    {
      "edge_id": "EDGE_KIN_DAD",
      "source_id": "ENT_GAOYANG",
      "target_id": "ENT_FAMILY_DAD",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d8590",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "relation_type": "父子",
          "direction": "directed",
          "factual_detail": "第8章饭桌父亲支持高阳交王子凯这个朋友、使眼色表态；其人或兽未定。第8章:171-185。"
        }
      ]
    },
    {
      "edge_id": "EDGE_KIN_MOM",
      "source_id": "ENT_GAOYANG",
      "target_id": "ENT_FAMILY_MOM",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7d8590",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 16,
          "scene_id": "SC_0009",
          "relation_type": "母子",
          "direction": "directed",
          "factual_detail": "第8章饭桌母亲训斥高阳夜不归宿；其人或兽未定。第8章:165-173。"
        }
      ]
    },
    {
      "edge_id": "EDGE_KIN_SISTER",
      "source_id": "ENT_GAOYANG",
      "target_id": "ENT_SISTER",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#7fb069",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 6,
          "scene_id": "SC_0003",
          "relation_type": "兄妹",
          "direction": "directed",
          "factual_detail": "妹妹深夜闯入卧室打趣索要lo裙礼物、威胁告密，兄妹以转账了结。第4章:87-125。其人或兽未定。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_PATIENT_HUANG",
      "source_id": "ENT_PATIENT",
      "target_id": "ENT_HUANGQI",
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
          "relation_type": "同一性（回溯揭晓）",
          "direction": "directed",
          "factual_detail": "第7章黄警官自陈：三天前被他击毙的“精神病人”正是天赋嗅觉序列175的觉醒者——能分辨兽气味而精神崩溃；其临死前“快跑别相信任何人”" +
            "是第一时间闻出高阳是人类后的警告（第7章:89-99）。T1当场仅呈现疯癫男人可见形象，同一性于T14回溯锚定，不改写T1。",
          "retrospective": true
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_QINGLING_COUSIN",
      "source_id": "ENT_QINGLING",
      "target_id": "ENT_COUSIN",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#9b7ede",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "relation_type": "表亲口传",
          "direction": "directed",
          "factual_detail": "青灵述表哥判别法（男性瞬间vs慢慢、女性只可意会、首次与人类发生关系才察觉）；表哥为其遇见的第一个人类、后因与人类女孩睡后觉醒而死。第10章:85-101。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_LIUDAYE_HUANG",
      "source_id": "ENT_HUANGQI",
      "target_id": "ENT_LIUDAYE",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#a67c52",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "relation_type": "判定迷失者",
          "direction": "directed",
          "factual_detail": "黄警官当场判定刘大爷为迷失者（痴兽），以“猪肺很脆再来一份”作掩护验证其自动忽略。第7章:73-81。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_FATCLERK_QINGLING",
      "source_id": "ENT_FATCLERK",
      "target_id": "ENT_QINGLING",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#c9ada7",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "relation_type": "开房对峙",
          "direction": "directed",
          "factual_detail": "胖子前台查得镜花水月房并拒无证开房（第9章:107-135）；后被王子凯揪发逼问。此边记前台与青灵开房交涉。"
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_WANG_CALL",
      "source_id": "ENT_WANGZIKAI",
      "target_id": "ENT_GAOYANG",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#e07a5f",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "relation_type": "电话劝阻",
          "direction": "directed",
          "factual_detail": "第10章王子凯自601来电劝高阳“冲动是魔鬼”、自称在601电竞房，高阳挂断继续执行任务；与T19借证尾随同场景SC_0012。第10章:13-23。"
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_003",
      "source_id": "LOC_FUNERAL_TEAROOM",
      "target_id": "LOC_HALL",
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
          "relation_type": "相邻（灵堂侧面）",
          "direction": "undirected",
          "factual_detail": "茶水间在灵堂侧面，贴着灵堂；高阳避开人群自灵堂来茶水间喝水，青灵在茶水间、黄警官推门而入。第5章:141-143。",
          "spatial_relation": {
            "relative_direction": "灵堂侧面，近邻",
            "distance_tier": "同一殡仪馆内紧邻",
            "connectivity": "灵堂侧门直达茶水间"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_004",
      "source_id": "LOC_PINK_HOTEL",
      "target_id": "LOC_ROOM601",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.5,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 19,
          "scene_id": "SC_0012",
          "relation_type": "同楼相邻房",
          "direction": "undirected",
          "factual_detail": "501房（五楼朝南镜花水月，文本明示）与601房同在粉红酒店：王子凯逼问501后开601尾随，电话自601劝阻高阳。第9章:181-187；第10章:21。原文未叙601楼层。",
          "spatial_relation": {
            "relative_direction": "上下楼层相邻（601楼层未叙）",
            "distance_tier": "同酒店内",
            "connectivity": "电梯/楼梯互通"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_005",
      "source_id": "LOC_MALATANG_STALL",
      "target_id": "LOC_HOSPITAL",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.5,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 14,
          "scene_id": "SC_0008",
          "relation_type": "同巷口近邻",
          "direction": "undirected",
          "factual_detail": "麻辣烫夜宵摊在三医院附近小巷口蓝帐篷下（手推车小液化气罐）；黄警官手指在三医院接好后三人由大厅转至此摊吃夜宵，同场景SC_0008分记两地点。第7章:35-47。",
          "spatial_relation": {
            "relative_direction": "医院附近小巷口",
            "distance_tier": "步行可达",
            "connectivity": "急诊楼出门即摊"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_006",
      "source_id": "LOC_PARK",
      "target_id": "LOC_CAFE",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.5,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "relation_type": "跨马路尾随动线",
          "direction": "undirected",
          "factual_detail": "咖啡馆在警局对面靠窗卡座；黄警官买烟穿马路进街心公园，二人保持五十米尾随至公园腹地灌木丛。第6章:69-75,115-129。",
          "spatial_relation": {
            "relative_direction": "马路对面至公园腹地",
            "distance_tier": "五十米尾随距离",
            "connectivity": "穿马路进公园"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_007",
      "source_id": "LOC_CAFE",
      "target_id": "LOC_POLICE_GATE",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.5,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 12,
          "scene_id": "SC_0007",
          "relation_type": "对面蹲守",
          "direction": "undirected",
          "factual_detail": "咖啡馆在警局对面；黄警官回警局后深夜出门赴警车处发现前胎被扎。第6章:69-75,111-113。",
          "spatial_relation": {
            "relative_direction": "马路对面",
            "distance_tier": "隔街相望",
            "connectivity": "过马路即达"
          }
        }
      ]
    },
    {
      "edge_id": "EDGE_SPATIAL_008",
      "source_id": "LOC_QINGYANG_BRIDGE_EAST",
      "target_id": "LOC_LOOKOUT",
      "edge_category": "spatial_topology",
      "viz_edge": {
        "color": "#9aa5b1",
        "width": 1.5,
        "dash": "5 4"
      },
      "state_timeline": [
        {
          "tick": 20,
          "scene_id": "SC_0012",
          "relation_type": "河堤同址",
          "direction": "undirected",
          "factual_detail": "沿江回溯动线：东桥头桥底河堤（T18取铁盒）与2号观光台（T20目标点）同在离江沿岸；边于T20以回溯标示沿江关系，" +
            "桥底地点已离场故标 retrospective。第9章:13-17；第10章:115,129。",
          "spatial_relation": {
            "relative_direction": "桥底河堤至观光台",
            "distance_tier": "沿江同带",
            "connectivity": "沿江步行可达"
          },
          "retrospective": true
        }
      ]
    },
    {
      "edge_id": "EDGE_INT_TEACHER_LIPARENTS",
      "source_id": "ENT_TEACHER",
      "target_id": "ENT_LI_PARENTS",
      "edge_category": "entity_interaction",
      "viz_edge": {
        "color": "#d9a441",
        "width": 1.5,
        "dash": ""
      },
      "state_timeline": [
        {
          "tick": 10,
          "scene_id": "SC_0006",
          "relation_type": "吊唁握手交谈",
          "direction": "directed",
          "factual_detail": "班主任带学生上香后上前跟李薇薇父母握手交谈（第5章:135,141）。"
        }
      ]
    }
  ]
};
