#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""观名知意 · 姓名深度解析（纯本地运算，无外部依赖）。

用法：
  python scripts/name_analyze.py --surname 杨 --given 锦程
  python scripts/name_analyze.py --surname 杨 --given 锦程 --json
  python scripts/name_analyze.py --surname 欧阳 --given 明远 --full-explanation
"""

from __future__ import annotations

import argparse
import json
import sys

from five_grids_core import NameDataError, analyze

GRID_LABELS = {"tg": "天格", "rg": "人格", "dg": "地格", "wg": "外格", "zg": "总格"}
LUCK_LABELS = {"basic": "基础运", "success": "成功运", "social": "社交运", "disease": "疾病运"}


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="姓名五格深度解析")
    ap.add_argument("--surname", required=True, help="姓氏，单姓或复姓")
    ap.add_argument("--given", required=True, help="名字（不含姓氏）")
    ap.add_argument("--full-explanation", action="store_true", help="输出字库中的完整字义条目")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    return ap.parse_args()


def human_report(data: dict) -> str:
    lines = [
        "观名知意 · 姓名深度解析",
        "=" * 68,
        f"姓名：{data['full_name']}　（姓：{data['surname']}｜名：{data['given']}）",
        "",
        "一、单字信息（康熙笔画 / 拼音 / 五行 / 字义摘要）",
        "-" * 68,
    ]
    for item in data["characters"]:
        lines.append(f"{item['key']}. {item['word']}　{item['strokes']}画　{item['pinyin']}　五行{item['element']}")
        lines.append(f"   {item['meaning']}")
    tc = data["three_cai"]
    lines += [
        "",
        "二、五格数理",
        "-" * 68,
        f"{'格':<6}{'数理':<6}{'五行':<6}{'吉凶':<8}提示",
    ]
    for key in ("tg", "rg", "dg", "wg", "zg"):
        g = data["grids"][key]
        hint = g["description"] or g["intro"]
        lines.append(f"{GRID_LABELS[key]:<6}{g['number']:<6}{g['element']:<6}{g['luck']:<8}{hint}")
    lines += [
        "",
        "三、三才配置",
        "-" * 68,
        f"{tc['text']}（{tc['luck']}）：{tc['hint']}",
        "",
        "四、八十一数理细解",
        "-" * 68,
    ]
    for key in ("tg", "rg", "dg", "wg", "zg"):
        g = data["grids"][key]
        lines += [
            f"【{GRID_LABELS[key]} {g['number']} · {g['luck']}】{g['intro']}｜{g['description']}",
            f"  基础：{g['basic']}",
            f"  家庭：{g['family']}",
            f"  健康：{g['healthy']}",
            f"  含义：{g['meaning']}",
        ]
    lines += ["", "五、四运提示（民俗说法，仅供文化参考）", "-" * 68]
    for key, label in LUCK_LABELS.items():
        lines.append(f"{label}：{data['four_lucks'][key] or '字库未收录对应组合。'}")
    lines += ["", "-" * 68, f"边界声明：{data['disclaimer']}"]
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    try:
        data = analyze(args.surname, args.given,
                       explanation_limit=None if args.full_explanation else 120)
    except NameDataError as exc:
        print(f"输入错误：{exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(human_report(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
