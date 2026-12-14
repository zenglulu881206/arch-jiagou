#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""定稿锁硬闸（可移植模板）：工作区相对 HEAD 的改动若命中已定稿 paths，须有有效解锁且未越权。

失败则 exit 1。改码任务写后 / 完成审查必跑。
入锁与解锁须经用户（项目约定称呼）询问确认；唯一登记见 admin/sealed/registry.yaml。
禁止在本脚本写入业务模块专属词表；项目定稿条目只进 registry.yaml。

用法：
  python3 admin/scripts/check-sealed-locks.py
  或在前端 package.json 挂 "check:sealed-locks"
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "admin" / "sealed" / "registry.yaml"
UNLOCKS = ROOT / "admin" / "sealed" / "active-unlocks.yaml"


def _strip_comment(line: str) -> str:
    in_single = False
    in_double = False
    out: list[str] = []
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "'" and not in_double:
            in_single = not in_single
            out.append(ch)
        elif ch == '"' and not in_single:
            in_double = not in_double
            out.append(ch)
        elif ch == "#" and not in_single and not in_double:
            break
        else:
            out.append(ch)
        i += 1
    return "".join(out).rstrip()


def _parse_scalar(raw: str) -> str:
    s = raw.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1]
    return s


def load_entries_yaml(path: Path) -> list[dict[str, Any]]:
    """解析定稿锁用的最小 YAML：顶层 entries 为 map 列表（值为 str 或 list[str]）。"""
    if not path.is_file():
        raise FileNotFoundError(f"缺少 {path.relative_to(ROOT)}")
    text = path.read_text(encoding="utf-8")
    lines = [_strip_comment(ln) for ln in text.splitlines()]
    lines = [ln for ln in lines if ln.strip() != ""]

    entries: list[dict[str, Any]] = []
    i = 0
    n = len(lines)
    while i < n and not re.match(r"^entries\s*:", lines[i]):
        i += 1
    if i >= n:
        raise ValueError(f"{path.relative_to(ROOT)}: 缺少顶层 entries")

    rest = lines[i].split(":", 1)[1].strip()
    if rest == "[]":
        return []
    if rest != "":
        raise ValueError(f"{path.relative_to(ROOT)}: entries 须为列表或 []")

    i += 1
    current: dict[str, Any] | None = None
    list_key: str | None = None

    while i < n:
        line = lines[i]
        indent = len(line) - len(line.lstrip(" "))
        body = line.lstrip(" ")

        if indent == 0:
            raise ValueError(f"{path.relative_to(ROOT)}: 意外顶层行 {line!r}")

        # entries 下一级：缩进 2 的 "- ..."
        if indent == 2 and body.startswith("- "):
            if current is not None:
                entries.append(current)
            current = {}
            list_key = None
            item = body[2:].strip()
            if item and ":" in item:
                key, val = item.split(":", 1)
                key = key.strip()
                val = val.strip()
                if val == "[]":
                    current[key] = []
                    list_key = None
                elif val == "":
                    current[key] = []
                    list_key = key
                else:
                    current[key] = _parse_scalar(val)
                    list_key = None
            elif item:
                raise ValueError(f"{path.relative_to(ROOT)}: 无法解析列表项 {line!r}")
            i += 1
            continue

        if current is None:
            raise ValueError(f"{path.relative_to(ROOT)}: 列表项外出现字段 {line!r}")

        # 字段下的列表值：缩进 ≥4 的 "- value"
        if indent >= 4 and body.startswith("- "):
            if not list_key:
                raise ValueError(f"{path.relative_to(ROOT)}: 无所属字段的列表值 {line!r}")
            current.setdefault(list_key, [])
            if not isinstance(current[list_key], list):
                current[list_key] = []
            current[list_key].append(_parse_scalar(body[2:]))
            i += 1
            continue

        if indent >= 2 and ":" in body:
            key, val = body.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "[]":
                current[key] = []
                list_key = None
            elif val == "":
                current[key] = []
                list_key = key
            else:
                current[key] = _parse_scalar(val)
                list_key = None
            i += 1
            continue

        raise ValueError(f"{path.relative_to(ROOT)}: 无法解析 {line!r}")

    if current is not None:
        entries.append(current)
    return entries


def path_matches(changed: str, pattern: str) -> bool:
    """路径命中：精确相等、目录前缀、或单段 * glob（不含跨目录 **）。"""
    changed = changed.replace("\\", "/").lstrip("./")
    pattern = pattern.replace("\\", "/").lstrip("./")
    if not pattern:
        return False
    if "*" not in pattern:
        if changed == pattern:
            return True
        prefix = pattern if pattern.endswith("/") else pattern + "/"
        return changed.startswith(prefix) or changed == pattern.rstrip("/")
    # 仅支持单段 *（如 vue/src/views/sales/*/index.vue）
    if "**" in pattern or pattern.count("*") > 1:
        return False
    rx = (
        "^"
        + re.escape(pattern).replace(r"\*", r"[^/]*")
        + "$"
    )
    return re.match(rx, changed) is not None


def any_match(changed: str, patterns: list[str]) -> bool:
    return any(path_matches(changed, p) for p in patterns)


def git_changed_paths() -> list[str]:
    """相对 HEAD 的已跟踪改动 + 未跟踪文件（不含 .git）。"""
    cmds = [
        ["git", "diff", "--name-only", "HEAD"],
        ["git", "diff", "--name-only", "--cached"],
        ["git", "ls-files", "--others", "--exclude-standard"],
    ]
    found: set[str] = set()
    for cmd in cmds:
        try:
            proc = subprocess.run(
                cmd,
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
        except FileNotFoundError as exc:
            raise RuntimeError("本仓硬闸依赖 git，未找到 git 可执行文件") from exc
        if proc.returncode != 0:
            err = (proc.stderr or proc.stdout or "").strip()
            raise RuntimeError(f"git 命令失败 ({' '.join(cmd)}): {err or proc.returncode}")
        for line in proc.stdout.splitlines():
            p = line.strip().replace("\\", "/")
            if p:
                found.add(p)
    return sorted(found)


def normalize_paths(raw: Any) -> list[str]:
    if raw is None:
        return []
    if isinstance(raw, str):
        return [raw] if raw else []
    if isinstance(raw, list):
        return [str(x) for x in raw if str(x).strip()]
    return []


def main() -> int:
    try:
        sealed = load_entries_yaml(REGISTRY)
        unlocks = load_entries_yaml(UNLOCKS)
    except (FileNotFoundError, ValueError) as exc:
        print(f"定稿锁核对失败：{exc}", file=sys.stderr)
        return 1

    if not sealed:
        print("定稿锁核对通过（registry 无条目）。")
        return 0

    try:
        changed = git_changed_paths()
    except RuntimeError as exc:
        print(f"定稿锁核对失败：{exc}", file=sys.stderr)
        return 1

    unlock_by_id: dict[str, dict[str, Any]] = {}
    for u in unlocks:
        uid = str(u.get("id") or "").strip()
        if uid:
            unlock_by_id[uid] = u

    problems: list[str] = []
    for entry in sealed:
        sid = str(entry.get("id") or "").strip()
        title = str(entry.get("title") or sid or "?")
        paths = normalize_paths(entry.get("paths"))
        if not sid or not paths:
            problems.append(f"registry 条目缺 id 或 paths：{entry!r}")
            continue
        hit = [c for c in changed if any_match(c, paths)]
        if not hit:
            continue
        unlock = unlock_by_id.get(sid)
        if unlock is None:
            problems.append(
                f"定稿「{title}」（id={sid}）已锁定，但工作区改动命中且无有效解锁："
                + "、".join(hit)
            )
            continue
        allowed = normalize_paths(unlock.get("allowed_paths"))
        if not allowed:
            allowed = paths
        over = [c for c in hit if not any_match(c, allowed)]
        if over:
            problems.append(
                f"定稿「{title}」（id={sid}）有解锁，但下列路径超出本轮 allowed_paths："
                + "、".join(over)
            )

    if problems:
        print("定稿锁核对失败：", file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        print(
            "\n须先请用户明示解锁（询问范围后写入 admin/sealed/active-unlocks.yaml + log），"
            "禁止擅自改定稿路径。命令：python3 admin/scripts/check-sealed-locks.py",
            file=sys.stderr,
        )
        return 1

    print(f"定稿锁核对通过（{len(sealed)} 条定稿，工作区改动 {len(changed)} 个路径）。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
