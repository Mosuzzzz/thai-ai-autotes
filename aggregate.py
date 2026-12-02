"""รวมไฟล์ /report ทั้งหมด → ตัดซ้ำ → จัดกลุ่มตามสาเหตุ → ใบตรวจสำหรับคน (review.md + review.json).

ใช้งาน:
  python3 -B aggregate.py OUT_PREFIX DIR [DIR ...] [--carry OLD_REVIEW.json ...]
--carry: ดึงผลตรวจเดิมของข้อความเดียวกันมาใช้ ไม่ต้องตรวจซ้ำ
อ่านอย่างเดียว ไม่แก้ไฟล์ /report ต้นฉบับ
"""

from collections import defaultdict
import json
from pathlib import Path
import re
import sys

args = sys.argv[1:]
carry_files = []
while "--carry" in args:
    at = args.index("--carry")
    carry_files.append(Path(args[at + 1]))
    del args[at:at + 2]
out_prefix, dirs = Path(args[0]), [Path(d) for d in args[1:]]
if out_prefix.with_suffix(".json").exists() and Path(f"{out_prefix}.json") not in carry_files:
    old = json.loads(Path(f"{out_prefix}.json").read_text(encoding="utf-8"))
    if any(i.get("review") != "PENDING" for i in old.get("items", [])):
        raise SystemExit(f"{out_prefix}.json มีผลตรวจอยู่แล้ว ใช้ชื่อใหม่ หรือใส่ --carry {out_prefix}.json")
LABELS = {"GREETING", "BOT_IDENTITY", "BOT_CAPABILITIES", "THANKS", "FAREWELL", "HELP", "UNKNOWN",
          "EMPTY_INPUT", "SET", "REPEATED", "CONFLICT", "CORRECTED", "UNKNOWN_NAME", "RECALLED",
          "CONFIRMED_MATCH", "CONFIRMED_MISMATCH", "INVALID_NAME", "CLARIFY", "WITHDRAWAL_UNSUPPORTED",
          "THIRD_PARTY_ACKNOWLEDGED"}
PARTICLES = ("คร้าบ", "ค้าบ", "ครับ", "คับ", "ค่ะ", "คะ", "ค่า", "จ้า", "จ้ะ", "ฮะ", "อะ", "นะ")

# สาเหตุ → (ชื่อไทย, วิธีแก้ที่น่าจะได้ผล) เรียงตามลำดับการตรวจ
CAUSES = {
    "emoji": ("มีอีโมจิหรืออีโมติคอน", "ตัดอีโมจิท้ายข้อความออกจาก Canonical View"),
    "punctuation": ("มีเครื่องหมาย ! หรือ ? ซ้ำ", "ตัดหรือยุบเครื่องหมายท้ายข้อความ"),
    "spacing": ("มีเว้นวรรค", "ยุบช่องว่างก่อนคำลงท้าย / หลายช่อง"),
    "elongation": ("ลากเสียง", "ยุบอักษรซ้ำท้ายคำลงท้าย"),
    "particle": ("คำลงท้ายที่ไม่รองรับ", "เพิ่มตารางคำลงท้าย หรือเทียบแกนคำโดยไม่สนคำลงท้าย"),
    "vocabulary": ("คำ/ประโยคที่ไม่มีในกฎ", "เพิ่มวลีในกฎ (ต้องคัดทีละคำ)"),
    "other": ("อื่น ๆ", "ตรวจด้วยคน"),
}


def cause_of(text: str) -> tuple[str, str]:
    if re.search(r"[\U0001F000-\U0001FAFF☀-➿]|:\)|:D|555", text):
        return "emoji", ""
    if re.search(r"(!|\?\?|\.\.)\s*$", text):
        return "punctuation", ""
    if " " in text.strip():
        return "spacing", ""
    if re.search(r"(.)\1+$", text):
        return "elongation", ""
    for p in PARTICLES:
        if text.endswith(p) and p not in ("ครับ",):
            return "particle", p
    return "vocabulary", ""


def expected_of(turn: dict) -> str:
    found = re.search(r"expected=(\S+)", turn.get("user_comment") or "")
    if found:
        return found.group(1)
    meaning = (turn.get("user_intended_meaning") or "").strip()
    return meaning if meaning in LABELS else "?"


items: dict[str, dict] = {}
files = 0
for d in dirs:
    for path in sorted(d.rglob("report-*.json")):
        files += 1
        report = json.loads(path.read_text(encoding="utf-8"))
        for turn in report["turns"]:
            if turn["feedback_category"] != "incorrect":
                continue
            text = turn["raw_input"]
            item = items.setdefault(text, {
                "input": text, "expected": expected_of(turn),
                "actual": turn.get("actual_intent") or turn.get("session_status"),
                "source": "human" if "[AI-generated" not in (turn.get("user_comment") or "") else "ai",
                "meaning": turn.get("user_intended_meaning"), "seen": 0, "files": set(),
                "review": "PENDING", "labels": set(),
            })
            if "[AI-generated" not in (turn.get("user_comment") or ""):
                item["source"] = "human"  # คนจริงรายงานซ้ำกับ AI → นับเป็นหลักฐานจากคน
            item["labels"].add(expected_of(turn))
            item["seen"] += 1
            item["files"].add(str(path.parent.name))
            item["cause"], item["detail"] = cause_of(text)

# ข้อความเดียวกันแต่ AI ต่างรอบตั้งเจตนาไม่ตรงกัน → ให้คนตัดสิน
conflicts = 0
for item in items.values():
    labels = sorted(x for x in item.pop("labels") if x != "?")
    if len(labels) > 1:
        item["expected"], conflicts = "CONFLICT:" + "/".join(labels), conflicts + 1

# ดึงผลตรวจเดิม
carried = 0
for old_path in carry_files:
    for old in json.loads(old_path.read_text(encoding="utf-8"))["items"]:
        item = items.get(old["input"])
        if item and old.get("review") not in (None, "PENDING") and item["review"] == "PENDING":
            item["review"] = old["review"]
            if old.get("reviewed_intent"):
                item["reviewed_intent"] = old["reviewed_intent"]
            carried += 1

groups = defaultdict(list)
for item in items.values():
    groups[item["cause"]].append(item)

lines = ["# ใบตรวจ /report รวม", "",
         f"อ่าน {files} ไฟล์ · ข้อความที่บอตตอบผิด {len(items)} แบบไม่ซ้ำ "
         f"(คนจริง {sum(i['source'] == 'human' for i in items.values())}, "
         f"AI {sum(i['source'] == 'ai' for i in items.values())})", "",
         "**วิธีตรวจ:** ใส่ ✓ ถ้าเห็นด้วยกับ 'ควรเป็น', ✗ ถ้าคนไทยไม่พิมพ์แบบนี้หรือ AI ตั้งเจตนาผิด, "
         "หรือเขียน Intent ที่ถูกแทน", "",
         "## สรุปตามสาเหตุ", "", "| สาเหตุ | จำนวน | วิธีแก้ที่น่าจะได้ผล |", "| --- | ---: | --- |"]
order = sorted(groups, key=lambda c: -len(groups[c]))
for c in order:
    lines.append(f"| {CAUSES[c][0]} | {len(groups[c])} | {CAUSES[c][1]} |")
for c in order:
    lines += ["", f"## {CAUSES[c][0]} ({len(groups[c])})", "",
              "| ตรวจ | ข้อความ | ควรเป็น | ได้จริง | ที่มา | พบ |", "| --- | --- | --- | --- | --- | ---: |"]
    for i in sorted(groups[c], key=lambda i: (i["expected"], i["detail"], i["input"])):
        src = "👤 คน" if i["source"] == "human" else "AI"
        lines.append(f"| ☐ | `{i['input']}` | {i['expected']} | {i['actual']} | {src} | {i['seen']} |")

Path(f"{out_prefix}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
Path(f"{out_prefix}.json").write_text(json.dumps(
    {"status": "PENDING_HUMAN_REVIEW", "note": "ห้ามใช้วัด Accuracy",
     "items": [{**i, "files": sorted(i["files"])} for i in items.values()]},
    ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"files={files} unique_incorrect={len(items)} conflicts={conflicts} carried_reviews={carried}")
for c in order:
    print(f"  {CAUSES[c][0]:28} {len(groups[c])}")
print(f"review: {out_prefix}.md")
