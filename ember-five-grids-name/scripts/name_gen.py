#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""灵犀赋名 · 五格取名候选生成器（纯本地运算，无外部依赖）。

用法：
  python scripts/name_gen.py --surname 杨 --gender 男 --count 2 --limit 20
  python scripts/name_gen.py --surname 欧阳 --gender 女 --count 1 --seed 7 --json
  python scripts/name_gen.py --surname 杨 --count 3 --explain
"""

from __future__ import annotations

import argparse
import json
import sys

from five_grids_core import (NameDataError, analyze, candidate_stroke_sets,
                             char_info, element_of, generate, heaven)

GENDER_MAP = {"男": 1, "女": 0, "1": 1, "0": 0}
GRID_LABELS = {"tg": "天格", "rg": "人格", "dg": "地格", "wg": "外格", "zg": "总格"}


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="五格取名候选生成器")
    ap.add_argument("--surname", required=True, help="姓氏，单姓或复姓，须为字库内汉字")
    ap.add_argument("--gender", default="男", choices=list(GENDER_MAP), help="男/女（默认男）")
    ap.add_argument("--count", type=int, default=2, choices=(1, 2, 3), help="名字字数（默认2）")
    ap.add_argument("--limit", type=int, default=20, help="候选数量（默认20）")
    ap.add_argument("--seed", type=int, default=42, help="随机种子，固定种子可复现（默认42）")
    ap.add_argument("--per-pool", type=int, default=60, help="每个笔画位抽取字数（默认60）")
    ap.add_argument("--explain", action="store_true", help="为每条候选附完整五格解析")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    return ap.parse_args()


def human_report(args: argparse.Namespace, plans: list[dict], candidates: list[dict]) -> str:
    gender = "男" if GENDER_MAP[args.gender] == 1 else "女"
    lines = [
        "灵犀赋名 · 五格取名候选",
        "=" * 64,
        f"姓氏：{args.surname}（{'、'.join(str(char_info(c)['strokes']) for c in args.surname)}画）"
        f"｜性别：{gender}｜名字字数：{args.count}｜随机种子：{args.seed}",
        f"天格：{heaven(args.surname)}（{element_of(heaven(args.surname))}）"
        f"｜可用笔画组合：{len(plans)} 组｜本次候选：{len(candidates)} 条",
        "",
        f"{'序号':<4}{'姓名':<10}{'三才':<10}{'天':<5}{'人':<5}{'地':<5}{'外':<5}{'总':<5}",
        "-" * 64,
    ]
    for idx, item in enumerate(candidates, 1):
        g = item["grids"]
        lines.append(
            f"{idx:<6}{item['full_name']:<10}{item['three_cai']:<10}"
            f"{g['tg']:<5}{g['rg']:<5}{g['dg']:<5}{g['wg']:<5}{g['zg']:<5}"
        )
    lines += [
        "-" * 64,
        "说明：笔画采用康熙字库口径；数理筛选只保证五格与大吉/吉数理匹配，",
        "      语义、音韵、谐音、家族避讳须由人工逐条复核后再定名。",
        "边界：五格剖像属民俗数理体系，不构成命运、健康或人生预测。",
    ]
    if args.explain:
        lines.append("")
        lines.append("附：候选解析（仅列三才与四格吉凶）")
        for idx, item in enumerate(candidates, 1):
            detail = item.get("analysis") or analyze(args.surname, item["given"])
            tc = detail["three_cai"]
            grid_text = " ".join(
                f"{GRID_LABELS[k]}{detail['grids'][k]['number']}({detail['grids'][k]['luck']})"
                for k in ("tg", "rg", "dg", "wg", "zg")
            )
            lines.append(f"{idx:>2}. {item['full_name']}｜三才 {tc['text']}（{tc['luck']}）｜{grid_text}")
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    try:
        gender = GENDER_MAP[args.gender]
        plans = candidate_stroke_sets(args.surname, gender, args.count)
        candidates = generate(args.surname, gender, args.count,
                              args.limit, args.seed, per_pool=args.per_pool)
        if args.explain:
            for item in candidates:
                item["analysis"] = analyze(args.surname, item["given"])
    except NameDataError as exc:
        print(f"输入错误：{exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps({
            "surname": args.surname,
            "gender": "男" if gender == 1 else "女",
            "count": args.count,
            "seed": args.seed,
            "stroke_plans": plans,
            "candidates": candidates,
            "disclaimer": "五格剖像为民俗数理体系，仅供文化娱乐与文字推敲参考。",
        }, ensure_ascii=False, indent=2))
    else:
        print(human_report(args, plans, candidates))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
