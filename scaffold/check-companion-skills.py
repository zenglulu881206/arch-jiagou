#!/usr/bin/env python3
"""检查 arch-jiagou 默认伴生 skills 是否在本机真实可用（非断链）。

用法:
  python3 check-companion-skills.py
  python3 check-companion-skills.py --with-recommended
退出码 0 = 必装项全部可读；否则 1。
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

HOME = Path.home()
SKILL_ROOTS = [
    HOME / ".agents" / "skills",
    HOME / ".claude" / "skills",
    HOME / ".codex" / "skills",
    HOME / ".cursor" / "skills-cursor",
]

# (canonical_name, aliases for directory search)
REQUIRED = [
    ("ponytail", ("ponytail", "马尾辫")),
    ("grill-me", ("grill-me", "grillme")),
    ("grilling", ("grilling",)),
    ("find-skills", ("find-skills",)),
    ("karpathy-guidelines", ("karpathy-guidelines",)),
    ("codebase-design", ("codebase-design",)),
    ("arch-jiagou", ("arch-jiagou",)),
]

RECOMMENDED = [
    ("grill-with-docs", ("grill-with-docs",)),
    ("domain-modeling", ("domain-modeling",)),
    ("diagnosing-bugs", ("diagnosing-bugs",)),
    ("prototype", ("prototype",)),
    ("vercel-react-best-practices", ("vercel-react-best-practices",)),
    ("vercel-composition-patterns", ("vercel-composition-patterns",)),
    ("ui-skill-router", ("ui-skill-router", "UI路由")),
]


def resolve_skill(names: tuple[str, ...]) -> Path | None:
    """在已知 Agent skills 根下找可读 SKILL.md（跟随软链，拒绝断链）。"""
    for root in SKILL_ROOTS:
        if not root.is_dir():
            continue
        for name in names:
            cand = root / name / "SKILL.md"
            try:
                if cand.is_file() and cand.stat().st_size > 0:
                    # 断链：is_file 对坏链为 False；再保险读一眼
                    cand.read_text(encoding="utf-8", errors="replace")[:20]
                    return cand.resolve()
            except OSError:
                continue
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="检查默认伴生 skills 是否真实可用")
    parser.add_argument(
        "--with-recommended",
        action="store_true",
        help="同时检查推荐包（缺则警告，不单独因此失败）",
    )
    args = parser.parse_args()

    missing: list[str] = []
    print("== 伴生 skills 自检 ==")
    print("roots:", ", ".join(str(p) for p in SKILL_ROOTS if p.is_dir()) or "(无)")

    for canon, aliases in REQUIRED:
        hit = resolve_skill(aliases)
        if hit:
            print(f"  OK   {canon:28} -> {hit}")
        else:
            print(f"  MISS {canon}")
            missing.append(canon)

    if args.with_recommended:
        print("-- recommended --")
        for canon, aliases in RECOMMENDED:
            hit = resolve_skill(aliases)
            if hit:
                print(f"  OK   {canon:28} -> {hit}")
            else:
                print(f"  WARN {canon} (推荐未装)")

    if missing:
        skill_dir = Path(__file__).resolve().parents[1]
        print()
        print(f"缺 {len(missing)} 个必装: {', '.join(missing)}")
        print(f"修复: bash {skill_dir}/scaffold/install-companion-skills.sh")
        if any(m in missing for m in ("grill-me", "grilling", "ponytail")):
            print("提示: 可加 --with-recommended；详见 companion-skills.md")
        return 1

    print("必装项全部可读。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
