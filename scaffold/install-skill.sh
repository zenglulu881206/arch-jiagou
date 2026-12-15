#!/usr/bin/env bash
# 首次安装 arch-jiagou（git clone + 常见 Agent 目录软链）
# 用法: bash install-skill.sh [目标目录，默认 ~/.agents/skills/arch-jiagou]
set -euo pipefail

REPO="${ARCH_JIAGOU_REPO:-https://github.com/zenglulu881206/arch-jiagou.git}"
DEST="${1:-${HOME}/.agents/skills/arch-jiagou}"

mkdir -p "$(dirname "$DEST")"

if [[ -d "${DEST}/.git" ]]; then
  echo "已存在 git 安装: $DEST"
  echo "对齐官方: python3 \"$DEST/scaffold/update-skill.py\""
else
  if [[ -e "$DEST" ]]; then
    echo "错误: $DEST 已存在但不是 git 仓库。请改名/删掉后重装，或手动 git init 并加 origin。" >&2
    exit 1
  fi
  git clone "$REPO" "$DEST"
fi

for parent in "${HOME}/.agents/skills" "${HOME}/.claude/skills" "${HOME}/.codex/skills" "${HOME}/.cursor/skills"; do
  [[ -d "$parent" ]] || mkdir -p "$parent" 2>/dev/null || continue
  link="${parent}/arch-jiagou"
  if [[ "$(cd "$parent" && pwd -P)" == "$(cd "$(dirname "$DEST")" && pwd -P)" ]] && [[ "$(basename "$DEST")" == "arch-jiagou" ]]; then
    # DEST 已在该 parent 下，无需自链
    continue
  fi
  if [[ -L "$link" || -e "$link" ]]; then
    if [[ -L "$link" ]] && [[ "$(cd "$link" && pwd -P 2>/dev/null)" == "$(cd "$DEST" && pwd -P)" ]]; then
      continue
    fi
    echo "跳过已有: $link"
    continue
  fi
  ln -sfn "$DEST" "$link"
  echo "已链接: $link -> $DEST"
done

python3 "$DEST/scaffold/update-skill.py" --check || true
echo "安装完成。日常更新: python3 \"$DEST/scaffold/update-skill.py\""
echo "伴生 skills: bash \"$DEST/scaffold/install-companion-skills.sh\""
