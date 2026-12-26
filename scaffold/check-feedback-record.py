#!/usr/bin/env python3
"""检查项目反馈沉淀记录是否包含事实、根因、复验和经验归属。"""
import argparse
import sys
from pathlib import Path


REQUIRED = (
    "## 记录信息",
    "## 原始要求或验收口径",
    "## 观察结果与证据位置",
    "## 根因判断",
    "## 修复或处置",
    "## 复验结果",
    "## 经验归属",
    "## 关闭说明",
)


def main():
    parser = argparse.ArgumentParser(description="检查反馈沉淀记录的结构")
    parser.add_argument("--root", default=".", help="项目根目录")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    folder = root / "log/反馈沉淀"
    if not folder.exists():
        print("未发现 log/反馈沉淀，当前项目没有反馈记录")
        return 0

    failures = []
    for path in sorted(folder.glob("*.md")):
        if path.name in {"README.md", "记录模板.md"}:
            continue
        text = path.read_text(encoding="utf-8")
        missing = [heading for heading in REQUIRED if heading not in text]
        if missing:
            failures.append(f"{path.relative_to(root)} 缺少 " + ", ".join(missing))
        if "{{" in text or "TODO" in text:
            failures.append(f"{path.relative_to(root)} 仍有占位或 TODO")
    if failures:
        print("反馈沉淀记录检查失败")
        print("\n".join(failures))
        return 1
    print("反馈沉淀记录检查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
