#!/usr/bin/env python3
"""
把本机 arch-jiagou 对齐到 GitHub origin（默认 main）。

分发契约：使用者必须用 git clone 安装本 skill（或 clone 后再软链到
~/.agents/skills/arch-jiagou）。zip 解压 / 无 .git 的拷贝无法自动对齐。

用法：
  python3 scaffold/update-skill.py              # 检查；若落后则 pull
  python3 scaffold/update-skill.py --check      # 只检查，落后退出码 2
  python3 scaffold/update-skill.py --pull       # 强制尝试 pull（同默认）
  python3 scaffold/update-skill.py --json       # 机器可读一行 JSON

退出码：
  0  已是最新，或 pull 成功
  1  环境/仓库错误（非 git、无 origin、有冲突脏改等）
  2  --check 模式下检测到落后于远程
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REMOTE = "origin"
DEFAULT_BRANCH = "main"


def run(args: list[str], *, check: bool = False) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=SKILL_ROOT,
        text=True,
        capture_output=True,
        check=check,
    )


def die(msg: str, code: int = 1) -> None:
    print(f"错误: {msg}", file=sys.stderr)
    sys.exit(code)


def ensure_git_clone() -> None:
    if not (SKILL_ROOT / ".git").exists():
        die(
            f"{SKILL_ROOT} 不是 git 仓库。\n"
            "请按 README「安装与更新」用 git clone 安装，例如：\n"
            "  git clone https://github.com/zenglulu881206/arch-jiagou.git "
            "~/.agents/skills/arch-jiagou"
        )


def git_out(args: list[str]) -> str:
    p = run(["git", *args])
    if p.returncode != 0:
        die(p.stderr.strip() or p.stdout.strip() or f"git {' '.join(args)} 失败")
    return (p.stdout or "").strip()


def remote_url(remote: str) -> str:
    p = run(["git", "remote", "get-url", remote])
    if p.returncode != 0:
        die(f"缺少 remote「{remote}」。请确认 clone 自 GitHub 官方仓。")
    return p.stdout.strip()


def dirty_paths() -> list[str]:
    p = run(["git", "status", "--porcelain"])
    if p.returncode != 0:
        die(p.stderr.strip() or "git status 失败")
    lines = [ln for ln in (p.stdout or "").splitlines() if ln.strip()]
    return lines


def main() -> None:
    ap = argparse.ArgumentParser(description="对齐 arch-jiagou 到 GitHub")
    ap.add_argument("--check", action="store_true", help="只检查是否落后，不 pull")
    ap.add_argument("--pull", action="store_true", help="检查后若落后则 pull（默认行为）")
    ap.add_argument("--remote", default=DEFAULT_REMOTE)
    ap.add_argument("--branch", default=DEFAULT_BRANCH)
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument(
        "--allow-dirty",
        action="store_true",
        help="工作区有未提交改动时仍允许 pull（默认拒绝，防覆盖使用者本地改 skill）",
    )
    args = ap.parse_args()
    do_pull = not args.check  # 默认 pull；--check 则只查

    ensure_git_clone()
    url = remote_url(args.remote)
    local = git_out(["rev-parse", "HEAD"])
    local_short = local[:7]
    branch = git_out(["rev-parse", "--abbrev-ref", "HEAD"])

    fetch = run(["git", "fetch", args.remote, args.branch])
    if fetch.returncode != 0:
        die(
            "git fetch 失败（网络或权限）。\n"
            f"{fetch.stderr.strip() or fetch.stdout.strip()}"
        )

    remote_ref = f"{args.remote}/{args.branch}"
    # 远程分支是否存在
    p_ref = run(["git", "rev-parse", "--verify", remote_ref])
    if p_ref.returncode != 0:
        die(f"找不到 {remote_ref}，请确认默认分支为 {args.branch}")
    remote_sha = p_ref.stdout.strip()
    remote_short = remote_sha[:7]

    behind = git_out(["rev-list", "--count", f"HEAD..{remote_ref}"])
    ahead = git_out(["rev-list", "--count", f"{remote_ref}..HEAD"])
    behind_n = int(behind or "0")
    ahead_n = int(ahead or "0")
    dirty = dirty_paths()

    payload = {
        "skill_root": str(SKILL_ROOT),
        "remote": args.remote,
        "remote_url": url,
        "branch": branch,
        "track": remote_ref,
        "local": local,
        "local_short": local_short,
        "remote_sha": remote_sha,
        "remote_short": remote_short,
        "behind": behind_n,
        "ahead": ahead_n,
        "dirty": len(dirty),
        "up_to_date": behind_n == 0,
        "pulled": False,
    }

    def emit(msg: str) -> None:
        if not args.json:
            print(msg)

    emit(f"arch-jiagou @ {SKILL_ROOT}")
    emit(f"  remote: {url}")
    emit(f"  local:  {local_short} ({branch})  remote: {remote_short} ({remote_ref})")
    emit(f"  behind: {behind_n}  ahead: {ahead_n}  dirty: {len(dirty)}")

    if behind_n == 0:
        emit("已与 GitHub 对齐。")
        if args.json:
            print(json.dumps(payload, ensure_ascii=False))
        sys.exit(0)

    emit(f"落后 GitHub {behind_n} 个提交。")

    if args.check:
        emit("（--check）未执行 pull。运行：python3 scaffold/update-skill.py")
        if args.json:
            print(json.dumps(payload, ensure_ascii=False))
        sys.exit(2)

    if dirty and not args.allow_dirty:
        die(
            "工作区有未提交改动，拒绝自动 pull，以免覆盖。\n"
            "请先自行处理本地修改，或显式加 --allow-dirty（风险自负）。\n"
            + "\n".join(dirty[:20])
        )

    if ahead_n > 0:
        die(
            f"本地比 {remote_ref} 超前 {ahead_n} 提交。\n"
            "自动对齐只支持 fast-forward。请人工 rebase/merge 或改跟官方仓。"
        )

    pull = run(["git", "merge", "--ff-only", remote_ref])
    if pull.returncode != 0:
        die(pull.stderr.strip() or pull.stdout.strip() or "fast-forward 失败")

    new_local = git_out(["rev-parse", "HEAD"])
    payload["pulled"] = True
    payload["local"] = new_local
    payload["local_short"] = new_local[:7]
    payload["behind"] = 0
    payload["up_to_date"] = True
    emit(f"已更新：{local_short} → {new_local[:7]}")
    emit("提示：伴生 skill 若有变更，可再跑 scaffold/install-companion-skills.sh")

    if args.json:
        print(json.dumps(payload, ensure_ascii=False))
    sys.exit(0)


if __name__ == "__main__":
    main()
