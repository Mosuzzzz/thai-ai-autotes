"""ให้คะแนนบอตด้วยข้อความจากคนจริง (Held-out) — เจ้าของโครงการรันเอง ห้ามส่งไฟล์ข้อมูลให้ AI.

ไฟล์ข้อมูล (CSV, UTF-8) มี 2 คอลัมน์: text,intent
  text   = ข้อความที่คนจริงพิมพ์
  intent = สถานการณ์ที่ขอให้เขาพิมพ์ (GREETING, BOT_IDENTITY, BOT_CAPABILITIES, THANKS, FAREWELL, HELP, UNKNOWN)

ใช้งาน:
  python3 -B eval_real.py REPO DATA.csv [--misses misses.csv]
แสดงเฉพาะตัวเลขรวม; ข้อความที่พลาดเขียนลงไฟล์ในเครื่องเท่านั้นเมื่อใส่ --misses
"""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from pathlib import Path
import platform
import sys

ap = argparse.ArgumentParser()
ap.add_argument("repo")
ap.add_argument("data")
ap.add_argument("--misses")
opt = ap.parse_args()
repo = Path(opt.repo).resolve()
sys.path.insert(0, str(repo))
from thai_ai.engine import process_text  # noqa: E402

INTENTS = ["GREETING", "BOT_IDENTITY", "BOT_CAPABILITIES", "THANKS", "FAREWELL", "HELP", "UNKNOWN"]

raw = Path(opt.data).read_bytes()
rows = list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))
bad = [r for r in rows if r.get("intent") not in INTENTS or not (r.get("text") or "").strip()]
if bad:
    raise SystemExit(f"ข้อมูลผิดรูปแบบ {len(bad)} แถว (ต้องมี text และ intent ที่ถูกต้อง)")

source = repo / "thai_ai"
digest = sha256()
for p in sorted(source.rglob("*.py"), key=lambda p: p.relative_to(source).as_posix()):
    digest.update(p.relative_to(source).as_posix().encode() + b"\0" + sha256(p.read_bytes()).digest())

confusion = defaultdict(Counter)
misses = []
seen = Counter(r["text"] for r in rows)
for r in rows:
    got = process_text(r["text"]).intent
    confusion[r["intent"]][got] += 1
    if got != r["intent"]:
        misses.append({"text": r["text"], "expected": r["intent"], "actual": got})

total = len(rows)
correct = total - len(misses)
print(f"Python {platform.python_version()} · engine {digest.hexdigest()[:12]} · "
      f"data sha256 {sha256(raw).hexdigest()[:12]} · {total} ข้อความ ({len(seen)} ไม่ซ้ำ)")
print(f"\nถูก {correct}/{total} = {100 * correct / total:.1f}%\n")
print(f"{'Intent':18} {'ถูก':>5} {'ทั้งหมด':>8} {'%':>6}")
for intent in INTENTS:
    n = sum(confusion[intent].values())
    if n:
        ok = confusion[intent][intent]
        print(f"{intent:18} {ok:>5} {n:>8} {100 * ok / n:>5.0f}%")
print("\nสิ่งที่บอตตอบผิดบ่อย (ควรเป็น → ได้):")
pairs = Counter((m["expected"], m["actual"]) for m in misses)
for (exp, got), n in pairs.most_common(8):
    print(f"  {exp} → {got}: {n}")

if opt.misses:
    with open(opt.misses, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "expected", "actual"])
        writer.writeheader()
        writer.writerows(misses)
    print(f"\nบันทึกข้อความที่พลาดที่ {opt.misses} (เก็บไว้ในเครื่อง ห้ามใช้ปรับกฎ)")
