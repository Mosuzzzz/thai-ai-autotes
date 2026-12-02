# ใบตรวจ /report รวม

อ่าน 328 ไฟล์ · ข้อความที่บอตตอบผิด 684 แบบไม่ซ้ำ (คนจริง 0, AI 684)

**วิธีตรวจ:** ใส่ ✓ ถ้าเห็นด้วยกับ 'ควรเป็น', ✗ ถ้าคนไทยไม่พิมพ์แบบนี้หรือ AI ตั้งเจตนาผิด, หรือเขียน Intent ที่ถูกแทน

## สรุปตามสาเหตุ

| สาเหตุ | จำนวน | วิธีแก้ที่น่าจะได้ผล |
| --- | ---: | --- |
| ลากเสียง | 139 | ยุบอักษรซ้ำท้ายคำลงท้าย |
| มีอีโมจิหรืออีโมติคอน | 138 | ตัดอีโมจิท้ายข้อความออกจาก Canonical View |
| คำลงท้ายที่ไม่รองรับ | 113 | เพิ่มตารางคำลงท้าย หรือเทียบแกนคำโดยไม่สนคำลงท้าย |
| มีเครื่องหมาย ! หรือ ? ซ้ำ | 107 | ตัดหรือยุบเครื่องหมายท้ายข้อความ |
| คำ/ประโยคที่ไม่มีในกฎ | 94 | เพิ่มวลีในกฎ (ต้องคัดทีละคำ) |
| มีเว้นวรรค | 93 | ยุบช่องว่างก่อนคำลงท้าย / หลายช่อง |

## ลากเสียง (139)

| ตรวจ | ข้อความ | ควรเป็น | ได้จริง | ที่มา | พบ |
| --- | --- | --- | --- | --- | ---: |
| ☐ | `คุณช่วยอะไรได้บ้างครับบบบ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณช่วยอะไรได้บ้างงง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างครับบ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างครับบบบ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างงง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างงงง` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ช่วยเรื่องไรได้บ้างง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างครับบ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างครับบบบ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างคะะะะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างงง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างงงง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้มั่งคะะะะะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างครับบบบ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างคะะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างคะะะะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างงงง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างงงงง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใครครับบ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใครรร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณชื่ออะไรคะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณชื่ออะไรอะะะะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรครับบบบ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรคะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรคะะะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรคะะะะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรอะะะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรครับบบบ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรคะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรรรรร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไรครับบ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไรคะะะะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไรรร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนครับบบบบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนค่ะะะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ขอตัวก่อนค่ะะะะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนค่ะะะะะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนจ้าาาา` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายยยย` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนครับบบบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนคับบบบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค่ะะะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค่าาาา` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค้าบบบบบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนจ้าาาาา` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนนนน` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ครับบบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ครับบบบบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่จ้าา` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่จ้าาาา` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่่่่่` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนค่ะะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนค่ะะะะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนค้าบบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนจ้าา` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนนนนน` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ดีค้าบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ดีจ้าาา` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายค่ะะะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายจ้าาาาา` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายยย` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายยยยย` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีครับบ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีครับบบ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีครับบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีครับบบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีคร้าบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่ะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่ะะะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่าาา` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่าาาา` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าครับบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าครับบบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค่ะะ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีตอนเช้าค่ะะะะ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีตอนเช้าค่ะะะะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค้าบบบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าาาาา` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีนะะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีนะะะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีีี` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สหวัดดีคะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีครับบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีคร้าบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีคร้าบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีคับบบบบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีค่ะะะะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีนะะะะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีีี` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยครับบ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยค่ะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยค่ะะะ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ขอความช่วยเหลือหน่อยค่ะะะะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยค่าาาาา` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยค้าบบบบบ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยยย` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยครับบบ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยครับบบบบ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยจ้าาาา` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยนะะะะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยยย` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยค่ะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยนะะะะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยครับบบ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค่ะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค่ะะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค่ะะะะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค่าาาา` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค้าบบ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยยย` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยยยยย` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณครับบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณครับบบบบ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณค่ะะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณค่าาา` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณจ้าาา` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากกก` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมากกกกก` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากครับบบบบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค่ะะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค่ะะะะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค่ะะะะะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค้าบบบบบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากจ้าาาา` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือครับบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค่ะะ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค่ะะะะะ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค้าบบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือนะะะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือออ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจครับบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจครับบบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจครับบบบบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค่ะะะะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค้าบบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค้าบบบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจจจ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบใจจจจจ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจจ้าา` | THANKS | UNKNOWN | AI | 2 |

## มีอีโมจิหรืออีโมติคอน (138)

| ตรวจ | ข้อความ | ควรเป็น | ได้จริง | ที่มา | พบ |
| --- | --- | --- | --- | --- | ---: |
| ☐ | `คุณช่วยอะไรได้บ้างคะ🙏` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณช่วยอะไรได้บ้าง🙏` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ช่วยอะไรได้บ้างครับ🙏` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างคะ :)` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ช่วยอะไรได้บ้างคะ😄` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างคับ😄` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างอะ😄` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างอะ🙏` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้าง😊` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้าง🙏` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้าง :)` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างครับ😄` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างอะ😊` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้าง😊` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้าง🙏` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้มั่งคะ :)` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างอะ🙏` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใครคะ🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใครอะ😄` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณชื่ออะไรครับ🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณชื่ออะไรคะ😊` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใคร :)` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใครคะ🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใครอะ🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใคร🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไร :)` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรคะ😊` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรคะ🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรคะ🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรคับ :)` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรคับ😄` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรอะ😊` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไรคะ :)` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไรอะ🙏` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไร😊` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนครับ :)` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนคับ😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนค่ะ :)` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อน😄` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อน😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายครับ😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายค่ะ🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายค่า🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายจ้า😄` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายนะ🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บาย🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนครับ😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค่ะ :)` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ลาก่อนค่ะ😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค้าบ😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนจ้า🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อน🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ค่ะ😄` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ค่ะ😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ค่ะ🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่จ้า😄` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนครับ😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนค่า😄` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อน😊` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อน🙏` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ทักทายครับ :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายครับ😄` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายครับ😊` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายค่ะ :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายค่ะ🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายจ้า😄` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายนะ😄` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีครับ🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่ะ😄` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่ะ🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่าาา 🙃` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค้าบ :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค้าบ🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีจ้า :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้า :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าครับ🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค่ะ :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค่ะ😄` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค่ะ😊` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค้าบ🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าจ้า😄` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าจ้า😊` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีนะ😊` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีครับ :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีครับ🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีค่ะ🙏` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `หวัดดีค่า🙏` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีค้าบ :)` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีนะ😄` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีนะ😊` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดี😊` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ฮัลโหลคับบบ 😅` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อย :)` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยคับ🙏` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยค่ะ😊` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยค่า😄` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยนะ :)` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยนะ🙏` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อย😊` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อย🙏` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยคับ :)` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยค่า🙏` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อย😄` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยครับ😄` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยคับ😄` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยค่ะ😄` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วย🙏` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยครับ😄` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยครับ🙏` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค่ะ😊` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค้าบ :)` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยนะ :)` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อย😊` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณครับ :)` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณครับ😄` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณครับ🙏` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณค่ะ😄` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณค่ะ😊` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณค่ะ🙏` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค่ะ :)` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมากค่ะ😄` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค่ะ🙏` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค้าบ😊` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากจ้า :)` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากนะ😊` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมาก😄` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือครับ😊` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือคับ😊` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค่ะ😄` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค้าบ😊` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือ🙏` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจครับ😄` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบใจคับ :)` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค่ะ😄` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค่ะ😊` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค่ะ🙏` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบใจค่า🙏` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค้าบ😄` | THANKS | UNKNOWN | AI | 1 |

## คำลงท้ายที่ไม่รองรับ (113)

| ตรวจ | ข้อความ | ควรเป็น | ได้จริง | ที่มา | พบ |
| --- | --- | --- | --- | --- | ---: |
| ☐ | `คุณรับเรื่องอะไรได้บ้างคะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้มั่งคะ` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ช่วยอะไรได้บ้างอะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างอะ` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ทำอะไรได้มั่งอะ` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ทำไรได้บ้างอะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `บอตนี่ทำไรได้มั่งอะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใครคะ` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `นี่คือบอตอะไรคะ` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `นี่คุยกับคุณสมมติอยู่หรือเปล่าคะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `น้องชื่ออะไรคะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใครคับ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรคับ` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `ชื่ออะไรค่ะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณคือไรอะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใครอะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรอะ` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `ชื่อไรอะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นายชื่ออารายอะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นายชื่อไรอะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่ใครอะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ใครอะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `หนูชื่อใบเตยถูกไหมคะ` | CONFIRMED_MATCH | UNKNOWN | AI | 1 |
| ☐ | `บายคับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนคับ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อนคับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `บายค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ลาก่อนค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `แล้วพบกันใหม่ค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อนค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `บายค่า` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค่า` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ค่า` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนค้าบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายค้าบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค้าบ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `แล้วพบกันใหม่ค้าบ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อนค้าบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนจ้า` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `บายจ้า` | FAREWELL | UNKNOWN | AI | 3 |
| ☐ | `แล้วพบกันใหม่จ้า` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อนจ้า` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `บายนะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ลาก่อนนะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วเจอกันใหม่นะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนนะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปแล้วนะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีคร้าบ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีคะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ดีคับ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีตอนเช้าคับ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ขออนุญาตสอบถามค่ะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ดีค่ะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายค่ะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค่ะ` | GREETING | UNKNOWN | AI | 5 |
| ☐ | `หวัดดีค่ะ` | GREETING | UNKNOWN | AI | 4 |
| ☐ | `สวัสดีค่า` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `หวัดดีค่า` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายค้าบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีค้าบ` | GREETING | UNKNOWN | AI | 3 |
| ☐ | `สวัสดีตอนเช้าค้าบ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `หวัดดีค้าบ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีจ้ะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ดีจ้า` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีจ้า` | GREETING | UNKNOWN | AI | 3 |
| ☐ | `สวัสดีตอนเช้าจ้า` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `หวัดดีจ้า` | GREETING | UNKNOWN | AI | 3 |
| ☐ | `ทักทายนะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้านะ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `หวัดดีนะ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `ช่วยหน่อยได้ไหมคะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยคับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยคับ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยฉันหน่อยค่ะ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยด้วยค่ะ` | HELP | UNKNOWN | AI | 3 |
| ☐ | `ช่วยหนูหน่อยค่ะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `มีเรื่องอยากให้ช่วยค่ะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยค่า` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยค้าบ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค้าบ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยฉันหน่อยจ้า` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยหน่อยจ้า` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ขอความช่วยเหลือหน่อยนะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยนะ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยหน่อยนะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `เอ่อ...ผมชื่ออะไรนะ` | RECALLED | UNKNOWN | AI | 1 |
| ☐ | `เรียกผมว่าภูผานะคับ` | SET | UNKNOWN | AI | 1 |
| ☐ | `หนูชื่อลูกแก้วค่ะ` | SET | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณคร้าบ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณคะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณนะคะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากนะคะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `แต๊งกิ้วนะคะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากคับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือคับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณค่ะ` | THANKS | UNKNOWN | AI | 4 |
| ☐ | `ขอบคุณที่จำได้ค่ะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค่ะ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณค่า` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค่า` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบใจค่า` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณค้าบ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมากค้าบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณจ้า` | THANKS | UNKNOWN | AI | 3 |
| ☐ | `ขอบคุณมากจ้า` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือจ้า` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบใจจ้า` | THANKS | UNKNOWN | AI | 3 |
| ☐ | `ขอบคุณนะ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมากนะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือนะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ชื่อฉันอะไรนะคะ` | UNKNOWN_NAME | UNKNOWN | AI | 1 |
| ☐ | `ไม่ต้องจำชื่อฉันแล้วนะ` | WITHDRAWAL_UNSUPPORTED | UNKNOWN | AI | 1 |

## มีเครื่องหมาย ! หรือ ? ซ้ำ (107)

| ตรวจ | ข้อความ | ควรเป็น | ได้จริง | ที่มา | พบ |
| --- | --- | --- | --- | --- | ---: |
| ☐ | `คุณช่วยอะไรได้บ้าง??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณช่วยอะไรได้บ้างครับ??` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `คุณช่วยอะไรได้บ้างคะ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้าง??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างครับ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างคะ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้างคับ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างครับ??` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ทำอะไรได้บ้างคะ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้างอะ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้มั่ง??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้มั่งคะ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้มั่งคับ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างครับ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้างคะ??` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใคร??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใครครับ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณชื่ออะไร??` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `คุณชื่ออะไรครับ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณชื่ออะไรคับ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นบอตหรือคนกันแน่?!` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใครครับ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใครคะ??` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `คุณเป็นใครคับ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใครอะ??` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `ชื่ออะไร??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรครับ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรอะ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรคับ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไรอะ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไร??` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `นี่คือบอตอะไรคะ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไรอะ??` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนครับ!` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ขอตัวก่อนค้าบ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนจ้า!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนนะ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บาย!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายครับ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายคับ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บายค่ะ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อน!` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ลาก่อนครับ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนคับ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนค่ะ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ค่ะ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ค้าบ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่นะ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนครับ!` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อนค่ะ!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนค่า!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อนจ้า!` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ทักทาย!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายค่ะ!` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `ทักทายค่า!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายค้าบ!` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `ทักทายจ้า!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทายนะ!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดี!` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีครับ!` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีค่ะ!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้า!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค่ะ!` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีตอนเช้าค่า!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าค้าบ!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้าจ้า!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้านะ!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดี!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีครับ!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีค่ะ!` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `หวัดดีค้าบ!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีจ้า!` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อย!` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ขอความช่วยเหลือหน่อยครับ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อยค่ะ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อย!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยครับ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยค่ะ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยจ้า!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วย!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยครับ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยค่ะ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยค่า!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วยจ้า!` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยหน่อยครับ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยคับ!` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยหน่อยค่ะ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยค้าบ!` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณครับ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมาก!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค่ะ!` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมากค่า!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากค้าบ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากจ้า!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมากนะ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือคับ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค่ะ!` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือค้าบ!` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือจ้า!` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือนะ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจครับ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค่ะ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจค้าบ!` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจจ้า!` | THANKS | UNKNOWN | AI | 1 |

## คำ/ประโยคที่ไม่มีในกฎ (94)

| ตรวจ | ข้อความ | ควรเป็น | ได้จริง | ที่มา | พบ |
| --- | --- | --- | --- | --- | ---: |
| ☐ | `คุณช่วยตรวจว่าข้อความนี้เป็นมิจฉาชีพไหม` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณช่วยเรื่องมิจฉาชีพได้ไหมครับ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้มั่ง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยไรได้บ้าง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ตรวจจับมิจฉาชีพได้ไหม` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ทำอะไรเป็นบ้าง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้มั่ง` | BOT_CAPABILITIES | UNKNOWN | AI | 3 |
| ☐ | `ทำอะไรได้มั่งครับ` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ทำไรเป็นมั่ง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้มั่ง` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `บอตนี้ทำไรได้` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `มีความสามารถอะไรบ้าง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `เช็คแชทหลอกลวงได้มั้ย` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ใช้งานยังไง` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ใช้ทำอะไรได้` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ขอทราบชื่อหน่อยครับ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใครครับ` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `คุณชื่อไร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นคนหรือบอต` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นบอตหรอ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใคร` | BOT_IDENTITY | UNKNOWN | AI | 3 |
| ☐ | `ชื่ออะไรหรอ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออะไรเหรอ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่ออัลไล` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไร` | BOT_IDENTITY | UNKNOWN | AI | 4 |
| ☐ | `ชื่อไรครับ` | BOT_IDENTITY | UNKNOWN | AI | 3 |
| ☐ | `นายชื่ออะไร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `บอตชื่ออะไร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `เธอชื่ออะไร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `เป็นใคร` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อป้าคือมะยมใช่ไหม` | CONFIRMED_MISMATCH | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อน` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อนนะครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บาย` | FAREWELL | UNKNOWN | AI | 4 |
| ☐ | `บายครับ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `บ๊ายบาย` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ฝันดีครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `พอแค่นี้ก่อน` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ราตรีสวัสดิ์ครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อนครับ` | FAREWELL | UNKNOWN | AI | 3 |
| ☐ | `เจอกันใหม่ครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `แล้วเจอกัน` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วเจอกันครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อน` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อนนะครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปนอนละ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปละ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปล่ะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไว้คุยกันใหม่นะครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ดีครับ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทาย` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดี` | GREETING | UNKNOWN | AI | 3 |
| ☐ | `สวัสดีจ้ะหนู` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้า` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดีตอนเช้าครับ` | GREETING | UNKNOWN | AI | 3 |
| ☐ | `สวัสดีนะครับ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดีครับ` | GREETING | UNKNOWN | AI | 4 |
| ☐ | `อรุณสวัสดิ์ครับ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ฮัลโหล` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อย` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ขอความช่วยเหลือหน่อยครับ` | HELP | UNKNOWN | AI | 3 |
| ☐ | `ขอให้ช่วยหน่อยได้ไหมลูก` | HELP | UNKNOWN | AI | 1 |
| ☐ | `งงครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `งั้นช่วยแนะนำหน่อยได้ไหม` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อยครับ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยดูให้ทีครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วย` | HELP | UNKNOWN | AI | 4 |
| ☐ | `ช่วยที` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยทีครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยทีดิ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยผมหน่อย` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยได้มั้ยครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยได้ไหม` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อยได้ไหมครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยแนะนำหน่อย` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ต้องการความช่วยเหลือ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `มีเรื่องอยากให้ช่วยครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `รบกวนช่วยหน่อยครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `เริ่มยังไงดี` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ยังจำได้ไหมว่าฉันชื่ออะไร` | RECALLED | UNKNOWN | AI | 1 |
| ☐ | `ชื่อผมคือเมฆ` | REPEATED | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุงครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณที่ช่วยนะครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณนะครับ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมาก` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมากครับ` | THANKS | UNKNOWN | AI | 3 |
| ☐ | `ขอบคุณมากๆ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบพระคุณครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจ` | THANKS | UNKNOWN | AI | 3 |
| ☐ | `ขอบใจครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `แต๊งกิ้ว` | THANKS | UNKNOWN | AI | 2 |

## มีเว้นวรรค (93)

| ตรวจ | ข้อความ | ควรเป็น | ได้จริง | ที่มา | พบ |
| --- | --- | --- | --- | --- | ---: |
| ☐ | `คุณช่วยอะไรได้บ้าง ครับ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณช่วยอะไรได้บ้าง คะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณช่วยอะไรได้บ้าง อะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้าง คับ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ช่วยอะไรได้บ้าง อะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ถ้าเจอคนขอรหัสยืนยันในแชต คุณช่วยตรวจได้ไหม` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำอะไรได้บ้าง คะ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้าง ครับ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `ทำไรได้บ้าง คะ` | BOT_CAPABILITIES | UNKNOWN | AI | 2 |
| ☐ | `ทำไรได้บ้าง คับ` | BOT_CAPABILITIES | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใคร คะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณคือใคร อะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณชื่ออะไร ครับ` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `คุณชื่ออะไร คะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `คุณเป็นใคร คะ` | BOT_IDENTITY | UNKNOWN | AI | 2 |
| ☐ | `ชื่อไร ครับ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `ชื่อไร คับ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `นี่คือบอตอะไร อะ` | BOT_IDENTITY | UNKNOWN | AI | 1 |
| ☐ | `พี่สาวหนูชื่อลูกแก้วเหมือนกาน แต่หนูชื่อใบเตย` | CORRECTED | UNKNOWN | AI | 1 |
| ☐ | `อ๋อ ป้าชื่อมะลิค่ะ จำใหม่นะ` | CORRECTED | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อน ครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อน ค่ะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ขอตัวก่อน ค่า` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บาย คับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บาย ค่ะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `บาย จ้า` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `พอแล้วจ้า ไว้คุยกันใหม่` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อน ครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ลาก่อน ค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ลาก่อน จ้า` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `เข้าใจแล้วค่ะ ขอตัวก่อนนะคะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ ครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ คับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `แล้วพบกันใหม่ ค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `แล้วพบกันใหม่ ค้าบ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อน ครับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อน คับ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปก่อน ค่ะ` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อน ค่า` | FAREWELL | UNKNOWN | AI | 2 |
| ☐ | `ไปก่อน นะ` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ไปละ บัยย` | FAREWELL | UNKNOWN | AI | 1 |
| ☐ | `ทักทาย ครับ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทาย ค่า` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทาย จ้า` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ทักทาย นะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดี ครับ` | GREETING | UNKNOWN | AI | 3 |
| ☐ | `สวัสดี คับ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดี ค่ะ` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `สวัสดี จ้า` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีครับ ขอถามหน่อย` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้า ค่ะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `สวัสดีตอนเช้า ค่า` | GREETING | UNKNOWN | AI | 2 |
| ☐ | `หวัดดี ครับ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดี ค่ะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดี จ้า` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `หวัดดี นะ` | GREETING | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อย ครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ขอความช่วยเหลือหน่อย ค่ะ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยฉันหน่อย ครับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อย ค่ะ` | HELP | UNKNOWN | AI | 2 |
| ☐ | `ช่วยฉันหน่อย ค่า` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยฉันหน่อย จ้า` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วย คับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วย ค่ะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยด้วย นะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อย คับ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อย ค่ะ` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อย ค่า` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ช่วยหน่อย จ้า` | HELP | UNKNOWN | AI | 1 |
| ☐ | `ชื่อแก้วกัลยาค่ะ จำซ้ำอีกที` | REPEATED | UNKNOWN | AI | 1 |
| ☐ | `ป้าชื่อมะลิ เรียกป้าว่ามะลิก็ได้` | SET | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณ ครับ` | THANKS | UNKNOWN | AI | 3 |
| ☐ | `ขอบคุณ คับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณ ค่ะ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณ ค่า` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณ จ้า` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณครับ เดี๋ยวผมไปก่อน` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณจริงๆ นะคะ ไม่ได้ประชดค่ะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมาก ครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมาก คับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมาก ค่ะ` | THANKS | UNKNOWN | AI | 2 |
| ☐ | `ขอบคุณมาก นะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณมาก ๆ ค่ะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบคุณสำหรับความช่วยเหลือ ค้าบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจ ครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจ ค่ะ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจ ค้าบ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ขอบใจ จ้า` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `จำได้ด้วยหรอ ขอบคุณครับ` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `โอเค ขอบใจจ้า` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `โอเค ขอบใจมากก` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `ไม่เป็นไร ขอบคุณนะ บ๊ายบาย` | THANKS | UNKNOWN | AI | 1 |
| ☐ | `เพื่อนชื่อข้าวฟ่าง ไม่ใช่ชื่อผมนะ` | THIRD_PARTY_ACKNOWLEDGED | UNKNOWN | AI | 1 |
