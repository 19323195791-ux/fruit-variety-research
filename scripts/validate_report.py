#!/usr/bin/env python3
"""Validate the fixed six-part structure and basic citation coverage of an HTML report."""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path


EXPECTED_HEADINGS = [
    "品种部分",
    "主要产地",
    "口感特点",
    "种植特点",
    "市场情况",
    "资料来源",
]


def strip_tags(value: str) -> str:
    value = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", value, flags=re.I | re.S)
    value = re.sub(r"<[^>]+>", " ", value)
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def normalize_heading(value: str) -> str:
    value = strip_tags(value)
    value = re.sub(r"^(?:第)?\s*\d+\s*(?:部分|章|节)?\s*[：:.\-、]?\s*", "", value)
    return value.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Path to the HTML report")
    parser.add_argument("--min-citations", type=int, default=8)
    parser.add_argument("--min-sources", type=int, default=3)
    args = parser.parse_args()

    if not args.report.exists():
        print(f"FAIL: report not found: {args.report}", file=sys.stderr)
        return 2

    raw = args.report.read_text(encoding="utf-8")
    h2_raw = re.findall(r"<h2\b[^>]*>(.*?)</h2>", raw, flags=re.I | re.S)
    headings = [normalize_heading(item) for item in h2_raw]

    errors: list[str] = []
    if headings != EXPECTED_HEADINGS:
        errors.append(
            "一级正文必须严格按顺序包含六个 H2："
            + "、".join(EXPECTED_HEADINGS)
            + "；实际为："
            + ("、".join(headings) if headings else "未找到 H2")
        )

    visible = strip_tags(raw)
    citation_numbers = {
        int(number)
        for number in re.findall(r"\[(\d{1,3})\]", visible)
    }
    if len(citation_numbers) < args.min_citations:
        errors.append(
            f"引用编号不足：找到 {len(citation_numbers)} 个不同编号，要求至少 {args.min_citations} 个"
        )

    urls = re.findall(r"https?://[^\s<>\"]+", raw)
    if len(urls) < args.min_sources:
        errors.append(f"来源链接不足：找到 {len(urls)} 个 URL，要求至少 {args.min_sources} 个")

    if "资料来源" in headings:
        source_section = raw.split("资料来源", 1)[1]
        source_visible = strip_tags(source_section)
        if "http" not in source_section or "检索" not in source_visible:
            errors.append("资料来源部分应包含可点击 URL，并写明检索日期或检索口径")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    print("PASS")
    print(f"- 六部分标题：{'、'.join(headings)}")
    print(f"- 不同引用编号：{len(citation_numbers)} 个")
    print(f"- 来源链接：{len(urls)} 个")
    print("- 注意：结构校验通过不等于事实已经核验，仍需人工复查数字和口径。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
