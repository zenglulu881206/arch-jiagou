#!/usr/bin/env bash
# 多 Agent / 会话结束时核对定稿锁；命中定稿路径且无有效解锁则 followup 要求先解锁或撤回。
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
input="$(cat || true)"

if ! python3 "$ROOT/admin/scripts/check-sealed-locks.py" >/tmp/xterp-sealed-locks-check.out 2>/tmp/xterp-sealed-locks-check.err; then
  detail="$(tr '\n' ' ' </tmp/xterp-sealed-locks-check.err | head -c 800)"
  printf '%s\n' "{\"followup_message\":\"定稿锁硬闸失败，须先请用户明示解锁或撤回对定稿路径的改动（勿标完成）：${detail} 命令：python3 admin/scripts/check-sealed-locks.py\"}"
  exit 0
fi

printf '%s\n' '{}'
exit 0
