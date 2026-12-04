# ember-five-grids-name · 灵犀赋名-五格取名法

> 版本 1.0.0 · 调用方式 `/ember-five-grids-name` · Lingxi Naming · Five Grids Name Generator

## 定位

算法负责筛出五格数理合规的笔画组合，agent 负责音韵、字义、意象与避讳的二次筛选，输出可落地的取名报告。

## 输入

姓氏（必填）、性别、名字字数（1/2/3）、意象偏好、避讳字、随机种子；未指定项自动推断。

## 核心能力

- 内置康熙字库 3057 字（笔画 1–30），单姓/复姓均可计算
- 五格（天/人/地/外/总）+ 三才 125 组 + 八十一数理 + 基础/成功/社交/疾病四运
- 只用「大吉/吉」且性别适用的数理，三才取吉利档
- 确定性随机种子，候选可复算；JSON 输出便于复核
- 音韵、意象、谐音、避讳五维精筛与主推三条结构

## 目录结构

```
ember-five-grids-name/
├── SKILL.md                 # 主入口：定位、契约、流程、硬规矩、自检
├── README.md
├── CHANGELOG.md
├── _meta.json               # 平台元数据
├── _skillhub_meta.json      # SkillHub 元数据
├── plugin.json
├── _icon.png                # 512×512 图标
├── references/
│   ├── 01-five-grids-method.md   # 五格公式、数理、三才、四运
│   ├── 02-candidate-curation.md  # 音韵、意象、避讳、评分
│   └── 03-boundaries.md          # 民俗定位与伦理边界
├── assets/
│   └── naming-report-template.md
└── scripts/
    ├── five_grids_core.py        # 五格与取名引擎
    ├── name_gen.py               # 取名 CLI
    ├── common_chars.py           # 内置常用字偏好表
    ├── kx.py                     # 康熙字库
    ├── fivepattern.py            # 三才表
    ├── mathematical.py           # 八十一数理表
    ├── basic.py / success.py / social.py / disease.py  # 四运表
    └── README.md                 # CLI 字段说明
```

## 运行示例

```bash
python scripts/name_gen.py --surname 杨 --gender 男 --count 2 --limit 60
python scripts/name_gen.py --surname 上官 --gender 女 --count 1 --seed 7 --json
```

## 知识底本与依赖

算法与全部数据（康熙字库、三才、八十一数理、四运、常用字偏好）均内置于 `scripts/`，Python 标准库即可运行；不依赖网络、MCP、API Key 或任何外部路径。

五格剖像属民俗数理体系，仅供文化娱乐与文字推敲参考，不构成命运、健康、婚姻或事业预测。
