# AI Autochat Summary

seed=1 · บทสนทนา 100 · ข้อความ 653 · ตรง 208 (32%) · ข้อความที่พลาดไม่ซ้ำ 316 · ไฟล์ /report 96

ทุกข้อความสร้างโดยอัตโนมัติจากคลังคำสมมติ ใช้หากรณีที่พลาด ห้ามใช้วัด Accuracy

## แยกตาม Intent ที่ถูกต้อง

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| FAREWELL | 4 | 100 | 96% |
| THANKS | 9 | 100 | 91% |
| GREETING | 10 | 100 | 90% |
| HELP | 8 | 74 | 89% |
| BOT_IDENTITY | 14 | 61 | 77% |
| BOT_CAPABILITIES | 20 | 75 | 73% |
| SET | 46 | 46 | 0% |
| RECALLED | 46 | 46 | 0% |
| UNKNOWN | 51 | 51 | 0% |

## แยกตามบุคลิกผู้พิมพ์

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| วัยรุ่น | 13 | 103 | 87% |
| ชายสุภาพ | 37 | 119 | 69% |
| หญิงทั่วไป | 47 | 134 | 65% |
| หญิงสุภาพ | 57 | 161 | 65% |
| ชายพิมพ์เร็ว | 54 | 136 | 60% |

## แยกตามลักษณะการพิมพ์

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| emoji | 0 | 67 | 100% |
| space_before_particle | 0 | 63 | 100% |
| exclaim | 0 | 69 | 100% |
| double_q | 0 | 19 | 100% |
| elongate | 5 | 75 | 93% |
| none | 152 | 309 | 51% |
| guard | 51 | 51 | 0% |

## แยกตามคำลงท้าย

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| ค้าบ | 0 | 28 | 100% |
| จ้า | 0 | 53 | 100% |
| ค่า | 0 | 23 | 100% |
| อะ | 0 | 14 | 100% |
| ครับ | 22 | 104 | 79% |
| ค่ะ | 34 | 134 | 75% |
| คะ | 14 | 48 | 71% |
| (none) | 30 | 98 | 69% |
| คับ | 11 | 32 | 66% |
| นะ | 46 | 68 | 32% |
| - | 51 | 51 | 0% |

## ตัวอย่างข้อความที่พลาด (ไม่ซ้ำ)

| ข้อความ | ควรเป็น | ได้จริง | บุคลิก | การพิมพ์ |
| --- | --- | --- | --- | --- |
| `สวัสดีค้าบ` | GREETING | UNKNOWN | ชายพิมพ์เร็ว | none |
| `ช่วยฉันหน่อยคับ :)` | HELP | UNKNOWN | ชายพิมพ์เร็ว | emoji |
| `ขอบคุณค้าบ` | THANKS | UNKNOWN | ชายพิมพ์เร็ว | none |
| `ลาก่อนคับ` | FAREWELL | UNKNOWN | ชายพิมพ์เร็ว | none |
| `สวัสดีจ้า` | GREETING | UNKNOWN | วัยรุ่น | none |
| `ทำอะไรได้บ้าง :)` | BOT_CAPABILITIES | UNKNOWN | วัยรุ่น | emoji |
| `ขอบคุณมากจ้า` | THANKS | UNKNOWN | วัยรุ่น | none |
| `แล้วพบกันใหม่จ้าา` | FAREWELL | UNKNOWN | วัยรุ่น | elongate |
| `สวัสดีค่ะ` | GREETING | UNKNOWN | หญิงทั่วไป | none |
| `ทำอะไรได้มั่ง` | BOT_CAPABILITIES | UNKNOWN | หญิงทั่วไป | none |
| `นี่คือบอตอะไรคะะะะ` | BOT_IDENTITY | UNKNOWN | หญิงทั่วไป | elongate |
| `ช่วยฉันหน่อย จ้า` | HELP | UNKNOWN | หญิงทั่วไป | space_before_particle |
| `ขอบคุณมากค่า!` | THANKS | UNKNOWN | หญิงทั่วไป | exclaim |
| `ขอตัวก่อน ค่ะ` | FAREWELL | UNKNOWN | หญิงทั่วไป | space_before_particle |
| `สวัสดี!` | GREETING | UNKNOWN | วัยรุ่น | exclaim |
| `ทำอะไรได้บ้างอะ` | BOT_CAPABILITIES | UNKNOWN | วัยรุ่น | none |
| `ขอความช่วยเหลือหน่อยนะ :)` | HELP | UNKNOWN | วัยรุ่น | emoji |
| `ขอบคุณมากนะ` | THANKS | UNKNOWN | วัยรุ่น | none |
| `ลาก่อน!` | FAREWELL | UNKNOWN | วัยรุ่น | exclaim |
| `หวัดดีจ้า!` | GREETING | UNKNOWN | วัยรุ่น | exclaim |
| `ช่วยฉันหน่อยจ้า` | HELP | UNKNOWN | วัยรุ่น | none |
| `ขอบคุณมากนะ😊` | THANKS | UNKNOWN | วัยรุ่น | emoji |
| `ไปก่อน` | FAREWELL | UNKNOWN | วัยรุ่น | none |
| `หวัดดี ค่ะ` | GREETING | UNKNOWN | หญิงสุภาพ | space_before_particle |
| `ทำอะไรได้บ้าง คะ` | BOT_CAPABILITIES | UNKNOWN | หญิงสุภาพ | space_before_particle |
| `ช่วยด้วยค่ะ` | HELP | UNKNOWN | หญิงสุภาพ | none |
| `ขอบใจค่ะ🙏` | THANKS | UNKNOWN | หญิงสุภาพ | emoji |
| `ลาก่อน ค่ะ` | FAREWELL | UNKNOWN | หญิงสุภาพ | space_before_particle |
| `สวัสดีตอนเช้าครับบ` | GREETING | UNKNOWN | ชายสุภาพ | elongate |
| `คุณคือใครครับ` | BOT_IDENTITY | UNKNOWN | ชายสุภาพ | none |
| `คุณช่วยอะไรได้บ้างครับ??` | BOT_CAPABILITIES | UNKNOWN | ชายสุภาพ | double_q |
| `ขอความช่วยเหลือหน่อย ครับ` | HELP | UNKNOWN | ชายสุภาพ | space_before_particle |
| `ขอบใจครับบบบบ` | THANKS | UNKNOWN | ชายสุภาพ | elongate |
| `หวัดดีค่ะ🙏` | GREETING | UNKNOWN | หญิงสุภาพ | emoji |
| `บาย ค่ะ` | FAREWELL | UNKNOWN | หญิงสุภาพ | space_before_particle |
| `สวัสดีตอนเช้านะ` | GREETING | UNKNOWN | วัยรุ่น | none |
| `คุณเป็นใคร` | BOT_IDENTITY | UNKNOWN | วัยรุ่น | none |
| `คุณช่วยอะไรได้บ้าง🙏` | BOT_CAPABILITIES | UNKNOWN | วัยรุ่น | emoji |
| `ขอบคุณมากจ้า!` | THANKS | UNKNOWN | วัยรุ่น | exclaim |
| `ขอตัวก่อน` | FAREWELL | UNKNOWN | วัยรุ่น | none |
| `สวัสดีนะ😊` | GREETING | UNKNOWN | วัยรุ่น | emoji |
| `ช่วยอะไรได้บ้างงง` | BOT_CAPABILITIES | UNKNOWN | วัยรุ่น | elongate |
| `คุณเป็นใครอะ` | BOT_IDENTITY | UNKNOWN | วัยรุ่น | none |
| `ช่วยหน่อยจ้า` | HELP | UNKNOWN | วัยรุ่น | none |
| `ขอบคุณสำหรับความช่วยเหลือจ้า!` | THANKS | UNKNOWN | วัยรุ่น | exclaim |
| `ไปก่อนนนนน` | FAREWELL | UNKNOWN | วัยรุ่น | elongate |
| `ทำอะไรได้มั่งคะะะะะ` | BOT_CAPABILITIES | UNKNOWN | หญิงทั่วไป | elongate |
| `ขอบใจจ้า!` | THANKS | UNKNOWN | หญิงทั่วไป | exclaim |
| `ไปก่อนจ้า` | FAREWELL | UNKNOWN | หญิงทั่วไป | none |
| `ชื่อไรครับบบบ` | BOT_IDENTITY | UNKNOWN | ชายสุภาพ | elongate |
| `ขอบใจครับบ` | THANKS | UNKNOWN | ชายสุภาพ | elongate |
| `ขอตัวก่อนครับ :)` | FAREWELL | UNKNOWN | ชายสุภาพ | emoji |
| `ขอบใจค้าบ!` | THANKS | UNKNOWN | ชายพิมพ์เร็ว | exclaim |
| `บาย คับ` | FAREWELL | UNKNOWN | ชายพิมพ์เร็ว | space_before_particle |
| `สวัสดีค่ะ😄` | GREETING | UNKNOWN | หญิงสุภาพ | emoji |
| `ช่วยด้วย ค่ะ` | HELP | UNKNOWN | หญิงสุภาพ | space_before_particle |
| `ขอบคุณมาก ค่ะ` | THANKS | UNKNOWN | หญิงสุภาพ | space_before_particle |
| `แล้วพบกันใหม่ค่ะ` | FAREWELL | UNKNOWN | หญิงสุภาพ | none |
| `ทักทายครับ😄` | GREETING | UNKNOWN | ชายสุภาพ | emoji |
| `ทำอะไรได้บ้างครับ??` | BOT_CAPABILITIES | UNKNOWN | ชายสุภาพ | double_q |
