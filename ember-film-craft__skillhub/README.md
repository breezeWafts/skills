# ember-film-craft · 匠造视界-影视项目创制与落地助手

> 版本 1.1.0 · 调用方式 `/ember-film-craft` · Ember Film Craft · Production & Delivery Copilot

## 定位

把「想拍一个很有感觉的东西」压成一份明天就能照着干的作业包：拍什么、怎么拍、多少钱、哪里会出问题。

## 输入

题材、时长、预算、用途、平台；缺项按缺省方案处理，并在首行写明风险。

## 核心能力

- 全流程八段：立意→编剧→导演→表演→摄影声音→剪辑调色→制片→交付
- 每段交环节卡：输入／判据／参数／失效信号／验收
- 六维导演、目标—障碍—动作、剪点五法与情绪曲线
- 预算结构、单位成本、报价三档、通告单与合规安全清单

## 目录结构

```
ember-film-craft__skillhub/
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
  - references/01-method.md  # 五公理、八段工具、参数表、SOP12、交付契约
  - references/02-cross-domain.md  # 形态参数、心理曲线、预算回收、合规风控、反模式、验收
  - references/03-inbuilt-reference.md  # 内置速查（离线）
  - assets/report-template.md  # 十二栏方案与速写版

## 知识底本

内置知识库与方法论（七域内容分析＋美学／心理／社会／经济／人文跨域），完全自包含、无外部依赖。

## 平台规范

- `SKILL.md` frontmatter 必填：`name`、`display_name`、`display_name_en`、`description`、`description_zh`、`description_en`；另附 `examples_zh`、`examples_en`、`version`、`author`。
- 目录层级不超过两层（`references/`、`assets/` 各只放一层文件）。
- `description` 内置触发词，便于 SkillHub／千问开放平台／workbuddy／豆包等平台的意图匹配。


