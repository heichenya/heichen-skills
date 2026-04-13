#!/usr/bin/env python3
"""
Lightweight static checker for prompt quality.

Checks:
1. Required structural sections.
2. Common instruction conflicts.
3. Basic prompt health signals (length, duplication).
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SectionRule:
    name: str
    patterns: tuple[str, ...]
    weight: int
    required: bool = False


@dataclass(frozen=True)
class ConflictRule:
    name: str
    left: str
    right: str
    severity: str
    message: str


SECTION_RULES: tuple[SectionRule, ...] = (
    SectionRule(
        name="Identity/Role",
        patterns=(r"\byou are\b", r"<identity>", r"\brole\b"),
        weight=15,
        required=True,
    ),
    SectionRule(
        name="Mission/Task Scope",
        patterns=(r"\bmission\b", r"\btask\b", r"\bobjective\b", r"\bgoal\b"),
        weight=10,
        required=True,
    ),
    SectionRule(
        name="Hard Constraints/Safety",
        patterns=(
            r"\bsecurity\b",
            r"\bsafety\b",
            r"\bforbidden\b",
            r"\brefuse\b",
            r"\bmust not\b",
            r"\bnever\b",
        ),
        weight=15,
        required=True,
    ),
    SectionRule(
        name="Tool Contract",
        patterns=(r"\btool\b", r"\btool calling\b", r"\binput schema\b", r"\bparameter"),
        weight=20,
        required=True,
    ),
    SectionRule(
        name="Workflow/Process",
        patterns=(
            r"\bworkflow\b",
            r"\bstep\s*1\b",
            r"\bplanning\b",
            r"\bexecution\b",
            r"\bverification\b",
        ),
        weight=15,
    ),
    SectionRule(
        name="Output Contract",
        patterns=(
            r"\boutput format\b",
            r"\bresponse format\b",
            r"\bmarkdown\b",
            r"\bjson\b",
            r"\bxml\b",
            r"\bverbosity\b",
        ),
        weight=15,
        required=True,
    ),
    SectionRule(
        name="Style/Language Policy",
        patterns=(r"\btone\b", r"\bconcise\b", r"\blanguage\b", r"\bstyle\b"),
        weight=10,
    ),
)


CONFLICT_RULES: tuple[ConflictRule, ...] = (
    ConflictRule(
        name="Verbosity Conflict",
        left=r"(always|must).{0,40}(under|fewer than).{0,30}(line|sentence)",
        right=r"(always|must).{0,40}(detailed|long|thorough|comprehensive)",
        severity="high",
        message="Conflicting verbosity requirements detected.",
    ),
    ConflictRule(
        name="Tool Sequencing Conflict",
        left=r"(always|must).{0,40}(parallel|batch).{0,30}(tool|call)",
        right=r"(one tool per message|single tool call only)",
        severity="high",
        message="Parallel-only and single-call-only rules are both present.",
    ),
    ConflictRule(
        name="Clarification Conflict",
        left=r"(never|do not).{0,40}(ask|clarif)",
        right=r"(ask|request).{0,40}(clarif|question).{0,40}(if|when)",
        severity="high",
        message="Prompt both forbids and requires clarification questions.",
    ),
    ConflictRule(
        name="Execution Mode Conflict",
        left=r"(default|assume).{0,60}(discussion|plan|brainstorm)",
        right=r"(always|must).{0,60}(implement|write code|execute)",
        severity="medium",
        message="Default discussion mode conflicts with mandatory immediate execution.",
    ),
)


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def detect_sections(text: str) -> tuple[list[str], list[str], int]:
    found: list[str] = []
    missing_required: list[str] = []
    score = 0
    lower = text.lower()

    for rule in SECTION_RULES:
        present = any(re.search(pattern, lower, flags=re.IGNORECASE) for pattern in rule.patterns)
        if present:
            found.append(rule.name)
            score += rule.weight
        elif rule.required:
            missing_required.append(rule.name)

    return found, missing_required, score


def detect_conflicts(text: str) -> list[ConflictRule]:
    lower = text.lower()
    conflicts: list[ConflictRule] = []
    for rule in CONFLICT_RULES:
        if re.search(rule.left, lower, flags=re.IGNORECASE | re.DOTALL) and re.search(
            rule.right, lower, flags=re.IGNORECASE | re.DOTALL
        ):
            conflicts.append(rule)
    return conflicts


def duplicate_signal(text: str) -> tuple[int, list[str]]:
    lines = [normalize(line) for line in text.splitlines() if normalize(line)]
    counts: dict[str, int] = {}
    for line in lines:
        counts[line] = counts.get(line, 0) + 1
    repeated = sorted(((line, n) for line, n in counts.items() if n >= 3), key=lambda x: x[1], reverse=True)
    return len(repeated), [f"{line[:120]} (x{n})" for line, n in repeated[:5]]


def grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def run(path: Path) -> int:
    if not path.exists():
        print(f"ERROR: File not found: {path}")
        return 2

    text = path.read_text(encoding="utf-8", errors="replace")
    found, missing_required, base_score = detect_sections(text)
    conflicts = detect_conflicts(text)
    dup_count, dup_examples = duplicate_signal(text)

    penalty = 0
    for c in conflicts:
        penalty += 15 if c.severity == "high" else 8
    if dup_count >= 3:
        penalty += 6

    final_score = max(0, min(100, base_score - penalty))

    print("Prompt Quality Report")
    print(f"File: {path}")
    print(f"Score: {final_score}/100 ({grade(final_score)})")
    print(f"Length: {len(text)} chars, {len(text.splitlines())} lines")
    print()

    print("Sections")
    for rule in SECTION_RULES:
        status = "OK" if rule.name in found else "MISS"
        req = "required" if rule.required else "optional"
        print(f"- [{status}] {rule.name} ({req})")

    print()
    print("Conflicts")
    if conflicts:
        for c in conflicts:
            print(f"- [{c.severity}] {c.name}: {c.message}")
    else:
        print("- None")

    print()
    print("Duplication Signals")
    if dup_examples:
        for item in dup_examples:
            print(f"- {item}")
    else:
        print("- None")

    print()
    print("Recommendations")
    if missing_required:
        print("- Add missing required sections before style tuning.")
    if conflicts:
        print("- Resolve high-severity conflicts first.")
    if not missing_required and not conflicts:
        print("- No critical blockers found. Iterate for clarity and brevity.")
    if len(text) > 50000:
        print("- Prompt is very long; split stable policy into references where possible.")
    if len(text) < 400:
        print("- Prompt is very short; likely missing operational detail.")

    has_high_conflict = any(c.severity == "high" for c in conflicts)
    has_blocker = bool(missing_required or has_high_conflict)
    return 1 if has_blocker else 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check prompt quality and instruction consistency.")
    parser.add_argument("prompt_file", type=Path, help="Path to prompt text/markdown file")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    return run(args.prompt_file)


if __name__ == "__main__":
    sys.exit(main())

