# ember-classics-wisdom · 叩问先贤-传统人文智慧解读大师

> 版本 1.1.0 · 调用方式 `/ember-classics-wisdom` · Ember Classics Wisdom · Classical Humanities Interpreter

## 定位

不做「古人早说过」的背书，也不做「古人过时了」的清算，只做一次有据可查的对谈。

## 输入

单句、篇章、概念、图像器物或当代用法；可指定要「懂它」还是「用它」。

## 核心能力

- 三层标注：原意（训诂）／时识（论辩对象）／今读（条件改写＋失真）
- 八源采信矩阵与五层还原；关键字时代义，防时代倒灌
- 跨文本互释六步、知识地图法、流派分歧表
- 当代激活四问与图像四卡（立意·择象·布虚·留余）

## 目录结构

```
ember-classics-wisdom__skillhub/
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
  - references/01-method.md  # 六公理、三层标注、八源、五层、九拍、互释、十段契约
  - references/02-cross-domain.md  # 概念对照表、谱系速查、心理机制、反模式、边界
  - references/03-inbuilt-reference.md  # 内置速查（离线）
  - assets/report-template.md  # 十段报告与九拍速写

## 知识底本

内置知识库与方法论（七域内容分析＋美学／心理／社会／经济／人文跨域），完全自包含、无外部依赖。

## 平台规范

- `SKILL.md` frontmatter 必填：`name`、`display_name`、`display_name_en`、`description`、`description_zh`、`description_en`；另附 `examples_zh`、`examples_en`、`version`、`author`。
- 目录层级不超过两层（`references/`、`assets/` 各只放一层文件）。
- `description` 内置触发词，便于 SkillHub／千问开放平台／workbuddy／豆包等平台的意图匹配。


