# scripts · 本地计算引擎

纯 Python 标准库，无第三方依赖、无网络请求、无外部路径读取。

## 命令

```bash
python scripts/name_gen.py --surname 杨 --gender 男 --count 2 --limit 60
python scripts/name_gen.py --surname 上官 --gender 女 --count 1 --seed 7 --json
python scripts/name_gen.py --surname 杨 --count 2 --explain --limit 20
```

| 参数 | 默认 | 说明 |
|---|---|---|
| `--surname` | 必填 | 单姓或复姓，须在内置字库内 |
| `--gender` | 男 | 男/女（也接受 1/0） |
| `--count` | 2 | 名字字数 1/2/3 |
| `--limit` | 20 | 候选数 |
| `--seed` | 42 | 随机种子，固定即复现 |
| `--per-pool` | 60 | 每个笔画位的抽样上限 |
| `--explain` | 关 | 每条候选附三才与五格吉凶 |
| `--json` | 关 | JSON 输出 |

## 文件

| 文件 | 作用 |
|---|---|
| `five_grids_core.py` | 五格、三才、数理、四运、候选生成全部函数 |
| `name_gen.py` | 取名 CLI |
| `common_chars.py` | 内置常用字偏好表（仅影响抽样偏好） |
| `kx.py` | 康熙字库：3057 字，笔画/拼音/五行/字义 |
| `fivepattern.py` | 125 组三才及提示 |
| `mathematical.py` | 八十一数理与吉凶等级 |
| `basic.py` / `success.py` / `social.py` / `disease.py` | 四运查表 |

## JSON 主要字段

- `stroke_plans[]`：可用笔画组合，含 `three_cai`、`strokes`、`tg/rg/dg/wg/zg`
- `candidates[]`：姓名候选，含 `full_name`、`three_cai`、`grids`、`stroke_plan`
- `--explain` 时每条候选额外带 `analysis`（与姓名分析 skill 同结构）
