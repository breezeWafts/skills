# ember-name-analysis · 观名知意 - 姓名深度解析

> 版本 1.0.0 · 调用方式 `/ember-name-analysis` · Guanming Zhiyi · In-Depth Name Analysis

## 定位

把「算出来的」和「读出来的」分开：数理是可复核的脚本事实，意象是可讨论的文字解读。

## 输入

姓氏、名字（不含姓氏），可选侧重（字义/音韵/五格/典故/全解）与使用者身份。

## 核心能力

- 单字层：康熙笔画、拼音、字库五行与字义摘要
- 五格层：天/人/地/外/总格数字、尾数五行、八十一数理
- 配置层：125 组三才 + 基础/成功/社交/疾病四运
- 文字层：音韵、意象、典故、时代感解读，A/B/C 证据三档分离
- 冲突并列：数理与字义不一致时不强行调和

## 目录结构

```
ember-name-analysis/
├── SKILL.md                 # 主入口：定位、契约、流程、硬规矩、自检
├── README.md
├── CHANGELOG.md
├── _meta.json               # 平台元数据
├── _skillhub_meta.json      # SkillHub 元数据
├── plugin.json
├── _icon.png                # 512×512 图标
├── references/
│   ├── 01-analysis-method.md     # 七层法、证据三档、冲突裁决
│   ├── 02-tables-quickref.md     # 五格公式与数理速查
│   └── 03-boundaries.md          # 民俗定位与伦理边界
├── assets/
│   └── analysis-report-template.md
└── scripts/
    ├── five_grids_core.py        # 五格与解析引擎
    ├── name_analyze.py           # 解析 CLI
    ├── kx.py                     # 康熙字库
    ├── fivepattern.py            # 三才表
    ├── mathematical.py           # 八十一数理表
    ├── basic.py / success.py / social.py / disease.py  # 四运表
    ├── common_chars.py           # 内置常用字表
    └── README.md                 # CLI 字段说明
```

## 运行示例

```bash
python scripts/name_analyze.py --surname 杨 --given 锦程
python scripts/name_analyze.py --surname 上官 --given 明远 --json
```

## 知识底本与依赖

算法与全部数据（康熙字库、三才、八十一数理、四运）均内置于 `scripts/`，Python 标准库即可运行；不依赖网络、MCP、API Key 或任何外部路径。

五格剖像属民俗数理体系，仅供文化娱乐与文字推敲参考，不构成命运、健康、婚姻或事业预测。
