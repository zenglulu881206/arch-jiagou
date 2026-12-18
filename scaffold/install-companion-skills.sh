#!/usr/bin/env bash
# 安装 arch-jiagou 默认伴生 skills，并链到本机 Agent 可见目录。
# 用法:
#   bash scaffold/install-companion-skills.sh
#   bash scaffold/install-companion-skills.sh --with-recommended
#   bash scaffold/install-companion-skills.sh --check-only
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOME_DIR="${HOME:-}"
AGENTS_SKILLS="${HOME_DIR}/.agents/skills"
CLAUDE_SKILLS="${HOME_DIR}/.claude/skills"
CODEX_SKILLS="${HOME_DIR}/.codex/skills"
WITH_REC=0
CHECK_ONLY=0

for arg in "$@"; do
  case "$arg" in
    --with-recommended) WITH_REC=1 ;;
    --check-only) CHECK_ONLY=1 ;;
    -h|--help)
      sed -n '2,8p' "$0"
      exit 0
      ;;
    *)
      echo "未知参数: $arg" >&2
      exit 2
      ;;
  esac
done

log() { printf '%s\n' "$*"; }
die() { echo "错误: $*" >&2; exit 1; }

[[ -n "$HOME_DIR" ]] || die "HOME 未设置"
mkdir -p "$AGENTS_SKILLS"

link_skill() {
  # link_skill <src_dir> <name>
  local src="$1" name="$2" dest
  [[ -f "${src}/SKILL.md" ]] || die "缺少 ${src}/SKILL.md"
  for dest in \
    "${AGENTS_SKILLS}/${name}" \
    "${CLAUDE_SKILLS}/${name}" \
    "${CODEX_SKILLS}/${name}"
  do
    local parent
    parent="$(dirname "$dest")"
    [[ -d "$parent" ]] || continue
    if [[ -L "$dest" || -e "$dest" ]]; then
      if [[ -L "$dest" ]]; then
        local cur
        cur="$(readlink "$dest" || true)"
        if [[ ! -f "${dest}/SKILL.md" ]]; then
          log "修复断链 ${dest} (was -> ${cur})"
          rm -f "$dest"
        elif [[ "$(cd "$dest" && pwd -P)" == "$(cd "$src" && pwd -P)" ]]; then
          continue
        else
          # 已有可用安装，不覆盖
          continue
        fi
      else
        [[ -f "${dest}/SKILL.md" ]] && continue
      fi
    fi
    ln -s "$src" "$dest"
    log "链接 ${dest} -> ${src}"
  done
}

ensure_ponytail() {
  local src="${ROOT}/companion/ponytail"
  [[ -f "${src}/SKILL.md" ]] || die "仓库缺少 companion/ponytail/SKILL.md"
  link_skill "$src" "ponytail"
}

ensure_ui_skill_router() {
  local src="${ROOT}/companion/ui-skill-router"
  [[ -f "${src}/SKILL.md" ]] || die "仓库缺少 companion/ui-skill-router/SKILL.md"
  link_skill "$src" "ui-skill-router"
}

skills_add() {
  # skills_add <package@skill>
  local pkg="$1"
  if ! command -v skills >/dev/null 2>&1; then
    log "警告: 无 skills CLI，跳过 ${pkg}（可: npm i -g skills）"
    return 0
  fi
  log "skills add ${pkg} -g -y"
  # 尽量装到所有已知 agent；失败不阻断后续
  skills add "$pkg" -g -y -a '*' 2>/dev/null \
    || skills add "$pkg" -g -y \
    || log "警告: 安装失败 ${pkg}"
}

install_required_via_cli() {
  skills_add "mattpocock/skills@grill-me"
  skills_add "mattpocock/skills@grilling"
  skills_add "mattpocock/skills@codebase-design"
  skills_add "vercel-labs/skills@find-skills"
  skills_add "multica-ai/andrej-karpathy-skills@karpathy-guidelines"
}

install_recommended_via_cli() {
  skills_add "mattpocock/skills@grill-with-docs"
  skills_add "mattpocock/skills@domain-modeling"
  skills_add "mattpocock/skills@diagnosing-bugs"
  skills_add "mattpocock/skills@prototype"
  skills_add "vercel-labs/agent-skills@vercel-react-best-practices"
  skills_add "vercel-labs/agent-skills@vercel-composition-patterns"
}

# 若 CLI 把技能装到深层路径，再链一份到 ~/.agents/skills 供 Cursor 发现
relink_from_mattpocock() {
  local repo="${HOME_DIR}/.agents/repos/github.com/mattpocock/skills"
  [[ -d "$repo" ]] || return 0
  local name src
  for name in grill-me grilling codebase-design grill-with-docs domain-modeling diagnosing-bugs prototype; do
    src="$(find "$repo" -type d -name "$name" 2>/dev/null | while read -r d; do
      [[ -f "${d}/SKILL.md" ]] && echo "$d" && break
    done)"
    [[ -n "$src" ]] || continue
    link_skill "$src" "$name"
  done
}

relink_find_skills() {
  local repo="${HOME_DIR}/.agents/repos/github.com/vercel-labs/skills"
  local src="${repo}/skills/find-skills"
  [[ -f "${src}/SKILL.md" ]] && link_skill "$src" "find-skills"
}

relink_karpathy() {
  local base="${HOME_DIR}/.agents/repos/github.com/multica-ai/andrej-karpathy-skills"
  local src
  src="$(find "$base" -type d -name 'karpathy-guidelines' 2>/dev/null | head -1)"
  [[ -n "$src" && -f "${src}/SKILL.md" ]] && link_skill "$src" "karpathy-guidelines"
}

relink_arch() {
  link_skill "$ROOT" "arch-jiagou"
}

if [[ "$CHECK_ONLY" -eq 1 ]]; then
  python3 "${ROOT}/scaffold/check-companion-skills.py" $([[ "$WITH_REC" -eq 1 ]] && echo --with-recommended)
  exit $?
fi

log "== 安装伴生 skills =="
ensure_ponytail
# 本仓库自带 companion：零网络成本，默认链接；check 仍标 recommended（缺则 WARN）
ensure_ui_skill_router
relink_arch
install_required_via_cli
relink_from_mattpocock
relink_find_skills
relink_karpathy

if [[ "$WITH_REC" -eq 1 ]]; then
  log "== 推荐包 =="
  install_recommended_via_cli
  relink_from_mattpocock
fi

log "== 自检 =="
python3 "${ROOT}/scaffold/check-companion-skills.py" $([[ "$WITH_REC" -eq 1 ]] && echo --with-recommended)
log "完成。说明见 ${ROOT}/companion-skills.md"
