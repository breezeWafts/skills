---
name: ember-name-analysis
display_name: "观名知意 - 姓名深度解析"
display_name_en: "Guanming Zhiyi · In-Depth Name Analysis"
description: "观名知意 - 姓名深度解析（/ember-name-analysis）：对已有姓名做三层拆解——先用内置康熙字库给出单字笔画、拼音、五行与字义，再用五格剖像算出天格/人格/地格/外格/总格、三才配置、八十一数理与基础/成功/社交/疾病四运，最后由agent做音韵、意象、典故与时代感的文字层解读，并把「脚本事实」与「文字解读」分开标注。算法、康熙字库（3057字）、三才125组、八十一数理与四运表全部内置，Python标准库本地运行，不依赖网络、MCP、API Key或外部路径。触发词：ember-name-analysis、观名知意、姓名分析、姓名解析、名字好不好、五格分析、三才配置、八十一数理、姓名笔画、姓名测试、名字寓意。"
description_zh: "拆解姓名的字义、五格数理、三才四运与文字意象，事实与解读分层标注，给出可复核的姓名深度报告。"
description_en: "Decodes a name across characters, five-grid numerology, three-cai configurations and literary imagery, keeping computed facts separate from interpretation."
examples_zh:
- "/ember-name-analysis 分析「杨锦程」，字义和五格都要，别写成算命"
- "/ember-name-analysis 帮我看看「李一诺」这个名字的读音、意象和三才配置"
- "/ember-name-analysis 复姓上官，名「明远」，给出四运提示并标明哪些只是民俗说法"
examples_en:
- "/ember-name-analysis Analyze Yang Jincheng: character meanings and five grids, not fortune telling"
- "/ember-name-analysis Review Li Yinuo for sound, imagery and three-cai configuration"
- "/ember-name-analysis Compound surname Shangguan, given name Mingyuan, with four-luck notes clearly marked as folklore"
version: "1.0.0"
author: "evanescent"
---

# 观名知意 · 姓名深度解析

## 〇、一句话定位

**把「算出来的」和「读出来的」分开摆：数理是可复核的脚本事实，意象是可讨论的文字解读，谁也别冒充谁。**

```
/ember-name-analysis 分析姓名【姓】【名】（可附：想侧重字义 / 音韵 / 五格 / 典故）
```

- 默认三档：S 快解（单字 + 五格 + 一句解读）、D 标准（七层全解 + 证据标注）、X 深解（含四运全文、典故考据与版本差异提示）。
- 疾病运条目只能以「民俗文本转述」出现，不得作健康判断。
- 内置数据与算法位于 `scripts/`，运行时不读取任何外部路径。

---

## 一、使用契约

### 1.1 输入

| 项 | 必填 | 说明 |
|---|---|---|
| 姓氏 | 是 | 单姓或复姓，须在内置字库内 |
| 名字 | 是 | 不含姓氏，1–3 字 |
| 侧重 | 否 | 字义 / 音韵 / 五格 / 典故 / 全解（默认全解） |
| 使用者 | 否 | 本人 / 家长 / 他人；涉及他人时先提示隐私与评价风险 |

### 1.2 三档交付

| 档 | 内容 | 通过判据 |
|---|---|---|
| S 快解 | 单字表 + 五格表 + 三才一句 + 一句文字解读 | 数字可复算，事实与解读分行 |
| D 标准（默认） | 七层全解 + 证据三档标注 + 冲突并列 + 边界声明 | 每个论断有来源档位 |
| X 深解 | 标准档 + 四运全文 + 字义条目全引 + 典故/时代感考据 | 注明出处与不确定处 |

### 1.3 何时不该用

要求预测寿命、疾病、婚姻、财运｜要求给他人打分、贴标签｜户籍/法律姓名合规判定｜八字命理排盘与五行补缺（本 skill 不做）。这些场景改写边界或转介。

---

## 二、主流程 P0–P6

### P0 定范围
确认姓名、侧重、是谁的姓名。涉及第三方时提示：未经本人同意不做评价性解析。

### P1 取硬数据
运行本地脚本，禁止凭记忆算笔画或吉凶。

```bash
python scripts/name_analyze.py --surname 杨 --given 锦程
python scripts/name_analyze.py --surname 杨 --given 锦程 --json
python scripts/name_analyze.py --surname 上官 --given 明远 --full-explanation
```

JSON 字段见 `scripts/README.md`。脚本输出即「A 档：脚本事实」。

### P2 单字层
逐字列康熙笔画、拼音、字库五行、字义摘要。多音字要标注异读；字库字义是传统辞书条目，引用时标「字库载」。

### P3 五格层
列出天格/人格/地格/外格/总格的数字、尾数五行、吉凶等级与八十一数理提示；给三才文字、档位与提示全文。

### P4 四运层
转述基础运、成功运、社交运、疾病运表文。疾病运须写明「民俗文本，非医学结论」。

### P5 文字层
在**不改动任何数据**的前提下做音韵、意象、典故、时代感与整体气质的解读；每条标「C 档：解读」。与数理结论冲突时并列呈现，不强行调和（见 `references/01-analysis-method.md`）。

### P6 成稿
套 `assets/analysis-report-template.md`，执行第七节自检。

---

## 三、证据三档

| 档 | 来源 | 写法 | 例子 |
|---|---|---|---|
| A | 脚本直出 | 直接给数字与表名，可复算 | 「人格 29，数理等级大吉」 |
| B | 字库条目转述 | 注明「字库载」 | 「字库载『锦』本义为有彩色花纹的丝织品」 |
| C | agent 解读 | 注明「解读」并给依据 | 「解读：两字一华美一法度，整体偏端正」 |

**任何 C 档内容不得改写成 A 档语气**，如「这个名字注定成功」。

---

## 四、硬规矩（九条）

1. 笔画、数理、三才、四运一律来自脚本，不手算、不回忆。
2. A/B/C 三档分开标注，不混写在一段里。
3. 不承诺命运、财富、婚姻、健康等结果；疾病运只作民俗转述。
4. 字库缺字显式报错，不做近似替代；异体字须经用户确认。
5. 不做八字排盘、五行缺补、命理断言；用户要求时说明本 skill 边界。
6. 涉及他人姓名先提示隐私与评价风险，未经同意不做评价性结论。
7. 典故与出处不确定时标【存疑】，不编造。
8. 不因数理「凶」就否定名字；字义、音韵、数理是三个独立维度。
9. 每份报告末尾保留民俗定位声明。

---

## 五、资源路由

| 文件 | 何时读 |
|---|---|
| `references/01-analysis-method.md` | 每次开工前：七层法、证据三档、冲突裁决、成稿结构 |
| `references/02-tables-quickref.md` | 核对五格公式、数理等级、三才档位与四运口径 |
| `references/03-boundaries.md` | 判断能否接单、如何写边界声明 |
| `assets/analysis-report-template.md` | 成稿 |
| `scripts/README.md` | CLI 参数与 JSON 字段 |

**自包含声明**：算法、康熙字库、三才表、八十一数理表与四运表全部位于本 skill 的 `scripts/`；Python 标准库即可运行，不读取、不探测任何其它路径，不访问网络，不需要 API Key。

---

## 六、与 ember 系列的关系

| skill | 分工 |
|---|---|
| **`ember-name-analysis`（本 skill）** | 解析已有姓名：字义 + 五格 + 三才四运 + 文字解读 |
| `ember-five-grids-name` | 取名：从姓氏反推可用笔画组合并筛候选 |
| `ember-classics-wisdom` | 字义典故需要训诂与出处核对时 |
| `ember-writer` | 把解析报告扩写成人物小传或品牌命名说明 |

---

## 七、交付前自检

- [ ] 五格数字、三才、四运来自脚本，可复算？
- [ ] A/B/C 三档标注清楚，无「解读冒充事实」？
- [ ] 多音字、异体字、字库缺字已显性处理？
- [ ] 疾病运已标民俗文本、未作医学判断？
- [ ] 没有命运、财富、婚姻类断言？
- [ ] 涉及他人姓名时已提示隐私与评价风险？
- [ ] 典故出处不确定处标【存疑】？
- [ ] 数理不佳时仍给了字义与音韵的独立评价？
- [ ] 报告末尾保留民俗定位声明？
- [ ] 资源全部在本 skill 内，目录不超过两层？

---

修订：2026-12-05 · v1.0.0 首版。
