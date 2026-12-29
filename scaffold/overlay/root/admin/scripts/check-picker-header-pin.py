#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""选择器 / 选择池 / 可滚清单表头固定——静态硬闸（可移植模板）。

口径：
1. 模板里 class 含 PICKER_TABLE_CLASS 的表，紧随的登记表标签必须写 HEIGHT_ATTR。
   Vue + Element Plus 默认：picker-table + el-table + height="100%"。
   库据此把表头留在表顶、只滚表体。禁止写死像素高度凑滚动。
2. 树形/自定义清单：若项目登记了 TREE_HEAD_CSS 与 TREE_HEAD_CLASS，
   表头 sticky 只认该共用 css；业务页禁止再写 position: sticky。
   未登记或文件尚不存在时跳过本项（绿场尚未建树表）。
3. 前端源码目录不存在、或尚未出现登记类名时，对应项跳过。

项目落地后只改下方常量，与前端 AGENT 登记保持一致。禁止把某一业务树组件名写进本模板默认值。

用法：
  python3 admin/scripts/check-picker-header-pin.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# 项目登记：前端源码根（相对仓库根）。按顺序找第一个存在的目录。
FE_SRC_CANDIDATES = ("vue/src", "web/src", "frontend/src")
# 项目登记：选择器表壳类名、表标签、定高属性。
PICKER_TABLE_CLASS = "picker-table"
TABLE_TAG = "el-table"
HEIGHT_ATTR_RE = re.compile(r"""(?:^|[\s])height\s*=\s*(["'])100%\1""")
# 项目登记：树表头共用 css 与类名。None 表示尚未建树表，跳过。
TREE_HEAD_CSS = None  # 例: "vue/src/styles/tree-list.css"
TREE_HEAD_CLASS = None  # 例: "tree-list-head"


def _fe_src() -> Path | None:
    for rel in FE_SRC_CANDIDATES:
        path = ROOT / rel
        if path.is_dir():
            return path
    return None


def _opening_tag_end(text: str, start: int) -> int | None:
    """返回从 start（'<'）起、开标签结束的 '>' 下标。跳过引号和箭头函数里的 '>'。"""
    in_single = False
    in_double = False
    i = start
    while i < len(text):
        ch = text[i]
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == ">" and not in_single and not in_double:
            if i > 0 and text[i - 1] == "=":
                i += 1
                continue
            return i
        i += 1
    return None


def _line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def check_picker_tables(vue_root: Path) -> list[str]:
    problems: list[str] = []
    class_re = re.compile(
        rf"""class\s*=\s*(["'])([^"']*\b{re.escape(PICKER_TABLE_CLASS)}\b[^"']*)\1"""
    )
    table_re = re.compile(rf"<{re.escape(TABLE_TAG)}\b")
    sticky_re = None
    if TREE_HEAD_CLASS:
        sticky_re = re.compile(
            rf"{re.escape(TREE_HEAD_CLASS)}[\s\S]{{0,500}}position\s*:\s*sticky"
            rf"|position\s*:\s*sticky[\s\S]{{0,500}}{re.escape(TREE_HEAD_CLASS)}"
        )
    for path in sorted(vue_root.rglob("*.vue")):
        if "backup" in path.parts or "log" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for match in class_re.finditer(text):
            tag_start = None
            lt = text.rfind("<", 0, match.start())
            if lt >= 0:
                own_end = _opening_tag_end(text, lt)
                if own_end is not None and own_end > match.start():
                    opening = text[lt:own_end]
                    if opening.startswith(f"<{TABLE_TAG}") and (
                        len(opening) == len(TABLE_TAG) + 1
                        or opening[len(TABLE_TAG) + 1] in " \t\n\r/>"
                    ):
                        tag_start = lt
            if tag_start is None:
                window = text[match.end() : match.end() + 4000]
                table = table_re.search(window)
                if not table:
                    problems.append(
                        f"{rel}:{_line_of(text, match.start())}: "
                        f"{PICKER_TABLE_CLASS} 后未见 {TABLE_TAG}"
                    )
                    continue
                tag_start = match.end() + table.start()
            tag_end = _opening_tag_end(text, tag_start)
            if tag_end is None:
                problems.append(
                    f"{rel}:{_line_of(text, tag_start)}: {TABLE_TAG} 开标签未闭合"
                )
                continue
            attrs = text[tag_start:tag_end]
            if not HEIGHT_ATTR_RE.search(attrs):
                problems.append(
                    f"{rel}:{_line_of(text, tag_start)}: "
                    f'选择器表须 height="100%"（或项目登记的等价定高），表头才会留在表顶'
                )
        if sticky_re and sticky_re.search(text):
            problems.append(
                f"{rel}: 禁止页面再给 .{TREE_HEAD_CLASS} 写 position:sticky，"
                f"表头固定只认 {TREE_HEAD_CSS}"
            )
    return problems


def check_shared_tree_head() -> list[str]:
    if not TREE_HEAD_CSS or not TREE_HEAD_CLASS:
        return []
    css_path = ROOT / TREE_HEAD_CSS
    if not css_path.is_file():
        return []
    text = css_path.read_text(encoding="utf-8")
    block = re.search(rf"\.{re.escape(TREE_HEAD_CLASS)}\s*\{{([^}}]*)\}}", text)
    if not block:
        return [f"{TREE_HEAD_CSS} 缺少 .{TREE_HEAD_CLASS}"]
    body = block.group(1)
    problems: list[str] = []
    if not re.search(r"position\s*:\s*sticky\s*;", body):
        problems.append(f"{TREE_HEAD_CSS} .{TREE_HEAD_CLASS} 必须 position: sticky")
    if not re.search(r"top\s*:\s*0\s*;", body):
        problems.append(f"{TREE_HEAD_CSS} .{TREE_HEAD_CLASS} 必须 top: 0")
    if "background" not in body:
        problems.append(f"{TREE_HEAD_CSS} .{TREE_HEAD_CLASS} 必须有不透明背景，避免行文透出")
    return problems


def main() -> int:
    vue_root = _fe_src()
    problems = check_shared_tree_head()
    if vue_root is not None:
        problems += check_picker_tables(vue_root)
    if problems:
        print("check-picker-header-pin: FAIL")
        for item in problems:
            print(f"  - {item}")
        return 1
    print("check-picker-header-pin: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
