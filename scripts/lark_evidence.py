#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Scan Lark/Feishu export folder and build labor-dispute evidence report."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

# Categories: (name, keywords, proof_purpose)
RULES: list[tuple[str, list[str], str]] = [
    ("解除意思", ["解除", "辞退", "开除", "last day", "lastday", "离场", "优化", "裁员", "不再续签", "合同到期不续"], "解除事实与沟通时间"),
    ("补偿谈判", ["N+1", "N+2", "补偿", "赔偿", "协商解除", "经济补偿", "方案", "package", "离职金"], "补偿标准或公司报价"),
    ("程序瑕疵", ["今天签", "不签没有", "马上签", "口头通知", "尽快签字", "没有补偿"], "协商胁迫或程序问题"),
    ("加班", ["加班", "周末", "通宵", "调休", "加班费", "紧急上线"], "加班费或工时争议"),
    ("绩效争议", ["PIP", "不胜任", "低绩效", "C档", "D档", "绩效改进", "考核不达标"], "抗辩违法解除"),
    ("调岗降薪", ["调岗", "降薪", "变更岗位", "劳动合同变更"], "合同变更争议"),
    ("社保福利", ["社保", "公积金", "最低基数", "未缴"], "劳动保障监察筹码"),
]

TEXT_EXT = {".txt", ".md", ".json", ".log", ".csv"}
SKIP_NAMES = {"_evidence_report.md", ".gitkeep"}


@dataclass
class Hit:
    file: str
    line_no: int
    category: str
    purpose: str
    snippet: str
    score: int = 1


@dataclass
class Report:
    hits: list[Hit] = field(default_factory=list)
    files_scanned: int = 0


def read_text(path: Path) -> str:
    for enc in ("utf-8", "utf-8-sig", "gbk", "latin-1"):
        try:
            return path.read_text(encoding=enc)
        except (UnicodeDecodeError, OSError):
            continue
    return ""


def flatten_json_messages(data: object, out: list[str]) -> None:
    if isinstance(data, dict):
        for k in ("content", "text", "body", "message", "msg", "title"):
            v = data.get(k)
            if isinstance(v, str) and v.strip():
                out.append(v.strip())
        for v in data.values():
            flatten_json_messages(v, out)
    elif isinstance(data, list):
        for item in data:
            flatten_json_messages(item, out)


def lines_from_file(path: Path) -> list[str]:
    raw = read_text(path)
    if not raw:
        return []
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(raw)
            msgs: list[str] = []
            flatten_json_messages(data, msgs)
            if msgs:
                return msgs
        except json.JSONDecodeError:
            pass
    return raw.splitlines()


def score_line(line: str) -> list[tuple[str, str, int]]:
    found: list[tuple[str, str, int]] = []
    lower = line.lower()
    for cat, kws, purpose in RULES:
        for kw in kws:
            if kw.lower() in lower or kw in line:
                found.append((cat, purpose, 2 if cat in ("解除意思", "补偿谈判") else 1))
                break
    return found


def scan_dir(root: Path) -> Report:
    rep = Report()
    if not root.is_dir():
        return rep

    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.name in SKIP_NAMES:
            continue
        if path.suffix.lower() not in TEXT_EXT:
            continue
        rep.files_scanned += 1
        for i, line in enumerate(lines_from_file(path), 1):
            line = line.strip()
            if len(line) < 4:
                continue
            for cat, purpose, sc in score_line(line):
                snippet = line if len(line) <= 200 else line[:197] + "..."
                rep.hits.append(
                    Hit(
                        file=str(path.relative_to(root)),
                        line_no=i,
                        category=cat,
                        purpose=purpose,
                        snippet=snippet,
                        score=sc,
                    )
                )
    rep.hits.sort(key=lambda h: (-h.score, h.file, h.line_no))
    return rep


def render_markdown(rep: Report, root: Path) -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        "# Lark 证据分析报告",
        "",
        f"- 扫描目录：`{root.resolve()}`",
        f"- 扫描时间：{now}",
        f"- 文本文件数：{rep.files_scanned}",
        f"- 命中条数：{len(rep.hits)}",
        "",
        "## 高价值摘录（建议优先公证或原文提交）",
        "",
    ]
    if not rep.hits:
        lines.append("_未命中关键词。请确认已导出聊天记录到本目录，或补充关键词后重跑。_")
    else:
        lines.append("| 优先级 | 类型 | 文件 | 行 | 摘录 | 证明目的 |")
        lines.append("|--------|------|------|-----|------|----------|")
        for idx, h in enumerate(rep.hits[:80], 1):
            pri = "高" if h.score >= 2 else "中"
            esc = h.snippet.replace("|", "\\|")
            lines.append(
                f"| {pri} | {h.category} | {h.file} | {h.line_no} | {esc} | {h.purpose} |"
            )

    lines.extend(["", "## 建议证据编号映射", ""])
    by_cat: dict[str, list[Hit]] = {}
    for h in rep.hits:
        by_cat.setdefault(h.category, []).append(h)
    n = 4
    for cat, items in by_cat.items():
        if not items:
            continue
        lines.append(f"- 证据{n}：飞书导出 — {cat}（{items[0].file} 等，共 {len(items)} 条命中）")
        n += 1

    lines.extend(
        [
            "",
            "## 时间线（请人工核对日期后填入起诉状）",
            "",
            "```",
            "YYYY-MM-DD  [来源文件]  事件摘要",
            "```",
            "",
            "---",
            "由 china-labor-separation/scripts/lark_evidence.py 生成",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze Lark export folder for labor evidence.")
    parser.add_argument("--dir", default="./lark_export", help="Export directory")
    parser.add_argument("-o", "--output", default=None, help="Report path (default: <dir>/_evidence_report.md)")
    args = parser.parse_args()

    root = Path(args.dir).expanduser().resolve()
    if not root.is_dir():
        print(f"[错误] 目录不存在: {root}", file=sys.stderr)
        print("请创建目录并放入飞书导出的 txt/md/json，参见 lark-collect.md", file=sys.stderr)
        return 1

    rep = scan_dir(root)
    out_path = Path(args.output) if args.output else root / "_evidence_report.md"
    out_path.write_text(render_markdown(rep, root), encoding="utf-8")
    print(f"已扫描 {rep.files_scanned} 个文件，命中 {len(rep.hits)} 条")
    print(f"报告: {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
