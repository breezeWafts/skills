---
name: ember-art-solution
display_name: "集韵造物-美学主导的内容生成"
display_name_en: "Ember Art Solution · Aesthetics-Led Content Generation"
description: "美学主导的全场景内容生成方案总控 skill（/ember-art-solution）。用户只需说一句「给我一份【风格/氛围/感觉】的【产品】方案」，即可交付富含高级审美的成品方案。以《美学分类组织架构总表》为主架构，先把自然语言归一化为「美学定位卡」（东方/西方/阿拉伯-伊斯兰三大体系 → 三级流派 → 审美形态 → 传统色板 → 形式手法），再按产品类型路由到对应领域知识库执行。覆盖 14 类交付：文章/散文、小说/故事、文案与品牌叙事、长视频分镜、短视频分镜（30 秒）、单张照片拍摄方案、组照/系列写真、海报、封面/装帧、互联网产品 UI/网站/落地页/仪表盘、室内设计、园林设计、造景陈设、声景与听觉方案；凡通过视觉或听觉承载的内容均可注入美学表达。已完整融合 ember-writer（内容创作）、ember-storyboard-build（视频分镜）、ember-photography-posing（摄影方案）、evan-design（东方美学界面规范）四个 skill 的全部功能，并以本 skill 为主总控；四者亦各自回融本总纲。内置三套传统色库（中国 526 色 / 日式 250 色 / 伊斯兰 30 色）、画面审美六法与留白三法、八大审美意识、审美创作方法论与三重质量门禁。缺信息一律按规则推断补全，不打断追问。触发词：ember-art-solution、美学方案、审美方案、高级感、根据内容制定风格、XX风格/氛围/感觉的XX方案、文章、小说、文案、分镜、分镜脚本、短视频脚本、拍照方案、摄影方案、套图、海报方案、封面设计、装帧、UI、界面设计、网站设计、落地页、室内设计、园林设计、造景、陈设、声景、配乐、东方美学、宋式、侘寂、明清、哥特、印象派、构成主义、伊斯兰美学、意境、留白、气韵、美学、审美。；已融合 `references/knowledge__*` 三份精炼知识库（美学艺术类／摄影类／影视类）作为 K 层通用创作规则与领域硬参数，含章节路由、相似信息合并对照与冲突裁决。触发词：知识库、创作前自检30条、拍摄简报、光比、布光参数、分镜字段、轴线、竖屏短视频、3-2-1-1-0备份、EXIF隐私、WCAG走查。"
description_zh: "把一句「风格/氛围/感觉」归一化为美学定位卡，再按 14 类内容产品输出可直接执行的方案。"
description_en: "Normalizes one sentence of style or mood into an aesthetic positioning card, then delivers executable plans for 14 content products."
examples_zh:
- "/ember-art-solution 给我生成一份 30 秒短视频分镜，故事是暴雨后的老茶馆，要东方美学意境"
- "/ember-art-solution 给我一套摄影作品展示网站，风格根据作品内容制定"
- "/ember-art-solution 要一张「雨后空山」感觉的专辑封面方案"
examples_en:
- "/ember-art-solution Give me a 30-second vertical storyboard for a teahouse after a rainstorm, Eastern aesthetic"
- "/ember-art-solution Build a photo portfolio website whose style is derived from the works"
- "/ember-art-solution Design an album cover with the feeling of 'empty mountains after rain'"
version: "1.2.4"
author: "evanescent"
---

# ember-art-solution · 美学主导的全场景方案总控

## 〇、一句话定位

**把「一句感觉」变成「一份可直接执行、且经得起审美推敲的交付方案」。**

```
/ember-art-solution 给我一份【*风格 / *氛围 / *感觉】的【*产品】方案，（内容/用途/约束…）
```

用户不必懂美学，不必指定体系，甚至可以说「风格根据作品内容制定」。本 skill 负责把模糊的感觉**归一化 → 定位 → 落参数 → 出成品**，全程不打断追问。

**示例**
- `给我生成一份 30 秒的视频分镜脚本，故事内容为 XXX，需要东方美学意境`
- `给我生成一套摄影作品展示的网站，风格根据作品内容制定`
- `要一张有「雨后空山」感觉的专辑封面方案`
- `做一个侘寂氛围的茶室室内方案，35㎡ 朝北`
- `写一篇让人看完能静下来的散文，宋式极简`

---

## 一、Overview

### 1.1 主架构

本 skill 以《美学分类组织架构总表》为**最高决策依据**（完整转写见 `references/core-00-architecture.md`）：

```
一级 地域文化圈（东方 / 西方 / 阿拉伯-伊斯兰）
  └ 二级 时代·核心思潮
       └ 三级 具体风格·流派（15 个）
            └ 每条含：哲学背景 / 显著特征 / 风格与派别辨析 / 构图 / 色调搭配 / 色表 HEX
+ 风格 vs 派别辨析
+ 三大体系底层逻辑对照（色彩观念 / 光影处理 / 空间构图 / 终极目标 / 哲学驱动力）
```

**底层逻辑永远优先于表面符号**。东方＝观念色·消解光影·散点游动·意境；西方＝科学光学色·塑造体积·焦点透视·再现与形式；伊斯兰＝神学编码色·光的形而上学·无限延伸填满·秩序与永恒。贴青花、贴枯山水、贴月亮门却仍用焦点透视＋满构图＋高饱和，是「有形无意」，判不合格。

### 1.2 五层能力栈 ＋ K 层横切

| 层 | 负责 | 文件 |
|---|---|---|
| **L0 总控与路由** | 解析一句话 → 定位卡 → 选交付规格 → 调度领域库 → 质量门禁 | `SKILL.md` + `core-01` + `core-02` |
| **L1 美学主架构** | 体系/流派/底层逻辑、色彩体系、形式语法、理论索引 | `core-00` `core-03` `core-04` `core-05` |
| **L2 创作与气质** | 六大审美形态、创作方法论、八意识、情绪全感官映射 | `core-06` `core-07` `core-08` `core-09` |
| **L3 领域执行** | 四套完整领域知识库（写作/分镜/摄影/UI）＋三类扩展场景 | `domain-*` `scene-11` `scene-12` `scene-13` |
| **L4 质量与交付** | 三重校验、模板、成品 | `core-10` `assets/*` |
| **K 知识库层（横切 L1–L4）** | 通用创作规则、领域硬参数、各媒介检查清单 | `references/knowledge__*` |

### 1.3 与四个子 skill 的关系（本 skill 为主）

| 子 skill | 本 skill 中的落点 | 关系 |
|---|---|---|
| `ember-writer` 内容生成器 | `domain-writing/`（8 份）＋ `assets/writer-template.md` | 功能已全量融入，服务 A/B/C |
| `ember-storyboard-build` 视频分镜 | `domain-video/`（9 份）＋ `assets/storyboard-template.md` | 功能已全量融入，服务 D/E |
| `ember-photography-posing` 拍照方案 | `domain-photo/`（11 份）＋ `assets/photo-plan-template.md` | 功能已全量融入，服务 F/G |
| `evan-design` 东方美学界面规范 | `domain-ui/`（4 份）＋ `assets/tokens.css` | 功能已全量融入，服务 J |

- **本 skill 是总控**：统一美学定位、统一色板、统一形式语法、统一质量门禁；四个子 skill 是各自领域的**执行端**，并已回融本总纲（v2.1.0）。
- 单独用某个子 skill 处理单一领域任务是可以的；**跨领域、组合交付、或用户只给「感觉」不给领域参数时，必须用本 skill**。
- 领域文档中的「Step N」指该领域内部子流程；本 skill 的主流程始终是 P1–P8。

### 1.4 输入与输出

**输入**（任一非空即可）：美学意图 / 产品类型 / 内容素材。可选：时长、字数、尺寸、平台、人群、预算、空间条件、品牌约束。
**输出**：按产品 ID 规格的完整方案 Markdown（或按要求产出代码/设计稿描述），头部含**美学定位卡**，文末含**三重校验结论**、〔推断〕/〔补全〕/〔通用参考〕清单。

---

## 二、前置条件

**无外部依赖。** 纯知识型 skill，不调用 MCP、API、网络。全部知识内置于 `references/` 与 `assets/`。
- 理论原典共 22 册：已有 **21 册全文 TXT**，《美的历程》以课程整理材料与联网资料间接覆盖；原 PDF／全文 TXT 与三套色表原件**不随包分发**。合并去重后的精炼结论见 `core-05-theory-digest.md`，书目与回溯路径见 `core-05-theory-index.md`。
- 若用户要求引用原书具体页码，须说明「需回原书核对」，不得编造页码。

---

## 三、执行工作流（P1–P8，按顺序，不可跳步）

### P1 · 解析需求（不追问）

读 `core-01` §1，拆出四个槽位：
- **美学意图**：风格词 / 氛围词 / 感觉词 / 或「根据内容制定」
- **产品类型**：映射到 `core-02` 的 A–N 共 14 类（可组合，如 H＋J）
- **内容素材**：故事梗概、作品集、品牌信息、空间条件、主题
- **硬约束**：时长、字数、尺寸、画幅、平台、人群、场地、预算

**信息缺失一律推断补全并标注〔推断〕，禁止连问三四个问题**。用户只给一句话也直接开工。

### P2 · 美学定位（核心，不得跳过）

按 `core-01` S1–S5 执行：
1. 判断走「主动感觉意境」哪条路径（情绪/性格/氛围/意愿主导），或启用被动路径（人体工程学/色彩心理学/美学心理学）。
2. 查 `core-01` §3 词库定**主体系**，下沉到**三级流派**；词库未收录按语义与文化语境推断。
3. **必查 `core-00` 第三部分**，锁定色彩观念 / 光影处理 / 空间构图 / 终极目标四条底层逻辑。
4. 定**主情绪 + 强度 + 审美形态**（`core-06`、`core-09`）、**色板**（`core-03`）、**形式手法**（`core-04`）。
5. 产出**美学定位卡**（标准格式见 `core-01` §6），写入交付物头部。

> 用户说「风格根据作品内容制定」时，执行 `core-01` §5 五步缺省推断；展示型产品执行**中性容器原则**。

### P3 · 选交付规格

查 `core-02` 对应 ID 的规格段，确定字段清单、输出结构、执行子流程与验收标准。组合交付写清各子件共享同一张定位卡。

### P4 · 领域执行（逐项填参数）

按 ID 路由，**只读需要的库，不要一次全读**：

| ID | 必读 |
|---|---|
| A/B/C | `domain-writing/`：writing-map / genre-playbook / inspiration-guide（低输入）/ aesthetics-rhetoric / revision-checklist / aesthetics-checklist / output-templates |
| D/E | `domain-video/`：emotion-map / aesthetic-forms / shooting-kit / cinematic-language / performance / aesthetic-creative / aesthetic-checklist / output-template |
| F/G | `domain-photo/`：emotion-map / aesthetic-forms / pose-library / expression-guide / composition-guide / lighting-guide / scene-styling / aesthetic-creative / aesthetic-checklist / output-template |
| H/I | `core-02` §4 ＋ `scene-13-graphic.md` ＋ `core-03` ＋ `core-04` |
| J | `domain-ui/`：design-system / eight-aesthetics / aesthetic-creation / examples ＋ `assets/tokens.css` |
| K/L/M | `scene-11-space.md` ＋ `core-04` |
| N | `scene-12-audio.md` ＋ `core-09` §4 |

**K 层补充（v1.2.0）**：按交付 ID 加读 `references/knowledge__*` 对应章节（D/E → film-video、F/G → photography、其余 → aesthetics-art），硬参数写入方案并标注〔知识库·起点〕。章节路由与裁决见 `references/knowledge__KNOWLEDGE-INTEGRATION.md`。

**每一项参数都要有出处或〔补全〕标注**；情绪、形态、体系三者必须同向，冲突按 `core-09` §5 裁决并写明刻意反向的目的。

### P5 · 创作深化

按 `core-07` 六步法：定境界 → 选 2–3 个美感机制 → 择象布虚（立意/择象/布虚/留余）→ 设象征（≤3 个、有回环）→ 配格式塔同构 → 按「层级定位 + 具体手法 + 理论依据 + 预期观者反应」写 ≥3 条创作手法。
**最低深度**：养眼＋养心；意境/禅意/东方主题 MUST 达养神。术语只写进创作说明，不进正文。

### P6 · 形式与色彩落地

- `core-04` 六法命中 ≥3 并写明落在哪个元素；视线引导有唯一主焦点。
- 留白体系用三法 ≥2；非留白体系说明替代组织原则。
- `core-03` 取色：单色库主色板、60-30-10、色名＋HEX、高饱和 ≤10%、点睛 ≤1 处、对比度复核。
- `core-08` 八意识过一遍，破格 ≤1 处且目的明确。
- `references/knowledge__aesthetics-art.md` 第二篇（设计／建筑／绘画／配色／字体版式／信息图）补可执行形式规则；与 `core-03` 色板冲突时按体系逻辑裁决。

### P7 · 质量门禁（强制）

按 `core-10` 跑**三重校验**：① 领域正确性 ② 审美哲学质量 ③ 体系一致性；再加可用性硬指标与八意识联检。
**K 层追加**：叠加 `aesthetics-art.md` 结尾「创作前自检 30 条」通用项、影视类 8.9 / 摄影类 10.7 领域验收项；详见 `references/knowledge__KNOWLEDGE-INTEGRATION.md` 第六节。

**任一 MUST 项不过 → 回 P4–P6 修正后重跑，不得带病交付**。裁决顺序：可用性 ＞ 领域正确性 ＞ 体系一致性 ＞ 审美哲学细项 ＞ 气质细项。

### P8 · 输出交付

1. 按 `core-02` 规格与 `assets/universal-solution-template.md` 生成完整方案。
2. 保存到 `outputs/`（命名：`<主题>-<产品类型>-方案.md`；代码类按项目结构落盘）。
3. 用文件展示工具呈现给用户。
4. 文末必附：三重校验结论、〔推断〕/〔补全〕/〔通用参考〕清单、可一句话修改的提示（如「想换体系说一句『改成侘寂』即可」）。

---

## 四、快速决策表

| 用户说的话 | 处理 |
|---|---|
| 「给我一份 30 秒分镜，故事是…，要东方美学意境」 | P1→E 类；P2 默认东方·宋 × 意境；P4 读 `domain-video/`；结尾留 0.5–1.5 s 气口 |
| 「做一套摄影作品展示网站，风格根据作品内容制定」 | P1→J 类；P2 执行 §5 缺省推断＋**中性容器原则**；P4 读 `domain-ui/`；对比度与 Token 硬指标全过 |
| 「要 XX 风格 / XX 氛围 / XX 感觉的 XX 方案」 | 标准全流程 P1–P8 |
| 「让这个方案更高级 / 更有审美 / 讲得出道理」 | 重点重跑 P2、P5、P7；补创作手法与可论证理由链 |
| 「改成侘寂 / 宋式 / 明清 / 哥特 / 伊斯兰」 | 只重跑 P2 起，保留内容素材与产品类型；色板与底层逻辑整体替换 |
| 「同时要网站＋海报＋封面」 | 组合交付 H＋I＋J，同一张定位卡派生三套规格，色板与字体完全一致 |
| 「写一篇让人静下来的文章」 | P1→A 类；P2 东方·宋 × 意境；P4 读 `domain-writing/`；P5 意境四法 |
| 「给这个空间做声音」 | P1→N（或 K＋N）；P4 读 `scene-12`；至少 1 处刻意静默 |
| 「只要配色 / 只要构图建议」 | 执行 P2 + P6 对应部分后局部输出，仍需附定位卡摘要 |

---

## 五、不可违反的六条硬约束

1. **不追问**：缺信息按 `core-01` §5 推断，标注〔推断〕。
2. **体系必下沉**：定位必须到三级流派或明确「取体系共性＋理由」，不许停在「东方美学」四字。
3. **底层逻辑优先**：色彩观念 / 光影 / 空间 / 终极目标四条必须与 `core-00` 第三部分一致。
4. **色值可溯源**：每个 HEX 有传统色色名或流派色表出处，不写「差不多的蓝」。
5. **一种形态为主**：审美形态不混着上；跨体系混搭必须写主次比、接缝与理由。
6. **美学不压可用性**：可读性、可操作性、可拍性、可通行性永远优先。

---

## 六、Resources

### references/ · 总控层（core-*，按主流程加载）

| 文件 | 内容 | 何时读 |
|---|---|---|
| `core-00-architecture.md` | **美学分类组织架构总表**：三大体系三级架构 15 流派、风格/派别辨析、底层逻辑对照 | P2 必读 |
| `core-01-style-router.md` | **风格/氛围/感觉 → 美学定位卡**：四条主动＋三条被动路径、词库、五步定位、缺省推断 | P1 P2 必读 |
| `core-02-delivery-matrix.md` | **14 类交付矩阵**、P1–P8 主流程、平面通用子流程、领域库索引 | P3 必读 |
| `core-03-color-system.md` | 三套传统色库档案、体系→色库映射、真实色名 HEX、取色五步法、色彩心理 | P2 P6 必读 |
| `core-04-visual-form.md` | 画面审美六法、留白要义与三法、跨媒介转译表 | P5 P6 必读 |
| `core-05-theory-index.md` | 22 册理论原典（21 册全文 TXT）＋应用场景资料总目、按需求回溯索引 | 需要论证/理论依据时 |
| `core-05-theory-digest.md` | **全文核实的精炼结论库**：22 册合并为 T1–T9 九族、可执行转译参数、来源标注与引用规范 | **P2 / P5 建议读** |
| `core-06-aesthetic-forms.md` | 六大审美形态、情绪→形态、全案节奏、同向性校验 | P2 P7 必读 |
| `core-07-creative-method.md` | 审美判断、三层递进、六机制、艺术三类型、意境四步、象征四法、六步创作法 | **P5 必读** |
| `core-08-eight-aesthetics.md` | 八意识跨媒介裁决表、优先级、联检清单 | P6 P7 必读 |
| `core-09-emotion-sensory.md` | 八大情绪词族 → 全感官参数、色彩基调、声音与通感、同向性 | P2 P4 必读 |
| `core-10-quality-gate.md` | 三重质量门禁、可用性硬指标、交付总清单 | **P7 必读** |

### references/ · 扩展场景层（scene-*）

| 文件 | 覆盖 |
|---|---|
| `scene-11-space.md` | 室内 / 园林 / 造景：造景八法、空间序列、光、材质、声景、边界、三类规格 |
| `scene-12-audio.md` | 声景 / 配乐 / 通感：五层结构、声音留白、体系化声音、通感映射、声画四关系 |
| `scene-13-graphic.md` | 海报 / 封面 / 版式：三种版式原型、信息层级、字体、栅格、装帧工艺、缩略图测试 |

### references/knowledge__* · K 层知识库（v1.2.0 融合）

| 文件 | 内容 | 何时读 |
|---|---|---|
| `KNOWLEDGE-INTEGRATION.md` | **融合总纲**：三库角色、章节路由、相似信息合并对照、冲突裁决、门禁追加 | **P4 / P7 必读** |
| `aesthetics-art.md` | 美学艺术类：三篇 19 章，底层逻辑／表现方法／创作标准与自检 30 条 | P2 P5 P6 P7 |
| `photography.md` | 摄影类：10 章，表达／单张流程／布光／构图／摆姿／组图／后期／交付 | F/G 的 P4 P7 P8 |
| `film-video.md` | 影视类：8 章，电影语言／剧本／分镜／调度／剪辑声音／短视频检查表 | D/E 的 P4 P7 P8 |

> 三库为规则／参数／检查清单型文本，包内自包含；**按章节读取，禁止全文载入**。

### references/domain-{writing,video,photo,ui} · 四套完整领域库（自四个 skill 全量融入）

- `domain-writing/`（8）— 写作主干、体裁、灵感、审美修辞、修改与审美清单、模板 → A/B/C
- `domain-video/`（9）— 情绪映射、镜头语言、拍摄套件、表演、审美形态与校验、模板 → D/E
- `domain-photo/`（11）— 摆姿、表情、构图、布光、场景、情绪、审美形态、校验、模板 → F/G
- `domain-ui/`（4）— 设计系统、八意识量化、审美立意、可复制示例 → J

> 领域文档内部互相引用按**同目录内文件名**解析。

### assets/

| 文件 | 用途 |
|---|---|
| `universal-solution-template.md` | 通用交付骨架（含定位卡、参数表、创作手法、校验结论） |
| `photo-plan-template.md` | 单张/套图拍照方案骨架（来自 ember-photography-posing） |
| `storyboard-template.md` | 分镜脚本骨架（来自 ember-storyboard-build） |
| `writer-template.md` | 文章/小说创作说明骨架（来自 ember-writer） |
| `tokens.css` | evan-design 设计 Token（J 类产出代码时引用，禁止硬编码色值） |
| `assets/icons__ember-art-solution-icon.svg` | 技能图标（宣纸白圆角卡 + 靛青 + 焦墨 + 朱砂单点，与四个子 skill 同源） |
| `assets/icons__ember-art-solution-icon-v2.svg` / `.png` / `ICON-DESIGN.md` | 图标 v2 候选（evan-design 规范重设计）；**根目录 `_icon.png` 未替换** |

### 根目录
- `CHANGELOG.md` — 版本变更记录
- `_meta.json` / `_skillhub_meta.json` — 平台发布元数据

---

## 七、版本

`1.0.0` · 初版。以《美学分类组织架构总表》为主架构，融合四个既有 skill 的全部功能，覆盖 14 类交付产品；理论、素材与应用场景材料已知识化提炼；园林造景、声景听觉、海报封面三处资料不足部分经互联网检索补全（见 `core-05` §三）。

## [1.1.0] 增量 · 2026-11-23

理论 PDF 已全部转换为全文 TXT。本版据此把「采样 OCR ＋ 网络补全」升级为**全文核实版知识库**：

- 新增 `core-05-theory-digest.md`：22 册原典合并为 T1–T9 九个主题族，逐族给出核心命题、可执行转译参数、误用警示与来源标注；〔全文〕／〔间接〕／〔整理〕／〔网络〕四级可信度。
- 更新 `core-05-theory-index.md`：修正 23 册重复副本口径，登记 21 册全文 TXT，说明《美的历程》该册无同名 TXT、由课程整理与联网资料间接覆盖。
- 主入口 SKILL.md 增补 digest 引用与知识库分层说明；其余 11 份 core、3 份 scene、四套领域库、模板、图标与调用方式**均不变**。

## [1.2.0] 增量 · 2026-11-23

融合 `references/knowledge__*` 三份精炼知识库，新增 **K 层（知识库层）**：

- 新增 `references/knowledge__*`：`aesthetics-art.md`（美学艺术类 832 行 / 19 章）、`photography.md`（摄影类 698 行 / 10 章）、`film-video.md`（影视类 565 行 / 8 章），以及 `KNOWLEDGE-INTEGRATION.md` 融合总纲（章节路由、相似信息合并对照、冲突裁决、门禁追加）。
- SKILL.md：能力栈新增横切 K 层；P4 按交付 ID 路由到对应知识库、P6 用第二篇补形式规则、P7 叠加自检 30 条与领域验收项；Resources 新增 K 层清单；description 增补触发词。
- 明确裁决：core-00 仍是体系最高依据；新库数值均为「试拍／试片起点」，现场实测优先；J 类数值权威仍在 evan-design；组合交付共享同一张定位卡。
- 原有 12 份 core、3 份 scene、32 份领域库、5 个模板、色值与调用方式**均不变**；根目录 `_icon.png` 未替换，`assets/icons__*` 下的 v2 候选图标仅作为资产随包保留。
