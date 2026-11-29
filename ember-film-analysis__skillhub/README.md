# ember-film-analysis · 鉴影知微-影视视听语言深度剖析大师

> 版本 1.1.0 · 调用方式 `/ember-film-analysis` · Ember Film Analysis · Audiovisual Language Deep Dissection

## 定位

把「拍得真好」变成一份能回到第几分第几秒逐条复核的视听分析报告。解读已有作品的形式与表达，不做制作。

## 输入

本地视频、链接、作品名、片段、剧本；可指定档位（S/D/X）、关注维度、用途。

## 核心能力

- 五层解析引擎：结构→场面→专项→连链→跃迁，逐层留证
- 六类任务—手段词典＋细节信号九宫格＋隐喻推导四步
- 三证五项检验、七陷阱、语气三级、失效边界
- 五视角增厚：美学参数／心理机制／社会位势／经济约束／人文闭环

## 目录结构

```
ember-film-analysis__skillhub/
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
  - references/01-method.md  # 五层引擎、词典、九宫格、隐喻、证据与语气
  - references/02-cross-domain.md  # 五视角参数表、反模式 A01–A14、检验 C01–C15
  - references/03-inbuilt-reference.md  # 内置速查（离线）
  - assets/report-template.md  # 六段报告模板与速解卡

## 知识底本

内置知识库与方法论（七域内容分析＋美学／心理／社会／经济／人文跨域），完全自包含、无外部依赖。

## 平台规范

- `SKILL.md` frontmatter 必填：`name`、`display_name`、`display_name_en`、`description`、`description_zh`、`description_en`；另附 `examples_zh`、`examples_en`、`version`、`author`。
- 目录层级不超过两层（`references/`、`assets/` 各只放一层文件）。
- `description` 内置触发词，便于 SkillHub／千问开放平台／workbuddy／豆包等平台的意图匹配。


