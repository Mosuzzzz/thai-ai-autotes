"""AI Auto-tester: คุยกับบอตแทนคน แล้วทำ /report ให้อัตโนมัติ (เครื่องมือพัฒนา ไม่ใช่ส่วนของ Engine).

ทำงานเหมือน Terminal Chat:
  - แต่ละบทสนทนาใช้ Session ใหม่ เรียก thai_ai.session.transition() ทีละข้อความ
  - ใช้ terminal_feedback.collect_feedback() ตัวจริงของ /report โดยป้อนคำตอบอัตโนมัติ
    ไฟล์ที่ได้จึงเป็น Schema v1/v2 เดียวกับที่คนกด /report

ข้อความทดสอบและเจตนาที่คาดหวังมาจาก AI (สมมติทั้งหมด) จึงติดป้าย [AI-generated] ใน user_comment
ใช้หากรณีที่พลาดเท่านั้น ห้ามใช้วัด Accuracy

ใช้งาน:
  python3 -B auto_report.py REPO CONVERSATIONS.json OUT_DIR [--all]
  python3 -B auto_report.py REPO --from-variants VARIANTS.json OUT_DIR [--all]
"""

from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys

args = [a for a in sys.argv[1:] if not a.startswith("--all")]
REPORT_ALL = "--all" in sys.argv
repo = Path(args[0]).resolve()
sys.path.insert(0, str(repo))

from terminal_feedback import MAX_TURNS, FeedbackTurn, collect_feedback  # noqa: E402
from thai_ai.session import Status, new_session, transition  # noqa: E402

if args[1] == "--from-variants":
    rows = json.loads(Path(args[2]).read_text(encoding="utf-8"))["rows"]
    conversations = [
        {"title": f"variant/{r['category']}",
         "turns": [{"input": r["input"], "expect": r["proposed_intent"], "meaning": r["note"] or None}]}
        for r in rows
    ]
    out_dir = Path(args[3])
else:
    conversations = json.loads(Path(args[1]).read_text(encoding="utf-8"))
    out_dir = Path(args[2])
out_dir = out_dir.resolve()


def actual_label(turn: FeedbackTurn) -> str:
    legacy = turn.legacy
    return legacy.intent if legacy is not None else str(turn.result.status)


def run_conversation(index: int, conv: dict) -> list[tuple[FeedbackTurn, dict, bool]]:
    session_id = f"ai-{index}"
    state = new_session(session_id=session_id)
    out = []
    for n, spec in enumerate(conv["turns"], 1):
        proposal = transition(spec["input"], state, session_id=session_id, turn_id=f"t{n}")
        state = proposal.next_state
        turn = FeedbackTurn(spec["input"], proposal.result, state.version.generation, state.version.revision)
        out.append((turn, spec, actual_label(turn) == spec["expect"]))
    return out


def file_report(items: list[tuple[FeedbackTurn, dict, bool]]) -> Path | None:
    """ป้อนคำตอบให้ /report ตัวจริงแบบเดียวกับที่คนพิมพ์."""
    recent = [turn for turn, _, _ in items]
    # /report แสดง 1 = ล่าสุด; เลือกจากเก่าไปใหม่เพื่อให้ไฟล์เรียงตามลำดับบทสนทนา
    answers = [",".join(str(k) for k in range(len(recent), 0, -1))]
    for turn, spec, ok in items:
        comment = (f"[AI-generated] expected={spec['expect']} actual={actual_label(turn)}"
                   + (f" note={spec['note']}" if spec.get("note") else ""))
        answers += ["1" if ok else "2", spec.get("meaning") or "", comment[:1000]]
    answers.append("y")
    feed = iter(answers)

    before = set(out_dir.glob("report-*.json")) if out_dir.exists() else set()
    with redirect_stdout(io.StringIO()):
        collect_feedback(lambda _question: next(feed), recent, out_dir)
    created = (set(out_dir.glob("report-*.json")) - before) if out_dir.exists() else set()
    return created.pop() if created else None


results, reported = [], []
for i, conv in enumerate(conversations, 1):
    turns = run_conversation(i, conv)
    results.append((conv, turns))
    to_report = [t for t in turns if REPORT_ALL or not t[2]]
    for start in range(0, len(to_report), MAX_TURNS):
        path = file_report(to_report[start:start + MAX_TURNS])
        if path is None:
            raise SystemExit(f"report failed for conversation {i}")
        reported.append(path)

# สรุปผลแบบอ่านง่าย
total = sum(len(t) for _, t in results)
passed = sum(ok for _, t in results for *_, ok in t)
lines = ["# AI Auto-test Summary", "", f"ทั้งหมด {total} ข้อความ · ตรง {passed} · ไม่ตรง {total - passed} · "
         f"ไฟล์ /report {len(reported)} ไฟล์ ที่ `{out_dir}`", ""]
for conv, turns in results:
    lines += [f"## {conv['title']}", "", "| | ข้อความ | คาดหวัง | ได้จริง | คำตอบบอต |", "| --- | --- | --- | --- | --- |"]
    for turn, spec, ok in turns:
        lines.append(f"| {'✅' if ok else '❌'} | `{spec['input']}` | {spec['expect']} | "
                     f"{actual_label(turn)} | {turn.response} |")
    lines.append("")
(out_dir.parent / f"{out_dir.name}-summary.md").write_text("\n".join(lines), encoding="utf-8")

print(f"messages={total} match={passed} mismatch={total - passed} reports={len(reported)}")
print(f"reports dir: {out_dir}")
print(f"summary: {out_dir.parent / (out_dir.name + '-summary.md')}")
