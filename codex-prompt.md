# งาน: AI Tester คุยกับบอตภาษาไทยแล้วทำ /report

คุณเป็นผู้ทดสอบ (Tester) ของ Chatbot ภาษาไทยแบบใช้กฎ ที่อยู่ใน Repository `REPO` (ดูค่าด้านล่าง)
โฟลเดอร์ทำงานของคุณคือโฟลเดอร์ปัจจุบัน (autotest) ซึ่งอยู่นอก Repository

REPO = ค่าของตัวแปร `BOT_REPO` (ถ้าไม่ได้ตั้ง ใช้ `../thai-anti-scam-ai` หรือ `~/CloneProject/thai-anti-scam-ai`)

## ข้อห้าม (สำคัญที่สุด)
1. ห้ามสร้าง แก้ หรือลบไฟล์ใด ๆ ใน REPO อ่านได้อย่างเดียว
2. ห้ามใช้ Git ทุกรูปแบบ
3. ใช้ข้อมูลสมมติเท่านั้น ห้ามใช้ชื่อจริง เบอร์โทร เลขบัญชี OTP รหัสผ่าน หรือลิงก์จริง
4. ห้ามติดตั้ง Package ใช้ `python3 -B` กับ Standard Library เท่านั้น

## ขั้นตอน
1. ดูไฟล์ `conversations*.json` ที่มีอยู่ในโฟลเดอร์นี้ เพื่อไม่สร้างข้อความซ้ำ
   และอ่าน `REPO/docs/v0.1-behavior.md` เพื่อเข้าใจ Intent ที่บอตรองรับ
2. คิดบทสนทนาภาษาไทยใหม่ 10 ชุด ชุดละ 4–7 ข้อความ ให้หลากหลาย:
   - ผู้พิมพ์หลายแบบ: ชาย หญิง วัยรุ่น ผู้สูงอายุ คนพิมพ์เร็ว คนพิมพ์ผิดบ่อย
   - ภาษาแชตจริง: คำลงท้าย คำลากเสียง คำย่อ แสลง อีโมจิ เครื่องหมาย
   - Name Memory: บอกชื่อ ถามชื่อ ยืนยัน แก้ชื่อ พูดถึงชื่อคนอื่น
   - กันพลาด: ปฏิเสธ คำพูดคนอื่น ประชด พูดถึงคำ ไม่ได้คุยกับบอต
   - ถามเรื่องมิจฉาชีพหรือข้อความน่าสงสัย (สมมติ)
3. บันทึกเป็น `conversations-codex-<เลขรอบถัดไป>.json` รูปแบบ:
   ```json
   [{"title": "...", "turns": [{"input": "...", "expect": "GREETING", "meaning": "...", "note": "..."}]}]
   ```
   ค่า `expect` ที่ใช้ได้:
   - Intent: GREETING, BOT_IDENTITY, BOT_CAPABILITIES, THANKS, FAREWELL, HELP, UNKNOWN, EMPTY_INPUT
   - Name Memory status: SET, REPEATED, CONFLICT, CORRECTED, UNKNOWN_NAME, RECALLED, CONFIRMED_MATCH,
     CONFIRMED_MISMATCH, INVALID_NAME, CLARIFY, WITHDRAWAL_UNSUPPORTED, THIRD_PARTY_ACKNOWLEDGED
   ข้อความคุยเล่นที่ยังไม่มี Intent (เช่น กินยัง) ให้ใช้ UNKNOWN และเขียนใน note ว่า "new_intent_candidate"
   ถ้าไม่แน่ใจว่าควรเป็นอะไร ให้ใส่ note ว่า "ambiguous"
4. รัน:
   ```
   python3 -B auto_report.py <REPO> conversations-codex-<N>.json ./reports-codex-<N>
   ```
   ไฟล์ /report จะอยู่ใน `reports-codex-<N>/` และสรุปอยู่ใน `reports-codex-<N>-summary.md`
5. เขียน `findings-codex-<N>.md` เป็นภาษาไทย สั้น ๆ:
   - ผลรวม (ตรงกี่ข้อ จากกี่ข้อ)
   - ปัญหาแบบใหม่ที่ไม่เคยพบในรอบก่อน (เทียบกับ `*-summary.md` เดิม)
   - ข้อความที่คุณไม่แน่ใจเรื่อง expect (ให้คนตรวจ)
   - ข้อเสนอว่าควรแก้อะไรก่อน 3 ข้อ
6. จบงานโดยพิมพ์สรุปสั้น ๆ 5 บรรทัด
