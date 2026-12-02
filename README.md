# Thai AI Autotest — Workflow

เครื่องมือทดสอบอัตโนมัติ (นอก Repository) สำหรับบอต [`thai-anti-scam-ai`](https://github.com/siwakon8285/thai-anti-scam-ai.git)
*Automated test harness for a rule-based Thai chatbot: AI-generated conversations → mismatch reports → human review.*
ทุกเครื่องมือใช้ Python Standard Library, อ่าน Repository อย่างเดียว และไม่ใช้ Git

## เริ่มใช้งาน (Setup)

ต้องมีแค่ Python 3 (Standard Library ล้วน ไม่ต้อง `pip install`) และ Repository ของบอต

```bash
git clone <url-ของ-thai-anti-scam-ai>
git clone <url-ของ-repo-นี้> thai-ai-autotest
cd thai-ai-autotest
export BOT_REPO=../thai-anti-scam-ai     # ถ้าไม่ได้ตั้ง run_ai.sh จะหา ../thai-anti-scam-ai แล้วตามด้วย ~/CloneProject/thai-anti-scam-ai

# ทดลองรันสั้น ๆ
python3 -B autochat.py $BOT_REPO ./autochat-try --conversations 5 --seed 1
```

ผลลัพธ์จากการรัน (`reports-*`, `autochat-*`, `*-summary.md`, `findings-*`, `review*`, `approved-*`) ไม่เก็บใน Git (ดู `.gitignore`) — รันใหม่ในเครื่องตัวเอง
ไฟล์บทสนทนา `conversations-*.json` เก็บใน Git เป็นชุดทดสอบ

## ภาพรวม

```
┌──────────── วงหาปัญหา (AI ทำ) ────────────┐     ┌──── วงแก้ (คนอนุมัติ) ────┐     ┌──── วงวัดผล (คนจริง) ────┐
│ 1. สร้างบทสนทนา → 2. คุย → 3. /report      │ ──→ │ 4. รวม → 5. ตรวจ → 6. แก้กฎ │ ──→ │ 7. วัดด้วย Held-out       │
└───────────────────────────────────────────┘     └───────────────────────────┘     └──────────────────────────┘
        ↑                                                       │
        └──────────── 8. รันซ้ำด้วย seed เดิม เทียบก่อน/หลัง ─────┘
```

## เครื่องมือ

| ไฟล์ | ขั้น | หน้าที่ |
| --- | --- | --- |
| `autochat.py` | 1–3 | สร้างบทสนทนาเองจากคลังคำ คุย และ /report (เร็ว ฟรี หลายร้อยบท) |
| `codex-prompt.md` | 1–3 | ให้ Codex คิดบทสนทนาใหม่เอง (หลากหลาย พบปัญหาแบบใหม่) |
| `auto_report.py` | 2–3 | รันบทสนทนาจากไฟล์ JSON แล้ว /report ข้อที่ผิด |
| `aggregate.py` | 4 | รวม /report → ตัดซ้ำ → จัดกลุ่มตามสาเหตุ → `review.md` / `review.json` |
| `review_cli.py` | 5 | ตรวจทีละข้อ (y/n/i/s/q) ทีละหมวด → `approved-<ใบตรวจ>.json` |
| `eval_real.py` | 7 | ให้คะแนนด้วยข้อความคนจริง (Held-out) |

## คำสั่ง

```bash
REPO=${BOT_REPO:-../thai-anti-scam-ai}

# 1–3 หาปัญหา (เลือก)
python3 -B autochat.py $REPO ./autochat-s3 --conversations 100 --seed 3
codex exec -C . --skip-git-repo-check -s workspace-write - < codex-prompt.md

# 4 รวม (ระบุโฟลเดอร์ทีละชื่อ เฉพาะที่ใช้ Engine เดียวกัน; ใช้ชื่อใบตรวจใหม่ทุกครั้ง)
#   --carry ดึงผลที่เคยตรวจไว้ ไม่ต้องตรวจข้อเดิมซ้ำ
python3 -B aggregate.py review-3 reports-r2 reports-codex-1 autochat-s1 autochat-s2 autochat-s3 --carry review.json

# 5 ตรวจทีละหมวด → approved-review-3.json
python3 -B review_cli.py review-3.json --list
python3 -B review_cli.py review-3.json --group elongation

# 7 วัดผลจริง (เจ้าของโครงการรันเอง ห้ามส่งไฟล์ข้อมูลให้ AI)
python3 -B eval_real.py $REPO <ไฟล์-held-out-นอก-repo>.csv

# 8 ตรวจซ้ำหลังแก้กฎ (seed เดิม ชื่อโฟลเดอร์ใหม่)
python3 -B autochat.py $REPO ./autochat-s1-after --conversations 100 --seed 1
```

ขั้น 6 (แก้กฎ): ส่ง `approved-<ใบตรวจ>.json` ให้ Coding Agent ทำเป็น Task แบบ Test-first ตาม AGENTS.md

## กติกา

1. Autotest ห้ามแก้ไฟล์ใน Repository
2. AI เสนอ คนอนุมัติ — ไม่มีอะไรเข้าคลังกฎอัตโนมัติ
3. /report จาก AI (`[AI-generated]`) ใช้หาปัญหา ห้ามใช้วัด Accuracy
4. Held-out จากคนจริง: เก็บนอก Repository, ห้ามให้ AI เห็น, ห้ามใช้ปรับกฎ
5. ข้อมูลสมมติเท่านั้น — ห้ามชื่อจริง เบอร์โทร OTP ลิงก์จริง
6. ให้ AI แก้ Repository ทีละตัว
7. ตรวจ `engine.source_sha256` ก่อนรวม /report ต่างรอบ — ต้องตรงกัน
8. บันทึก seed และเวอร์ชัน Python (อ้างอิง 3.14.8)

## ผลฐาน (Engine 95e78bf8af83, Python 3.15.2, 2026-12-02)

| รอบ | ข้อความ | ตรง |
| --- | ---: | ---: |
| R2 (Claude เขียน) | 47 | 49% |
| Codex รอบ 1 | 50 | 22% |
| Autochat seed 1 | 653 | 32% |
| Autochat seed 2 | 665 | 34% |
| ใบตรวจรวม | 684 ข้อความผิดไม่ซ้ำ | ~86% แก้ได้ด้วย normalization |

หมายเหตุ: `reports/` และ `reports-new/` มาจาก Engine ก่อน TASK-021 — อย่ารวมกับรอบอื่น

## ข้อความซ้ำ

- ซ้ำตรงตัว: `aggregate.py` รวมเป็นข้อเดียว คอลัมน์ "พบ" บอกจำนวนครั้ง
- เคยตรวจแล้ว: ใช้ `--carry ใบตรวจเดิม.json` ผลเดิมจะติดมา ไม่ถามซ้ำ
- AI ตั้งเจตนาต่างกัน: แสดง `CONFLICT:A/B` กด `y` ไม่ได้ ต้องกด `i` เลือกเอง
- ใบตรวจชื่อเดิมที่มีผลตรวจแล้ว: `aggregate.py` จะไม่เขียนทับ
- คล้ายกันแต่ไม่ตรงตัว (`ขอบคุณครับ :)` กับ `ขอบคุณครับ 😊`): แยกข้อ แต่อยู่หมวดเดียวกัน ตรวจตัวแทนพอ

## ใช้กับ AI ตัวไหนก็ได้

| ไฟล์ | ใช้กับ |
| --- | --- |
| `AGENTS.md` | กติกากลางสำหรับ AI ทุกตัว (Codex อ่านเอง; Claude Code อ่านผ่าน `CLAUDE.md`) |
| `ai-tester-prompt.md` | งานหนึ่งรอบ สำหรับ AI ที่รันคำสั่งได้ |
| `chat-ai-prompt.md` | AI แบบแชตบนเว็บ (ChatGPT, Gemini, Claude) → ได้ JSON มาบันทึกเอง |
| `run_ai.sh` | `./run_ai.sh codex` หรือ `./run_ai.sh claude` (ใส่เลขท้ายเพื่อทำหลายรอบ) |
| `validate_conversations.py` | ตรวจ JSON จาก AI ทุกตัวก่อนรัน (label ผิด, ข้อมูลดูเหมือนจริง, ซ้ำแต่ label ต่าง) |

ไฟล์ของแต่ละ AI ใช้ชื่อ `conversations-<ai>-<N>.json`, `reports-<ai>-<N>/`, `findings-<ai>-<N>.md`
แล้วรวมด้วย `aggregate.py` ได้ตามปกติ — AI ต่างตัวตั้ง expect ไม่ตรงกันจะขึ้น `CONFLICT` ให้คนตัดสิน
