# scripts · 本地解析引擎

纯 Python 标准库，无第三方依赖、无网络请求、无外部路径读取。

## 命令

```bash
python scripts/name_analyze.py --surname 杨 --given 锦程
python scripts/name_analyze.py --surname 杨 --given 锦程 --json
python scripts/name_analyze.py --surname 上官 --given 明远 --full-explanation
```

| 参数 | 默认 | 说明 |
|---|---|---|
| `--surname` | 必填 | 单姓或复姓，须在内置字库内 |
| `--given` | 必填 | 名字，不含姓氏 |
| `--full-explanation` | 关 | 输出字库完整字义条目（默认截断 120 字） |
| `--json` | 关 | JSON 输出 |

## 文件

| 文件 | 作用 |
|---|---|
| `five_grids_core.py` | 五格、三才、数理、四运与解析函数 |
| `name_analyze.py` | 姓名解析 CLI |
| `kx.py` | 康熙字库：3057 字，笔画/拼音/五行/字义 |
| `fivepattern.py` | 125 组三才及提示 |
| `mathematical.py` | 八十一数理与吉凶等级 |
| `basic.py` / `success.py` / `social.py` / `disease.py` | 四运查表 |
| `common_chars.py` | 内置常用字偏好表（解析时不参与判断） |

## JSON 字段

- `characters[]`：`strokes` / `pinyin` / `element` / `meaning`
- `three_cai`：`text` / `luck` / `hint`
- `grids`：`tg`/`rg`/`dg`/`wg`/`zg` 各自的 `number` / `element` / `luck` / `intro` / `description` / `basic` / `family` / `healthy` / `meaning`
- `four_lucks`：`basic` / `success` / `social` / `disease`
- `disclaimer`：内置边界声明原文
