# กติกาสำหรับ AI ทุกตัวในโฟลเดอร์ Autotest

ไฟล์นี้ใช้กับ AI ทุกตัว (Codex, Claude, Gemini, ChatGPT ฯลฯ) ที่ทำงานในโฟลเดอร์นี้ (thai-ai-autotest)
หน้าที่ของ AI ที่นี่คือ **ผู้ทดสอบ (Tester)**: คิดบทสนทนา ให้บอตตอบ แล้วรายงานข้อที่ผิด — ไม่ใช่ผู้แก้บอต

REPO (บอตที่ทดสอบ, อ่านอย่างเดียว) = ค่าของตัวแปร `BOT_REPO` หรือ `../thai-anti-scam-ai` / `~/CloneProject/thai-anti-scam-ai` ถ้าไม่ได้ตั้ง

## ข้อห้าม
1. ห้ามสร้าง แก้ หรือลบไฟล์ใน REPO
2. ห้ามใช้ Git
3. ห้ามติดตั้ง Package — ใช้ `python3 -B` กับ Standard Library
4. ข้อมูลสมมติเท่านั้น: ห้ามชื่อจริง เบอร์โทร เลขบัญชี OTP รหัสผ่าน อีเมล หรือลิงก์จริง
5. ห้ามแก้หรือลบไฟล์ของรอบก่อน (`conversations-*`, `reports-*`, `autochat-*`, `review*`, `approved-*`)
6. ห้ามเปิด/อ่านข้อมูล Held-out (`~/thai-ai-heldout/` หรือไฟล์ที่ผู้ใช้บอกว่าเป็นชุดวัดผล) และห้ามรัน `eval_real.py`
7. ห้ามตัดสินแทนคนใน `review_cli.py` — ขั้นตรวจเป็นของคนเท่านั้น

## งานหนึ่งรอบ
ทำตาม `ai-tester-prompt.md` โดยใช้ชื่อตัวเองตัวพิมพ์เล็กเป็น `<ai>` (เช่น `codex`, `claude`, `gemini`)
และเลขรอบ `<N>` = เลขที่มากที่สุดของ `conversations-<ai>-*.json` + 1

## รูปแบบไฟล์บทสนทนา
```json
[{"title": "...", "turns": [{"input": "ข้อความ", "expect": "GREETING", "meaning": "เจตนา", "note": ""}]}]
```
- แต่ละ `title` คือหนึ่ง Session ใหม่ (บอตจำชื่อข้าม turn ภายใน title เดียวกัน)
- `expect` ที่ใช้ได้:
  - Intent: `GREETING` `BOT_IDENTITY` `BOT_CAPABILITIES` `THANKS` `FAREWELL` `HELP` `UNKNOWN` `EMPTY_INPUT`
  - Name Memory: `SET` `REPEATED` `CONFLICT` `CORRECTED` `UNKNOWN_NAME` `RECALLED` `CONFIRMED_MATCH`
    `CONFIRMED_MISMATCH` `INVALID_NAME` `CLARIFY` `WITHDRAWAL_UNSUPPORTED` `THIRD_PARTY_ACKNOWLEDGED`
- คุยเล่นที่ยังไม่มี Intent (กินยัง, ทำไรอยู่) → `UNKNOWN` + note `new_intent_candidate`
- ไม่แน่ใจ → note `ambiguous` (อย่าเดา)
- ตรวจไฟล์ก่อนรันเสมอ: `python3 -B validate_conversations.py <ไฟล์>`

## ผลลัพธ์ของ Report
ทุก /report ที่สร้างโดย AI ติดป้าย `[AI-generated]` ใช้หาปัญหาเท่านั้น **ห้ามอ้างเป็น Accuracy**
