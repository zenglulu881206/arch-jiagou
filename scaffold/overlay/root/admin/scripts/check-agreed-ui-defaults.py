#!/usr/bin/env python3
"""
已定案交互 / UI 默认值静态闸门（可移植模板）。

用途：防止后序 Agent 或大段粘贴把已定案默认可观察行为盖回。
用法：python3 admin/scripts/check-agreed-ui-defaults.py
       或在前端 package.json 挂 "check:ui-defaults"

登记规则：每条是 (相对仓库根的文件路径, 必须出现的子串, 说明)。
禁止登记业务模块专属词表进 skill；项目自己的定案在本文件追加。

绿场默认检查全局样式基底；有定案交互后在 RULES 追加。
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# (path, needle, label)
RULES: list[tuple[str, str, str]] = [
    (
        "vue/src/styles/index.css",
        "margin: 0",
        "全局基底：html/body/#app 须重置 margin（P-UI-01）",
    ),
    (
        "vue/src/styles/index.css",
        "scrollbar-gutter",
        "全局基底：html 须 scrollbar-gutter: stable（P-UI-02）",
    ),
]


def main() -> int:
    failures: list[str] = []
    for rel, needle, label in RULES:
        path = ROOT / rel
        if not path.exists():
            # 无对应前端栈时跳过该条（轻后端等可删 RULES 或改路径）
            if rel.startswith("vue/") and not (ROOT / "vue").exists():
                continue
            failures.append(f"[缺失] {rel} — {label}")
            continue
        text = path.read_text(encoding="utf-8")
        if needle not in text:
            failures.append(f"[回潮] {rel} 未找到 `{needle}` — {label}")
    if failures:
        print("check-agreed-ui-defaults 失败：")
        for line in failures:
            print(" ", line)
        return 1
    print(f"check-agreed-ui-defaults 通过（{len(RULES)} 条登记）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
