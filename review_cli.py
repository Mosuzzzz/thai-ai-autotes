"""ตรวจใบตรวจทีละข้อใน Terminal แล้วบันทึกผลลง review.json (หยุดกลางทางแล้วทำต่อได้).

ใช้งาน:
  python3 -B review_cli.py review.json [--per-group 8]
  python3 -B review_cli.py review.json --list                 ดูรายชื่อหมวดและความคืบหน้า
  python3 -B review_cli.py review.json --group emoji          ตรวจเฉพาะหมวดเดียว
ปุ่ม:  y = เห็นด้วย   n = ไม่เอา (คนไม่พิมพ์แบบนี้ / AI ตั้งเจตนาผิด)
       i = แก้ Intent   s = ข้าม   q = บันทึกแล้วออก
บันทึกรายการที่ตอบ y หรือ i ลง approved-<ชื่อใบตรวจ>.json (เช่น approved-review-3.json)
"""

import argparse
from collections import defaultdict
import json
from pathlib import Path

LABELS = ["GREETING", "BOT_IDENTITY", "BOT_CAPABILITIES", "THANKS", "FAREWELL", "HELP", "UNKNOWN"]
CAUSE_TH = {"emoji": "อีโมจิ", "punctuation": "เครื่องหมาย ! ??", "spacing": "เว้นวรรค",
            "elongation": "ลากเสียง", "particle": "คำลงท้าย", "vocabulary": "คำที่ไม่มีในกฎ"}

ap = argparse.ArgumentParser()
ap.add_argument("review_json")
ap.add_argument("--per-group", type=int, default=8, help="จำนวนตัวแทนต่อกลุ่ม (0 = ทั้งหมด)")
ap.add_argument("--group", help="ตรวจเฉพาะหมวดนี้ (ดูชื่อด้วย --list)")
ap.add_argument("--list", action="store_true", help="แสดงหมวดและความคืบหน้าแล้วออก")
opt = ap.parse_args()
path = Path(opt.review_json)
data = json.loads(path.read_text(encoding="utf-8"))


def save() -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    approved = [
        {"input": i["input"], "expected": i.get("reviewed_intent") or i["expected"],
         "cause": i["cause"], "source": i["source"]}
        for i in data["items"] if i["review"] in ("APPROVED", "CHANGED")
    ]
    (path.parent / f"approved-{path.stem}.json").write_text(json.dumps(
        {"status": "HUMAN_APPROVED", "count": len(approved), "items": approved},
        ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


groups = defaultdict(list)
for item in data["items"]:
    groups[item["cause"]].append(item)

if opt.list:
    print(f"{'หมวด (--group)':16} {'ชื่อไทย':18} {'ทั้งหมด':>7} {'ตรวจแล้ว':>8}")
    for cause, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        done = sum(i["review"] != "PENDING" for i in items)
        print(f"{cause:16} {CAUSE_TH.get(cause, cause):18} {len(items):>7} {done:>8}")
    raise SystemExit(0)
if opt.group and opt.group not in groups:
    raise SystemExit(f"ไม่มีหมวด '{opt.group}' ดูชื่อที่ใช้ได้ด้วย --list")

try:
    for cause, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        if opt.group and cause != opt.group:
            continue
        done = sum(i["review"] != "PENDING" for i in items)
        limit = opt.per_group or len(items)
        todo = [i for i in items if i["review"] == "PENDING"][: max(0, limit - done)]
        if not todo:
            continue
        print(f"\n=== {CAUSE_TH.get(cause, cause)} ({len(items)} ข้อ ตรวจแล้ว {done}) ===")
        for item in todo:
            print(f"\n  ข้อความ : {item['input']}")
            print(f"  ควรเป็น : {item['expected']}    (บอตตอบ {item['actual']})")
            while True:
                key = input("  [y]เห็นด้วย [n]ไม่เอา [i]แก้ Intent [s]ข้าม [q]ออก > ").strip().lower()
                if key == "y" and item["expected"].startswith("CONFLICT:"):
                    print("  AI ตั้งเจตนาไม่ตรงกัน กด i เพื่อเลือก Intent เอง")
                    continue
                if key == "y":
                    item["review"] = "APPROVED"
                elif key == "n":
                    item["review"] = "REJECTED"
                elif key == "i":
                    for n, label in enumerate(LABELS, 1):
                        print(f"     {n}. {label}")
                    pick = input("     เลือกเลข > ").strip()
                    if not (pick.isdigit() and 1 <= int(pick) <= len(LABELS)):
                        continue
                    item["review"], item["reviewed_intent"] = "CHANGED", LABELS[int(pick) - 1]
                elif key == "s":
                    pass
                elif key == "q":
                    raise KeyboardInterrupt
                else:
                    continue
                break
            save()
except (KeyboardInterrupt, EOFError):
    print("\nบันทึกแล้ว รันคำสั่งเดิมเพื่อทำต่อ")

save()
counts = defaultdict(int)
for item in data["items"]:
    counts[item["review"]] += 1
print(f"\nสรุป: เห็นด้วย {counts['APPROVED']} · แก้ Intent {counts['CHANGED']} · "
      f"ไม่เอา {counts['REJECTED']} · ยังไม่ตรวจ {counts['PENDING']}")
print(f"รายการที่อนุมัติ: {path.parent / f'approved-{path.stem}.json'}")
