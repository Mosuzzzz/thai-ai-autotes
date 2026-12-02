"""AI Autochat: สร้างบทสนทนาเอง คุยกับบอตเอง แล้วทำ /report เองทั้งหมด (เครื่องมือพัฒนา).

ไม่มีใครเขียนข้อความทดสอบทีละข้อ: ตัวสร้างประกอบประโยคจาก "แกนคำ" ของแต่ละ Intent
+ บุคลิกผู้พิมพ์ (ชาย/หญิง/วัยรุ่น) + ลักษณะการพิมพ์ (ลากเสียง เว้นวรรค อีโมจิ ฯลฯ)
จึงรู้เจตนาที่ถูกต้องของทุกข้อความตั้งแต่ตอนสร้าง

ใช้งาน:
  python3 -B autochat.py REPO OUT_DIR [--conversations 50] [--seed 1] [--all]

ผล:
  OUT_DIR/report-*.json       ไฟล์ /report ตัวจริง (เฉพาะข้อที่ผิด เว้นแต่ใส่ --all)
  OUT_DIR-summary.md          สรุปอัตราพลาดแยกตามลักษณะการพิมพ์ + ตัวอย่างที่พลาด
ทุกข้อความเป็นข้อมูลสมมติ ใช้หากรณีที่พลาด ห้ามใช้วัด Accuracy
"""

import argparse
from collections import defaultdict
from contextlib import redirect_stdout
import io
from pathlib import Path
import random
import sys

ap = argparse.ArgumentParser()
ap.add_argument("repo")
ap.add_argument("out_dir")
ap.add_argument("--conversations", type=int, default=50)
ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--all", action="store_true")
opt = ap.parse_args()
sys.path.insert(0, str(Path(opt.repo).resolve()))

from terminal_feedback import MAX_TURNS, FeedbackTurn, collect_feedback  # noqa: E402
from thai_ai.session import new_session, transition  # noqa: E402

rng = random.Random(opt.seed)

# ---------------------------------------------------------------- คลังคำ
# แกนคำ (ไม่มีคำลงท้าย) และชนิดประโยค: s = บอกเล่า, q = คำถาม
CORES = {
    "GREETING": [("สวัสดี", "s"), ("หวัดดี", "s"), ("สวัสดีตอนเช้า", "s"), ("ทักทาย", "s")],
    "BOT_IDENTITY": [("คุณคือใคร", "q"), ("คุณเป็นใคร", "q"), ("คุณชื่ออะไร", "q"), ("ชื่ออะไร", "q"),
                     ("ชื่อไร", "q"), ("นี่คือบอตอะไร", "q")],
    "BOT_CAPABILITIES": [("ทำอะไรได้บ้าง", "q"), ("ทำไรได้บ้าง", "q"), ("คุณช่วยอะไรได้บ้าง", "q"),
                         ("ช่วยอะไรได้บ้าง", "q"), ("ทำอะไรได้มั่ง", "q")],
    "HELP": [("ช่วยด้วย", "s"), ("ช่วยหน่อย", "s"), ("ขอความช่วยเหลือหน่อย", "s"), ("ช่วยฉันหน่อย", "s")],
    "THANKS": [("ขอบคุณ", "s"), ("ขอบคุณมาก", "s"), ("ขอบใจ", "s"), ("ขอบคุณสำหรับความช่วยเหลือ", "s")],
    "FAREWELL": [("ลาก่อน", "s"), ("แล้วพบกันใหม่", "s"), ("ขอตัวก่อน", "s"), ("ไปก่อน", "s"), ("บาย", "s")],
}
# ประโยคกันพลาด: ต้องเป็น UNKNOWN เสมอ
GUARDS = ["เขาบอกว่าสวัสดี{p}", "ไม่ต้องช่วย{p}", "ไม่ได้ขอบคุณ{p}", "แม่บอกว่าสวัสดี{p}",
          "กรุณาทักทายเพื่อนให้หน่อย", "ช่วยบอกสูตรต้มยำหน่อย{p}"]
NAMES = ["เมฆ", "ฟ้า", "ฝน", "ต้น", "ดาว", "หมอก", "ข้าว", "เพลง"]  # ชื่อเล่นสมมติ

# บุคลิก: สรรพนาม, คำลงท้ายบอกเล่า, คำลงท้ายคำถาม
PERSONAS = {
    "ชายสุภาพ": ("ผม", ["ครับ"], ["ครับ"]),
    "ชายพิมพ์เร็ว": ("ผม", ["คับ", "ค้าบ", ""], ["คับ", ""]),
    "หญิงสุภาพ": ("ดิฉัน", ["ค่ะ"], ["คะ"]),
    "หญิงทั่วไป": ("ฉัน", ["ค่ะ", "ค่า", "จ้า"], ["คะ", ""]),
    "วัยรุ่น": ("เรา", ["", "จ้า", "นะ"], ["", "อะ"]),
}
# ลักษณะการพิมพ์ที่สุ่มใส่ทีละข้อความ
NOISES = ["none", "none", "elongate", "space_before_particle", "exclaim", "double_q", "emoji"]
EMOJI = ["🙏", "😊", "😄", " :)"]


def particle(persona: str, kind: str) -> str:
    _, statement, question = PERSONAS[persona]
    return rng.choice(question if kind == "q" else statement)


def add_noise(core: str, p: str, kind: str) -> tuple[str, str]:
    noise = rng.choice(NOISES)
    if noise == "elongate" and p:
        return core + p + p[-1] * rng.randint(1, 4), "elongate"
    if noise == "elongate":
        return core + core[-1] * rng.randint(2, 4), "elongate"
    if noise == "space_before_particle" and p:
        return f"{core} {p}", "space_before_particle"
    if noise == "exclaim" and kind == "s":
        return core + p + "!", "exclaim"
    if noise == "double_q" and kind == "q":
        return core + p + "??", "double_q"
    if noise == "emoji":
        return core + p + rng.choice(EMOJI), "emoji"
    return core + p, "none"


def say(persona: str, intent: str) -> dict:
    core, kind = rng.choice(CORES[intent])
    p = particle(persona, kind)
    text, noise = add_noise(core, p, kind)
    return {"input": text, "expect": intent, "persona": persona, "noise": noise,
            "particle": p or "(none)", "core": core}


def conversation(index: int) -> dict:
    persona = rng.choice(list(PERSONAS))
    pronoun, statement, _ = PERSONAS[persona]
    turns = [say(persona, "GREETING")]
    for intent in rng.sample(["BOT_IDENTITY", "BOT_CAPABILITIES", "HELP"], k=rng.randint(1, 3)):
        turns.append(say(persona, intent))
    if pronoun in ("ผม", "ฉัน", "ดิฉัน") and rng.random() < 0.6:  # Name Memory flow
        name = rng.choice(NAMES)
        p = rng.choice([x for x in statement if x in ("ครับ", "ค่ะ")] or [""])
        turns.append({"input": f"{pronoun}ชื่อ{name}{p}", "expect": "SET", "persona": persona,
                      "noise": "none", "particle": p or "(none)", "core": "name.introduce"})
        turns.append({"input": f"{pronoun}ชื่ออะไรนะ", "expect": "RECALLED", "persona": persona,
                      "noise": "none", "particle": "นะ", "core": "name.recall"})
    if rng.random() < 0.5:
        guard = rng.choice(GUARDS).format(p=particle(persona, "s"))
        turns.append({"input": guard, "expect": "UNKNOWN", "persona": persona, "noise": "guard",
                      "particle": "-", "core": "guard"})
    turns.append(say(persona, "THANKS"))
    turns.append(say(persona, "FAREWELL"))
    return {"title": f"C{index:03d} {persona}", "turns": turns}


# ---------------------------------------------------------------- คุยและรายงาน
def label(turn: FeedbackTurn) -> str:
    return turn.legacy.intent if turn.legacy is not None else str(turn.result.status)


def run(index: int, conv: dict):
    sid, state, out = f"auto-{index}", new_session(session_id=f"auto-{index}"), []
    for n, spec in enumerate(conv["turns"], 1):
        proposal = transition(spec["input"], state, session_id=sid, turn_id=f"t{n}")
        state = proposal.next_state
        turn = FeedbackTurn(spec["input"], proposal.result, state.version.generation, state.version.revision)
        out.append((turn, spec, label(turn) == spec["expect"]))
    return out


def report(items, out_dir: Path) -> None:
    recent = [t for t, _, _ in items]
    answers = [",".join(str(k) for k in range(len(recent), 0, -1))]
    for turn, spec, ok in items:
        answers += ["1" if ok else "2", spec["expect"],
                    f"[AI-generated autochat seed={opt.seed}] persona={spec['persona']} "
                    f"noise={spec['noise']} particle={spec['particle']} actual={label(turn)}"]
    answers.append("y")
    feed = iter(answers)
    with redirect_stdout(io.StringIO()):
        collect_feedback(lambda _q: next(feed), recent, out_dir)


out_dir = Path(opt.out_dir).resolve()
rows, seen = [], set()
for i in range(1, opt.conversations + 1):
    conv = conversation(i)
    results = run(i, conv)
    rows += [(spec, turn, ok) for turn, spec, ok in results]
    picked = [r for r in results if (opt.all or not r[2]) and r[1]["input"] not in seen]
    seen.update(r[1]["input"] for r in picked)
    for start in range(0, len(picked), MAX_TURNS):
        report(picked[start:start + MAX_TURNS], out_dir)

# ---------------------------------------------------------------- สรุป
def table(key: str, title: str) -> list[str]:
    stats = defaultdict(lambda: [0, 0])
    for spec, _, ok in rows:
        stats[spec[key]][0] += ok
        stats[spec[key]][1] += 1
    lines = [f"## {title}", "", "| ค่า | ตรง | ทั้งหมด | % พลาด |", "| --- | ---: | ---: | ---: |"]
    for value, (good, total) in sorted(stats.items(), key=lambda kv: -(kv[1][1] - kv[1][0]) / kv[1][1]):
        lines.append(f"| {value} | {good} | {total} | {100 * (total - good) / total:.0f}% |")
    return lines + [""]


total, good = len(rows), sum(ok for *_, ok in rows)
unique_miss = {}
for spec, turn, ok in rows:
    if not ok:
        unique_miss.setdefault(spec["input"], (spec, label(turn)))
reports = len(list(out_dir.glob("report-*.json"))) if out_dir.exists() else 0
lines = ["# AI Autochat Summary", "",
         f"seed={opt.seed} · บทสนทนา {opt.conversations} · ข้อความ {total} · ตรง {good} "
         f"({100 * good / total:.0f}%) · ข้อความที่พลาดไม่ซ้ำ {len(unique_miss)} · ไฟล์ /report {reports}", "",
         "ทุกข้อความสร้างโดยอัตโนมัติจากคลังคำสมมติ ใช้หากรณีที่พลาด ห้ามใช้วัด Accuracy", ""]
lines += table("expect", "แยกตาม Intent ที่ถูกต้อง")
lines += table("persona", "แยกตามบุคลิกผู้พิมพ์")
lines += table("noise", "แยกตามลักษณะการพิมพ์")
lines += table("particle", "แยกตามคำลงท้าย")
lines += ["## ตัวอย่างข้อความที่พลาด (ไม่ซ้ำ)", "", "| ข้อความ | ควรเป็น | ได้จริง | บุคลิก | การพิมพ์ |",
          "| --- | --- | --- | --- | --- |"]
for text, (spec, actual) in list(unique_miss.items())[:60]:
    lines.append(f"| `{text}` | {spec['expect']} | {actual} | {spec['persona']} | {spec['noise']} |")
summary = out_dir.parent / f"{out_dir.name}-summary.md"
summary.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"conversations={opt.conversations} messages={total} match={good} "
      f"unique_misses={len(unique_miss)} reports={reports}")
print(f"summary: {summary}")
