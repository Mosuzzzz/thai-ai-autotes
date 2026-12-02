# สำหรับ AI แบบแชต (ChatGPT / Gemini / Claude บนเว็บ) ที่รันคำสั่งไม่ได้

คัดลอกทั้งหมดด้านล่างเส้นไปวางในแชต → AI ตอบเป็น JSON → บันทึกเป็นไฟล์ → รันคำสั่งท้ายไฟล์นี้เอง

---

คุณเป็นผู้ทดสอบ Chatbot ภาษาไทยแบบใช้กฎ ช่วยคิดบทสนทนาทดสอบ 10 ชุด ชุดละ 4–7 ข้อความ

Intent ที่บอตรองรับ:
- GREETING ทักทายบอต · BOT_IDENTITY ถามว่าบอตคือใคร/ชื่ออะไร · BOT_CAPABILITIES ถามว่าบอตทำอะไรได้
- THANKS ขอบคุณ · FAREWELL บอกลา · HELP ขอความช่วยเหลือทั่วไปที่ยังไม่ระบุเรื่อง
- UNKNOWN นอกขอบเขต, ปฏิเสธ ("ไม่ต้องช่วย"), คำพูดคนอื่น ("เขาบอกว่าสวัสดี"), ขอเรื่องเฉพาะ, คุยเล่นที่ยังไม่รองรับ
Name Memory (ผู้ใช้บอกชื่อตัวเอง): SET บอกชื่อครั้งแรก · RECALLED ถามชื่อตัวเอง · CONFIRMED_MATCH ยืนยันชื่อถูก
· CORRECTED แก้ชื่อ · THIRD_PARTY_ACKNOWLEDGED พูดถึงชื่อคนอื่น · WITHDRAWAL_UNSUPPORTED ขอให้ลืมชื่อ

ให้หลากหลาย: ชาย หญิง วัยรุ่น ผู้สูงอายุ คนพิมพ์ผิด คำลงท้าย ลากเสียง คำย่อ แสลง อีโมจิ เครื่องหมาย
ประโยคกันพลาด (ปฏิเสธ ประชด คำพูดคนอื่น) และคำถามเรื่องมิจฉาชีพ (สมมติ)

กติกา:
- ภาษาแชตที่คนไทยพิมพ์จริงเท่านั้น
- ข้อมูลสมมติ: ห้ามชื่อจริง เบอร์โทร เลขบัญชี OTP ลิงก์จริง
- ไม่แน่ใจ expect ให้ใส่ note "ambiguous"; คุยเล่นที่ไม่มี Intent ใช้ UNKNOWN + note "new_intent_candidate"

ตอบเป็น JSON อย่างเดียว ไม่มีคำอธิบาย ไม่มี ``` :
[{"title": "...", "turns": [{"input": "...", "expect": "GREETING", "meaning": "...", "note": ""}]}]

---

## หลังได้ JSON

```bash
cd ~/Project/thai-ai-autotest
pbpaste > conversations-chatgpt-1.json          # macOS: วาง JSON ที่คัดลอกไว้ลงไฟล์ (เปลี่ยนชื่อ AI/เลขรอบได้)
python3 -B validate_conversations.py conversations-chatgpt-1.json
python3 -B auto_report.py ~/CloneProject/thai-anti-scam-ai conversations-chatgpt-1.json ./reports-chatgpt-1
open reports-chatgpt-1-summary.md
```
