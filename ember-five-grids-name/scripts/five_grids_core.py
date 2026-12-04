#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""五格剖像核心引擎：康熙笔画、五格、三才、八十一数理、四运、取名候选。

数据来源：本目录内 kx.py / fivepattern.py / mathematical.py / basic.py /
success.py / social.py / disease.py（由原姓名项目数据整理，扁平化以便两级目录分发）。

说明：五格剖像属民俗数理体系，本模块只做确定性计算，不作命运、健康或人生预测。
"""

from __future__ import annotations

import itertools
import random
from collections import defaultdict

import basic
import common_chars
import disease
import fivepattern
import kx
import mathematical
import social
import success

KX = kx.kx
TENCHIJIN = fivepattern.tenchijin
MMNUMS = mathematical.mmnums
LUCK = mathematical.luck
BASIC = basic.basic
SUCCESS = success.success
SOCIAL = social.social
DISEASE = disease.disease

LUCK_NAME = {item["id"]: item["name"] for item in LUCK}
NUM_BY_KEY = {item["key"]: item for item in MMNUMS}
AUSPICIOUS_GROUPS = ("大吉", "中吉", "吉", "吉多于凶")

# 取名候选的显式避讳字（语义筛除的兜底层，不参与数理计算）。
# 仅拦截字库中极少数明显不适宜入名的字，不能替代用户的家族避讳。
AVOID_CHARS = set("死凶恶丑尸鬼贱奴粪尿屎臭毒癌疯癫淫奸偷盗贼赌嫖诅咒")

# 康熙笔画索引：笔画数 -> 汉字列表（保持字库原顺序，便于确定性抽样）
POOL = defaultdict(list)
for _ch, _info in KX.items():
    POOL[_info["strokes"]].append(_ch)
for _key in POOL:
    POOL[_key] = sorted(POOL[_key])


class NameDataError(ValueError):
    """字库缺字或输入不合法。"""


def char_info(ch: str) -> dict:
    info = KX.get(ch)
    if not info:
        raise NameDataError(f"字库中没有「{ch}」的康熙笔画记录；请改用字库内的汉字或异体字。")
    return info


def validate_chars(text: str, label: str) -> None:
    if not text:
        raise NameDataError(f"{label}不能为空。")
    missing = [ch for ch in text if ch not in KX]
    if missing:
        raise NameDataError(f"{label}中的「{'、'.join(missing)}」不在康熙字库内，无法计算笔画。")


def strokes(ch: str) -> int:
    return char_info(ch)["strokes"]


def heaven(surname: str) -> int:
    """天格：单姓 = 姓氏笔画 + 1；复姓 = 姓氏笔画之和。"""
    return sum(strokes(ch) for ch in surname) + (1 if len(surname) == 1 else 0)


def person(surname: str, given: str) -> int:
    """人格：姓氏最后一字笔画 + 名字第一字笔画。"""
    return strokes(surname[-1]) + strokes(given[0])


def earth(given: str) -> int:
    """地格：双/三字名 = 名字笔画之和；单字名 = 名字笔画 + 1。"""
    return sum(strokes(ch) for ch in given) + (1 if len(given) == 1 else 0)


def total(surname: str, given: str) -> int:
    """总格：姓名全部笔画之和。"""
    return sum(strokes(ch) for ch in surname + given)


def outer(surname: str, given: str) -> int:
    """外格：单姓单名固定 2；其余按「总格-人格(+1)」推导。"""
    if len(surname) > 1 and len(given) > 1:
        return total(surname, given) - person(surname, given)
    if len(surname) == 1 and len(given) == 1:
        return 2
    return total(surname, given) - person(surname, given) + 1


def outer_from_strokes(surname: str, given_strokes: tuple[int, ...]) -> int:
    """用笔画数组直接算外格（供候选笔画组合筛选使用）。"""
    if len(surname) > 1:
        return strokes(surname[0]) + sum(given_strokes[1:]) + (1 if len(given_strokes) == 1 else 0)
    if len(given_strokes) == 1:
        return 2
    return sum(given_strokes[1:]) + 1


def five_grid_numbers(surname: str, given: str) -> dict:
    return {
        "tg": heaven(surname),
        "rg": person(surname, given),
        "dg": earth(given),
        "wg": outer(surname, given),
        "zg": total(surname, given),
    }


def element_of(num: int) -> str:
    """五格五行：数理尾数 1/2 木，3/4 火，5/6 土，7/8 金，9/0 水。"""
    last = int(str(num)[-1])
    return {1: "木", 2: "木", 3: "火", 4: "火", 5: "土",
            6: "土", 7: "金", 8: "金", 9: "水", 0: "水"}[last]


def element_digits(element: str) -> tuple[int, int]:
    return {"木": (1, 2), "火": (3, 4), "土": (5, 6),
            "金": (7, 8), "水": (9, 0)}[element]


def three_cai(tg: int, rg: int, dg: int) -> dict:
    text = element_of(tg) + element_of(rg) + element_of(dg)
    for item in TENCHIJIN:
        if item["text"] == text:
            return {"text": text, "luck": item["luck"], "hint": item["hint"]}
    return {"text": text, "luck": "未收录", "hint": "字库未收录该三才组合的提示。"}


def number_detail(num: int) -> dict:
    item = NUM_BY_KEY.get(num)
    if not item:
        return {"key": num, "luck": "未收录", "intro": "", "description": "",
                "basic": "", "family": "", "healthy": "", "meaning": ""}
    return {
        "key": num,
        "luck": LUCK_NAME.get(item["luck"], str(item["luck"])),
        "intro": item["intro"],
        "description": item["description"],
        "basic": item["basic"],
        "family": item["family"],
        "healthy": item["healthy"],
        "meaning": item["meaning"],
    }


def four_lucks(tg: int, rg: int, dg: int, wg: int) -> dict:
    """基础运 / 成功运 / 社交运 / 疾病运：按数理尾数查表。"""
    t, r, d, w = (int(str(n)[-1]) for n in (tg, rg, dg, wg))
    basic_hint = success_hint = social_hint = disease_hint = ""
    for item in BASIC:
        if r in item["renge"]:
            for row in item["collocation"]:
                if d in row["dige"]:
                    basic_hint = row["hint"]
    for item in SUCCESS:
        if r in item["renge"]:
            for row in item["collocation"]:
                if t in row["tiange"]:
                    success_hint = row["hint"]
    for item in SOCIAL:
        if r in item["renge"]:
            for row in item["collocation"]:
                if w in row["waige"]:
                    social_hint = row["hint"]
    for item in DISEASE:
        for row in item["ten"]:
            if t in row["tiange"] and r in row["renge"] and d in row["dige"]:
                disease_hint = item["hint"]
    return {"basic": basic_hint, "success": success_hint,
            "social": social_hint, "disease": disease_hint}


def truncate(text: str, limit: int | None) -> str:
    if limit and len(text) > limit:
        return text[:limit].rstrip() + "…"
    return text


def char_details(given: str, explanation_limit: int | None = 120) -> list[dict]:
    out = []
    for idx, ch in enumerate(given, 1):
        info = char_info(ch)
        out.append({
            "key": idx,
            "word": ch,
            "strokes": info["strokes"],
            "pinyin": info["pinyin"],
            "element": info["wuxin"],
            "meaning": truncate(info["explanation"], explanation_limit),
        })
    return out


def analyze(surname: str, given: str, *, explanation_limit: int | None = 120) -> dict:
    """姓名全量解析：字义 + 五格 + 三才 + 八十一数理 + 四运。"""
    validate_chars(surname, "姓氏")
    validate_chars(given, "名字")
    nums = five_grid_numbers(surname, given)
    tc = three_cai(nums["tg"], nums["rg"], nums["dg"])
    return {
        "surname": surname,
        "given": given,
        "full_name": surname + given,
        "characters": char_details(given, explanation_limit),
        "three_cai": tc,
        "grids": {
            key: {"number": nums[key], "element": element_of(nums[key]),
                  **number_detail(nums[key])}
            for key in ("tg", "rg", "dg", "wg", "zg")
        },
        "four_lucks": four_lucks(nums["tg"], nums["rg"], nums["dg"], nums["wg"]),
        "disclaimer": "五格剖像为民俗数理体系，结果仅供文化娱乐与文字推敲参考，不构成命运、健康、婚姻或事业预测，也不替代医学、心理、法律等专业意见。",
    }


def _auspicious_keys(gender: int) -> set[int]:
    """gender: 1=男, 0=女。取大吉/吉且性别适用的数理。"""
    return {item["key"] for item in MMNUMS
            if item["luck"] in (1, 2) and gender in item["gender"]}


def _numbers_by_element(element: str, allowed: set[int]) -> list[int]:
    digits = element_digits(element)
    return sorted(k for k in allowed if int(str(k)[-1]) in digits)


def _stroke_combinations(rg: int, dg: int, xse: int, count: int) -> list[tuple[int, ...]]:
    n1 = rg - xse
    if not 0 < n1 < 31:
        return []
    if count == 1:
        return [(n1,)] if dg == n1 + 1 else []
    if count == 2:
        n2 = dg - n1
        return [(n1, n2)] if 0 < n2 < 31 else []
    rest = dg - n1
    if not 1 < rest < 31:
        return []
    return [(n1, a, rest - a) for a in range(1, rest) if 0 < rest - a < 31]


def candidate_stroke_sets(surname: str, gender: int, count: int) -> list[dict]:
    """列出全部符合「大吉/吉」数理约束的名字笔画组合（不含选字）。"""
    validate_chars(surname, "姓氏")
    if gender not in (0, 1):
        raise NameDataError("性别参数只能是 1（男）或 0（女）。")
    if count not in (1, 2, 3):
        raise NameDataError("名字字数只能是 1、2 或 3。")
    tg = heaven(surname)
    xse = strokes(surname[-1])
    allowed = _auspicious_keys(gender)
    out = []
    for tc in TENCHIJIN:
        if tc["text"][0] != element_of(tg) or tc["luck"] not in AUSPICIOUS_GROUPS:
            continue
        for rg in _numbers_by_element(tc["text"][1], allowed):
            if rg <= 1 or rg <= xse:
                continue
            for dg in _numbers_by_element(tc["text"][2], allowed):
                if dg <= 1:
                    continue
                for st in _stroke_combinations(rg, dg, xse, count):
                    zg = (heaven(surname) if len(surname) > 1 else strokes(surname[0])) + sum(st)
                    wg = outer_from_strokes(surname, st)
                    if zg not in allowed:
                        continue
                    # 单字名的外格由姓氏唯一决定，无法选字调整，故只按总格过滤
                    if count != 1 and wg not in allowed:
                        continue
                    out.append({
                        "three_cai": tc["text"],
                        "three_cai_luck": tc["luck"],
                        "strokes": list(st),
                        "tg": tg, "rg": rg, "dg": dg, "wg": wg, "zg": zg,
                    })
    return out


def _sample_pool(pool: list[str], size: int, rng: random.Random) -> list[str]:
    """同笔画候选字中优先抽常用字，不足时再回退到完整字库。"""
    preferred = [ch for ch in pool if ch in common_chars.COMMON]
    fallback = [ch for ch in pool if ch not in common_chars.COMMON]
    head = rng.sample(preferred, min(size, len(preferred))) if preferred else []
    if len(head) >= size:
        return head
    tail = rng.sample(fallback, min(size - len(head), len(fallback))) if fallback else []
    return head + tail


def generate(surname: str, gender: int = 1, count: int = 2, limit: int = 20,
             seed: int = 42, *, per_pool: int = 60) -> list[dict]:
    """生成取名候选：先算数理，再按康熙笔画确定性抽样选字。

    多组笔画方案轮流取样，避免全部候选集中在同一组三才上。
    """
    if limit < 1:
        raise NameDataError("limit 必须大于 0。")
    sets = candidate_stroke_sets(surname, gender, count)
    sets.sort(key=lambda x: (sum(x["strokes"]), max(x["strokes"]), x["three_cai"]))
    # 优先使用「每个笔画位都有常用字」的笔画方案；若全部方案都缺常用字则回退全集。
    with_common = [
        item for item in sets
        if all(any(ch in common_chars.COMMON for ch in POOL[n]) for n in item["strokes"])
    ]
    sets = with_common or sets
    rng = random.Random(seed)
    candidates = []
    seen = set()
    quota = max(1, min(per_pool, 4))
    per_plan = max(1, min(quota, (limit + len(sets) - 1) // max(1, len(sets)) + 1))
    progressed = True
    while progressed and len(candidates) < limit:
        progressed = False
        for item in sets:
            pools = [[ch for ch in POOL[n] if ch not in AVOID_CHARS] for n in item["strokes"]]
            if any(not pool for pool in pools):
                continue
            picks = [_sample_pool(pool, quota, rng) for pool in pools]
            taken = 0
            for combo in itertools.product(*picks):
                if taken >= per_plan:
                    break
                given = "".join(combo)
                if given in seen:
                    continue
                seen.add(given)
                candidates.append({
                    "surname": surname,
                    "given": given,
                    "full_name": surname + given,
                    "three_cai": item["three_cai"],
                    "three_cai_luck": item["three_cai_luck"],
                    "grids": five_grid_numbers(surname, given),
                    "stroke_plan": item["strokes"],
                })
                taken += 1
                progressed = True
                if len(candidates) >= limit:
                    return candidates
    return candidates
