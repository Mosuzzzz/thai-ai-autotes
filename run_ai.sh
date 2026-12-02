#!/usr/bin/env bash
# ให้ AI ตัวใดก็ได้ทำ "งานหนึ่งรอบ" ตาม ai-tester-prompt.md
#   ./run_ai.sh codex          ใช้ Codex CLI
#   ./run_ai.sh claude         ใช้ Claude Code CLI
#   ./run_ai.sh <อื่น ๆ>        พิมพ์ Prompt ให้คัดลอกไปใช้กับ AI ตัวนั้นเอง
#   ./run_ai.sh codex 3        ทำ 3 รอบติดกัน
set -euo pipefail
cd "$(dirname "$0")"
AI="${1:?ระบุชื่อ AI เช่น codex หรือ claude}"
ROUNDS="${2:-1}"
HERE="$(pwd)"
# ที่อยู่บอต: BOT_REPO → ../thai-anti-scam-ai → ~/CloneProject/thai-anti-scam-ai
if [[ -z "${BOT_REPO:-}" ]]; then
  for cand in ../thai-anti-scam-ai "$HOME/CloneProject/thai-anti-scam-ai"; do
    [[ -d "$cand" ]] && { BOT_REPO="$cand"; break; }
  done
  BOT_REPO="${BOT_REPO:-../thai-anti-scam-ai}"
fi
BOT_REPO="${BOT_REPO/#\~/$HOME}"   # รองรับ "~/..." ที่อยู่ในเครื่องหมายคำพูด
REPO="$(cd "$BOT_REPO" 2>/dev/null && pwd)" || {
  echo "หาโฟลเดอร์บอตไม่เจอ: $BOT_REPO" >&2
  echo "ตั้งค่าด้วย: export BOT_REPO=/path/to/thai-anti-scam-ai" >&2
  exit 1
}
PROMPT="ชื่อของคุณในงานนี้คือ ${AI}
REPO = ${REPO}
$(cat ai-tester-prompt.md)"

for ((i = 1; i <= ROUNDS; i++)); do
  echo "=== ${AI} รอบที่ ${i}/${ROUNDS} ==="
  case "$AI" in
    codex)
      # sandbox workspace-write: เขียนได้เฉพาะโฟลเดอร์นี้
      printf '%s\n' "$PROMPT" | codex exec -C "$HERE" --skip-git-repo-check -s workspace-write -
      ;;
    claude)
      # เขียน/แก้ได้เฉพาะโฟลเดอร์นี้ อ่าน REPO ได้อย่างเดียว รันได้แค่ python3 -B กับ ls
      claude -p "$PROMPT" \
        --allowedTools "Read" "Glob" "Grep" "Write(./**)" "Edit(./**)" \
          "Read(/${REPO}/**)" "Bash(python3 -B *)" "Bash(ls *)" \
        --disallowedTools "Write(/${REPO}/**)" "Edit(/${REPO}/**)" "Bash(git *)"
      ;;
    *)
      echo "ยังไม่มีคำสั่งอัตโนมัติสำหรับ '${AI}'"
      echo "AI ที่รันคำสั่งได้: เปิด AI นั้นในโฟลเดอร์ ${HERE} แล้ววาง ai-tester-prompt.md"
      echo "AI แบบแชต: ใช้ chat-ai-prompt.md"
      exit 1
      ;;
  esac
done
ls -1 findings-"${AI}"-*.md 2>/dev/null || true
