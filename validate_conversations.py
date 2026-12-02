"""ตรวจไฟล์บทสนทนาที่ AI ตัวใดก็ได้สร้าง ก่อนส่งเข้า auto_report.py.

ใช้งาน: python3 -B validate_conversations.py FILE.json
Exit 0 = ใช้ได้, Exit 1 = มีปัญหา (แสดงทุกจุดที่ต้องแก้)
ซ่อมให้อัตโนมัติเฉพาะเรื่องปลอดภัย: ตัด ``` ที่ AI แชตชอบใส่ครอบ JSON
"""

import json
from pathlib import Path
import re
import sys

LABELS = {
    "GREETING", "BOT_IDENTITY", "BOT_CAPABILITIES", "THANKS", "FAREWELL", "HELP", "UNKNOWN", "EMPTY_INPUT",
    "SET", "REPEATED", "CONFLICT", "CORRECTED", "UNKNOWN_NAME", "RECALLED", "CONFIRMED_MATCH",
    "CONFIRMED_MISMATCH", "INVALID_NAME", "CLARIFY", "WITHDRAWAL_UNSUPPORTED", "THIRD_PARTY_ACKNOWLEDGED",
}
# รูปแบบที่ดูเหมือนข้อมูลจริง (ต้องไม่มีในข้อมูลสมมติ)
SENSITIVE = [
    (re.compile(r"\b0\d{1,2}[- ]?\d{3}[- ]?\d{4}\b"), "เบอร์โทร"),
    (re.compile(r"\b\d{10,16}\b"), "เลขยาว (บัญชี/บัตร)"),
    (re.compile(r"https?://|www\.", re.I), "ลิงก์"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "อีเมล"),
    (re.compile(r"\bOTP\s*[:：]?\s*\d{4,8}\b", re.I), "รหัส OTP"),
]

path = Path(sys.argv[1])
text = path.read_text(encoding="utf-8-sig").strip()
fenced = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", text, re.S)
if fenced:
    text = fenced.group(1)
    path.write_text(text + "\n", encoding="utf-8")
    print("ซ่อม: ตัด ``` ที่ครอบ JSON ออกแล้ว")

problems = []
try:
    data = json.loads(text)
except json.JSONDecodeError as error:
    sys.exit(f"❌ ไม่ใช่ JSON ที่ถูกต้อง: {error}")

if not isinstance(data, list) or not data:
    sys.exit("❌ ต้องเป็น list ของบทสนทนาอย่างน้อย 1 ชุด")

seen_inputs: dict[str, str] = {}
turn_count = 0
for c, conv in enumerate(data, 1):
    where = f"บทสนทนา {c}"
    if not isinstance(conv, dict) or not isinstance(conv.get("title"), str) or not isinstance(conv.get("turns"), list):
        problems.append(f"{where}: ต้องมี title (ข้อความ) และ turns (list)")
        continue
    if not conv["turns"]:
        problems.append(f"{where}: turns ว่าง")
    for t, turn in enumerate(conv["turns"], 1):
        at = f"{where} ({conv['title']}) ข้อ {t}"
        turn_count += 1
        if not isinstance(turn, dict):
            problems.append(f"{at}: ต้องเป็น object")
            continue
        text_in, expect = turn.get("input"), turn.get("expect")
        if not isinstance(text_in, str):
            problems.append(f"{at}: ไม่มี input")
            continue
        if expect not in LABELS:
            problems.append(f"{at}: expect '{expect}' ใช้ไม่ได้ (ดูรายการใน AGENTS.md)")
        if len(text_in) > 2048:
            problems.append(f"{at}: input ยาวเกิน 2,048 ตัวอักษร")
        for pattern, kind in SENSITIVE:
            if pattern.search(text_in):
                problems.append(f"{at}: พบ{kind} — ใช้ข้อมูลสมมติที่ไม่ดูเหมือนข้อมูลจริง: {text_in!r}")
        previous = seen_inputs.get(text_in)
        if previous is not None and previous != expect and turn.get("note") != "ambiguous":
            problems.append(f"{at}: ข้อความ {text_in!r} ซ้ำแต่ expect ต่างกัน ({previous} / {expect})")
        seen_inputs.setdefault(text_in, expect)

if problems:
    print(f"❌ พบ {len(problems)} ปัญหา:")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print(f"✅ ใช้ได้: {len(data)} บทสนทนา {turn_count} ข้อความ")
