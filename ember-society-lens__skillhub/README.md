# ember-society-lens · 观世明理-社会万象深度透视大师

> 版本 1.1.0 · 调用方式 `/ember-society-lens` · Ember Society Lens · Deep Social Phenomenon Analysis

## 定位

不看谁声音大，看谁能让事情办不成；不判谁好谁坏，判什么规则让这个结果反复发生。

## 输入

事件、通报、时间线、多方陈述，或只有一句传闻；自动分完整报告／部分推断／极少信息速判。

## 核心能力

- S0 材料解耦：判体裁、剥三层、查叙述者位势、挂起框架
- R1–R4 四类资源与权力地图，找具名否决点与缺席者
- 四层穿透 L1→L3→L4→L6，解释「换个人是否一样」
- 完备度三通道与 L3 五角度候选，信息不足只交假设空间

## 目录结构

```
ember-society-lens__skillhub/
├── SKILL.md                 # 主入口：定位、契约、流程、硬规矩、自检
├── _meta.json               # 平台元数据
├── _skillhub_meta.json      # SkillHub 元数据
├── _icon.png                # 512×512 图标
├── README.md
├── CHANGELOG.md
├── references/
│   ├── 01-method.md              # 核心流程与判据
│   ├── 02-cross-domain.md        # 跨域增厚、反模式、检验
│   └── 03-inbuilt-reference.md   # 内置速查（离线自包含）
└── assets/
    └── report-template.md   # 报告模板
```

文件清单：
  - references/01-method.md  # M0 元规范、解耦协议、事件卡、尺度适配、四层穿透、权力图
  - references/02-cross-domain.md  # 降级写法、不完备先验 12 条、五视角、反模式、检验
  - references/03-inbuilt-reference.md  # 内置速查（离线）
  - assets/report-template.md  # 九段报告与 L3 速判卡

## 知识底本

内置知识库与方法论（七域内容分析＋美学／心理／社会／经济／人文跨域），完全自包含、无外部依赖。

## 平台规范

- `SKILL.md` frontmatter 必填：`name`、`display_name`、`display_name_en`、`description`、`description_zh`、`description_en`；另附 `examples_zh`、`examples_en`、`version`、`author`。
- 目录层级不超过两层（`references/`、`assets/` 各只放一层文件）。
- `description` 内置触发词，便于 SkillHub／千问开放平台／workbuddy／豆包等平台的意图匹配。


