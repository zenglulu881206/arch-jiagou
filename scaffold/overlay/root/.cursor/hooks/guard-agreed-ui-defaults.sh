#!/usr/bin/env bash
# 多 Agent / 会话结束时核对已定案界面默认值；失败则 followup 要求先修回归。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
input="$(cat || true)"

if ! python3 "$ROOT/admin/scripts/check-agreed-ui-defaults.py" >/tmp/arch-ui-defaults-check.out 2>/tmp/arch-ui-defaults-check.err; then
  detail="$(tr '\n' ' ' </tmp/arch-ui-defaults-check.err | head -c 800)"
  printf '%s\n' "{\"followup_message\":\"已定案界面默认值闸门失败，须先修复再继续（勿标完成）：${detail} 命令：python3 admin/scripts/check-agreed-ui-defaults.py\"}"
  exit 0
fi

printf '%s\n' '{}'
exit 0
