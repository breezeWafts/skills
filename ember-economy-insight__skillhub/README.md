# ember-economy-insight · 观澜析济-复杂经济规律洞察助手

> 版本 1.1.0 · 调用方式 `/ember-economy-insight` · Ember Economy Insight · Complex Economic Pattern Interpreter

## 定位

把价格、行情、政策、产业新闻还原成一张能指错到某一步的账：谁付钱、钱从哪来、周期在哪、谁先受损。

## 输入

一手数据、规则文本、主体清单、流行叙事；可分小白／从业者／投资者三档受众。

## 核心能力

- 六层还原 L0–L6＋四个日期分离＋决策点复盘卡
- 四管道（资源／位置／强制／叙事）与六项权力归属
- 通俗转译四步、历史镜像 M1–M10、体感—数据两套账
- 口径陷阱 8 条、判断趋势六问、判断三型措辞纪律

## 目录结构

```
ember-economy-insight__skillhub/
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
  - references/01-method.md  # 六层、四管道、决策卡、口径 8 陷阱、SOP12、五段契约
  - references/02-cross-domain.md  # 镜像库、两套账、五视角、反模式 15 条、检验 14 条
  - references/03-inbuilt-reference.md  # 内置速查（离线）
  - assets/report-template.md  # 五段报告与通俗版模板

## 知识底本

内置知识库与方法论（七域内容分析＋美学／心理／社会／经济／人文跨域），完全自包含、无外部依赖。

## 平台规范

- `SKILL.md` frontmatter 必填：`name`、`display_name`、`display_name_en`、`description`、`description_zh`、`description_en`；另附 `examples_zh`、`examples_en`、`version`、`author`。
- 目录层级不超过两层（`references/`、`assets/` 各只放一层文件）。
- `description` 内置触发词，便于 SkillHub／千问开放平台／workbuddy／豆包等平台的意图匹配。


