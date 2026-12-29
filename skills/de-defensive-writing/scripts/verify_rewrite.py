#!/usr/bin/env python3
"""Zero-dependency automated QA verifier for de-defensive & de-AIGC academic rewrites.

Checks:
  1. Exact citation set equality ([n], [n,m], [a-b]) for every rewritten paragraph and table.
  2. Length conservation ratio (default [0.90, 1.10]).
  3. Over-defensive + high-risk AIGC pattern hits (before vs. after).
  4. Anti-colloquialism blacklist (must be 0 hits).
  5. Sentence/clause length burstiness & 4 consecutive isometric short-clause check.
"""

import argparse
import json
import os
import re
import statistics
import sys

DEFENSIVE_AND_AI_PATTERNS = [
    # Over-defensive clichés
    r"本文不预设.{1,25}必然优于",
    r"不是双盲随机对照实验",
    r"不是已证的普遍成效",
    r"不据此认定.{1,25}必然成立或必然缺失",
    r"不会使已经取得的.{1,20}失去意义",
    r"本文不将其作为证据",
    r"不代表.{1,20}已实际发生",
    r"不排除.{1,20}内部.{0,10}存在更细致",
    # High-risk AIGC sentence frames (CN & EN)
    r"核心难点不在于.{1,25}而在于",
    r"并非.{1,20}而是",
    r"唯有.{1,35}(方能|才)",
    r"解耦为",
    r"精细化落地",
    r"双向关联并永久留痕",
    r"权责闭合",
    r"动态平衡",
    r"审慎准入",
    r"有序迭代",
    r"内生激励",
    r"迈向精细化与可持续",
    r"形成四方面工作[：:]其一",
    r"证据价值在于.{1,40}(受限于|其局限在于)",
    r"成立条件是.{1,40}失败情形是",
    r"综上所述|综合来看，既有研究已在",
    r"^(Combining|By decoupling|Grounded in|Incorporating)\b",
    r"—[^—]{5,80}—",
    r"\billustrates\b.*\bhighlights\b.*\bdemonstrates\b",
]

COLLOQUIAL_PATTERNS = [
    r"插手",
    r"拍脑袋",
    r"一股脑",
    r"栽在",
    r"挡箭牌",
    r"干的其实是",
    r"说到底",
    r"搭档干活",
    r"排座次",
    r"打乱",
    r"吃重",
    r"少踩.{0,6}坑",
    r"算得过账",
    r"包打天下",
    r"走过场",
    r"硬杠杠",
    r"一哄而上",
    r"推倒",
    r"其实",
    r"说白了",
    r"咱们",
    r"众所周知",
    r"毫无疑问",
    r"不得不说",
]


def extract_citations(text):
    cites = set()
    for m in re.findall(r"\[(\d+(?:[,，\-–]\d+)*)\]", text):
        for part in re.split(r"[,，]", m):
            part = part.strip()
            if "-" in part or "–" in part:
                bounds = re.split(r"[-–]", part)
                if len(bounds) == 2 and bounds[0].isdigit() and bounds[1].isdigit():
                    for n in range(int(bounds[0]), int(bounds[1]) + 1):
                        cites.add(n)
            elif part.isdigit():
                cites.add(int(part))
    return cites


def scan_patterns(text, patterns):
    hits = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags=re.MULTILINE):
            hits.append((pat, m.group(0)[:48]))
    return hits


def is_primarily_english(text):
    ascii_letters = sum(1 for ch in text if "a" <= ch.lower() <= "z")
    cjk_chars = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    return ascii_letters > cjk_chars * 2 and ascii_letters > 30


def burstiness_metrics(text, english=False):
    if english:
        sents = [s.strip() for s in re.split(r"[.!?]+", text) if len(s.strip()) > 10]
        lens = [len(s.split()) for s in sents]
        std = round(statistics.pstdev(lens), 2) if len(lens) >= 2 else 0.0
        return std, len(sents), False

    clauses = [c.strip() for c in re.split(r"[。；！？]", text) if len(c.strip()) > 4]
    lens = [len(c) for c in clauses]
    std = round(statistics.pstdev(lens), 2) if len(lens) >= 2 else 0.0

    sub_clauses = [c.strip() for c in re.split(r"[，。；！？]", text) if len(c.strip()) > 3]
    iso_flag = False
    for i in range(len(sub_clauses) - 3):
        window = [len(sub_clauses[j]) for j in range(i, i + 4)]
        if max(window) <= 16 and (max(window) - min(window)) <= 2:
            iso_flag = True
            break
    return std, len(clauses), iso_flag


def verify_file(orig_data, batch_path, min_ratio=0.90, max_ratio=1.10, strict=False):
    with open(batch_path, encoding="utf-8") as f:
        batch = json.load(f)

    p_map = batch.get("paras", {})
    t_map = batch.get("tables", {})
    ok = True

    old_chunks = []
    new_chunks = []
    cn_new_chunks = []
    en_new_chunks = []

    print(f"=== Verifying {os.path.basename(batch_path)} ===")
    for k, new_txt in p_map.items():
        if k not in orig_data["paras"]:
            print(f"  [FAIL] P[{k}] not found in original.json")
            ok = False
            continue
        old_txt = orig_data["paras"][k]
        c_old = extract_citations(old_txt)
        c_new = extract_citations(new_txt)
        if c_old != c_new:
            print(f"  [FAIL] P[{k}] citation mismatch: old={sorted(c_old)} new={sorted(c_new)}")
            ok = False
        old_chunks.append(old_txt)
        new_chunks.append(new_txt)
        if is_primarily_english(new_txt):
            en_new_chunks.append(new_txt)
        else:
            cn_new_chunks.append(new_txt)

    for k, new_rows in t_map.items():
        if k not in orig_data["tables"]:
            print(f"  [FAIL] TBL[{k}] not found in original.json")
            ok = False
            continue
        old_rows = orig_data["tables"][k]
        if len(old_rows) != len(new_rows):
            print(f"  [FAIL] TBL[{k}] row count mismatch: old={len(old_rows)} new={len(new_rows)}")
            ok = False
        old_flat = "\n".join("\n".join(r) for r in old_rows)
        new_flat = "\n".join("\n".join(r) for r in new_rows)
        c_old = extract_citations(old_flat)
        c_new = extract_citations(new_flat)
        if c_old != c_new:
            print(f"  [FAIL] TBL[{k}] citation mismatch: old={sorted(c_old)} new={sorted(c_new)}")
            ok = False
        old_chunks.append(old_flat)
        new_chunks.append(new_flat)
        cn_new_chunks.append(new_flat)

    old_joined = "\n".join(old_chunks)
    new_joined = "\n".join(new_chunks)
    old_len = len(old_joined.replace("\n", ""))
    new_len = len(new_joined.replace("\n", ""))
    ratio = new_len / old_len if old_len else 1.0
    print(f"  Chars: old={old_len}, new={new_len}, ratio={ratio:.3f} (target {min_ratio:.2f}..{max_ratio:.2f})")
    if not (min_ratio <= ratio <= max_ratio):
        level = "FAIL" if strict else "WARN"
        print(f"  [{level}] Length ratio {ratio:.3f} outside [{min_ratio:.2f}, {max_ratio:.2f}]")
        if strict:
            ok = False

    old_ai = scan_patterns(old_joined, DEFENSIVE_AND_AI_PATTERNS)
    new_ai = scan_patterns(new_joined, DEFENSIVE_AND_AI_PATTERNS)
    print(f"  Defensive/AI patterns: old={len(old_ai)} -> new={len(new_ai)}")
    if new_ai:
        print(f"  [WARN] Remaining Defensive/AI hits: {new_ai}")
        if strict:
            ok = False

    col_hits = scan_patterns(new_joined, COLLOQUIAL_PATTERNS)
    print(f"  Colloquial hits: {len(col_hits)}")
    if col_hits:
        print(f"  [FAIL] Colloquial terms detected: {col_hits}")
        ok = False

    if en_new_chunks:
        en_std, en_n, _ = burstiness_metrics("\n".join(en_new_chunks), english=True)
        print(f"  EN burstiness: std={en_std} words, sentences={en_n}")
    if cn_new_chunks:
        cn_std, cn_n, iso_flag = burstiness_metrics("\n".join(cn_new_chunks), english=False)
        print(f"  CN burstiness: std={cn_std} chars, clauses={cn_n}, isometric_4_flag={iso_flag}")
        if iso_flag:
            print("  [FAIL] Detected 4 consecutive isometric short clauses!")
            ok = False

    return ok


def main():
    parser = argparse.ArgumentParser(
        description="Verify de-defensive & de-AIGC rewrite JSON(s) against original extracted JSON."
    )
    parser.add_argument("original", help="Original extracted JSON produced by docx_tools.py dump")
    parser.add_argument("rewrites", help="Single rewrite JSON or directory containing batch JSON files")
    parser.add_argument("--min-ratio", type=float, default=0.90, help="Minimum char ratio (default 0.90)")
    parser.add_argument("--max-ratio", type=float, default=1.10, help="Maximum char ratio (default 1.10)")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail on length-ratio warnings and any remaining Defensive/AI pattern hit",
    )
    args = parser.parse_args()

    with open(args.original, encoding="utf-8") as f:
        orig_data = json.load(f)

    files = []
    if os.path.isdir(args.rewrites):
        files = [
            os.path.join(args.rewrites, n)
            for n in sorted(os.listdir(args.rewrites))
            if n.endswith(".json")
        ]
    elif os.path.isfile(args.rewrites):
        files = [args.rewrites]
    else:
        print(f"ERROR: rewrites path not found: {args.rewrites}", file=sys.stderr)
        sys.exit(2)

    all_ok = True
    for fp in files:
        if not verify_file(
            orig_data, fp, min_ratio=args.min_ratio, max_ratio=args.max_ratio, strict=args.strict
        ):
            all_ok = False

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
