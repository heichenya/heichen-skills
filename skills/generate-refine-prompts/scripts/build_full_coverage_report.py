#!/usr/bin/env python3
"""
Build a full-coverage prompt philosophy report from a corpus of prompt/tool files.

Usage:
  python3 scripts/build_full_coverage_report.py --out references/full-coverage.md <dir1> <dir2> ...
"""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


MODAL_RE = re.compile(r"\b(MUST|NEVER|ALWAYS|IMPORTANT|CRITICAL)\b", re.IGNORECASE)
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+")
TAG_RE = re.compile(r"^\s*<[^/!?][^>]*>\s*$")

AXES = {
    "boundary": re.compile(r"\b(you are|identity|role|mission|scope)\b", re.IGNORECASE),
    "tools": re.compile(r"\b(tool|function call|schema|parameter|input_schema)\b", re.IGNORECASE),
    "safety": re.compile(r"\b(safety|security|refuse|forbidden|must not|never)\b", re.IGNORECASE),
    "workflow": re.compile(r"\b(workflow|planning|execution|verification|step\s*1)\b", re.IGNORECASE),
    "output": re.compile(r"\b(output format|response format|markdown|json|xml|style)\b", re.IGNORECASE),
    "verification": re.compile(r"\b(test|lint|typecheck|validate|verification)\b", re.IGNORECASE),
}


@dataclass
class FileReport:
    path: Path
    lines: int
    chars: int
    headings: int
    tags: int
    modal_count: int
    axes: dict[str, int]
    inferred_profile: str
    tool_keys: list[str]


def infer_profile(axes: dict[str, int]) -> str:
    pairs = sorted(axes.items(), key=lambda x: x[1], reverse=True)
    top = [name for name, score in pairs if score > 0][:2]
    if not top:
        return "general"
    return "+".join(top)


def find_tool_keys(path: Path, text: str) -> list[str]:
    if path.suffix.lower() != ".json":
        return []
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return []
    if isinstance(data, dict):
        keys = [k for k in data.keys() if isinstance(k, str)]
        keys = [k for k in keys if "tool" in k.lower() or "-" in k or "_" in k]
        return keys[:8]
    if isinstance(data, list):
        keys = []
        for item in data:
            if isinstance(item, dict) and "name" in item and isinstance(item["name"], str):
                keys.append(item["name"])
            if len(keys) >= 8:
                break
        return keys
    return []


def analyze_file(path: Path) -> FileReport:
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    headings = sum(1 for line in lines if HEADING_RE.match(line))
    tags = sum(1 for line in lines if TAG_RE.match(line))
    modal_lines = [line.strip() for line in lines if MODAL_RE.search(line)]
    axes = {name: len(rx.findall(text)) for name, rx in AXES.items()}
    return FileReport(
        path=path,
        lines=len(lines),
        chars=len(text),
        headings=headings,
        tags=tags,
        modal_count=len(modal_lines),
        axes=axes,
        inferred_profile=infer_profile(axes),
        tool_keys=find_tool_keys(path, text),
    )


def synthesis_notes(report: FileReport) -> list[str]:
    notes: list[str] = []
    if report.axes["tools"] >= 20:
        notes.append("Strong tool-contract emphasis with detailed invocation policy.")
    if report.axes["safety"] >= 20:
        notes.append("High safety density; policy-first behavior likely dominates.")
    if report.axes["workflow"] >= 12:
        notes.append("Explicit staged workflow appears central to execution.")
    if report.axes["output"] >= 12:
        notes.append("Output formatting and response determinism are heavily specified.")
    if report.modal_count >= 40:
        notes.append("Directive-heavy style (many hard modal rules).")
    if report.headings >= 15:
        notes.append("Highly sectioned structure for navigability and control.")
    if report.tags >= 20:
        notes.append("Markup-driven protocol style (XML-like wrappers or structured tags).")
    if report.path.suffix.lower() == ".json" and report.tool_keys:
        notes.append("Schema-centric file; philosophy mostly encoded through tool definitions.")
    if not notes:
        notes.append("Balanced guidance with moderate constraints and broad flexibility.")
    return notes[:3]


def gather_files(roots: Iterable[Path]) -> list[Path]:
    files: list[Path] = []
    for root in roots:
        if root.is_file():
            files.append(root)
            continue
        if root.is_dir():
            files.extend([p for p in root.rglob("*") if p.is_file()])
    return sorted(set(files))


def render(report_name: str, reports: list[FileReport]) -> str:
    by_root: dict[str, list[FileReport]] = defaultdict(list)
    axis_total: dict[str, int] = defaultdict(int)
    for r in reports:
        root = r.path.parts[-3] if len(r.path.parts) >= 3 else r.path.parent.name
        by_root[root].append(r)
        for k, v in r.axes.items():
            axis_total[k] += v

    lines: list[str] = []
    lines.append(f"# {report_name}")
    lines.append("")
    lines.append("## Coverage Summary")
    lines.append("")
    lines.append(f"- Total files covered: **{len(reports)}**")
    lines.append(f"- Total lines covered: **{sum(r.lines for r in reports)}**")
    lines.append(f"- Total modal directives (MUST/NEVER/ALWAYS/IMPORTANT/CRITICAL): **{sum(r.modal_count for r in reports)}**")
    lines.append("")
    lines.append("| Axis | Total Hits |")
    lines.append("| --- | ---: |")
    for axis in sorted(axis_total.keys()):
        lines.append(f"| {axis} | {axis_total[axis]} |")
    lines.append("")
    lines.append("## File Inventory (100% Coverage)")
    lines.append("")
    lines.append("| File | Lines | Profile | Modal Rules |")
    lines.append("| --- | ---: | --- | ---: |")
    for r in reports:
        lines.append(f"| `{r.path}` | {r.lines} | `{r.inferred_profile}` | {r.modal_count} |")
    lines.append("")

    lines.append("## Per-File Philosophy Notes")
    lines.append("")
    for r in reports:
        lines.append(f"### `{r.path}`")
        lines.append(f"- Size: {r.lines} lines, {r.chars} chars")
        lines.append(f"- Structure: headings={r.headings}, xml-like-tags={r.tags}")
        lines.append(f"- Philosophy profile: `{r.inferred_profile}`")
        lines.append(
            "- Axis hits: "
            + ", ".join(f"{k}={v}" for k, v in sorted(r.axes.items(), key=lambda x: x[0]))
        )
        lines.append("- Synthesis notes:")
        for note in synthesis_notes(r):
            lines.append(f"  - {note}")
        if r.tool_keys:
            lines.append("- Tool/schema keys:")
            lines.append("  - " + ", ".join(r.tool_keys))
        lines.append("")

    lines.append("## How To Use This In Prompt Writing")
    lines.append("")
    lines.append("1. Start from identity + boundary constraints.")
    lines.append("2. Encode tool protocol explicitly with parameters and sequencing.")
    lines.append("3. Add workflow gates (plan/execute/verify) where tasks are complex.")
    lines.append("4. Make output contract deterministic (format, verbosity, citation rules).")
    lines.append("5. Resolve contradictions before adding style details.")
    lines.append("")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate full-coverage prompt philosophy report.")
    parser.add_argument("inputs", nargs="+", help="Input files/directories")
    parser.add_argument("--out", required=True, help="Output markdown path")
    parser.add_argument("--title", default="Full Coverage Prompt Philosophy Report", help="Report title")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    roots = [Path(p).expanduser().resolve() for p in args.inputs]
    out = Path(args.out).expanduser().resolve()
    files = gather_files(roots)
    reports = [analyze_file(p) for p in files]
    content = render(args.title, reports)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content + "\n", encoding="utf-8")
    print(f"[OK] report generated: {out}")
    print(f"[OK] files covered: {len(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
