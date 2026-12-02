# AI Autochat Summary

seed=2 · บทสนทนา 100 · ข้อความ 665 · ตรง 229 (34%) · ข้อความที่พลาดไม่ซ้ำ 341 · ไฟล์ /report 98

ทุกข้อความสร้างโดยอัตโนมัติจากคลังคำสมมติ ใช้หากรณีที่พลาด ห้ามใช้วัด Accuracy

## แยกตาม Intent ที่ถูกต้อง

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| FAREWELL | 5 | 100 | 95% |
| GREETING | 7 | 100 | 93% |
| HELP | 8 | 76 | 89% |
| THANKS | 16 | 100 | 84% |
| BOT_IDENTITY | 16 | 67 | 76% |
| BOT_CAPABILITIES | 25 | 70 | 64% |
| UNKNOWN | 58 | 58 | 0% |
| SET | 47 | 47 | 0% |
| RECALLED | 47 | 47 | 0% |

## แยกตามบุคลิกผู้พิมพ์

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| วัยรุ่น | 40 | 151 | 74% |
| ชายสุภาพ | 35 | 114 | 69% |
| หญิงสุภาพ | 60 | 165 | 64% |
| ชายพิมพ์เร็ว | 63 | 159 | 60% |
| หญิงทั่วไป | 31 | 76 | 59% |

## แยกตามลักษณะการพิมพ์

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| exclaim | 0 | 55 | 100% |
| double_q | 0 | 26 | 100% |
| space_before_particle | 0 | 44 | 100% |
| emoji | 0 | 84 | 100% |
| elongate | 3 | 81 | 96% |
| none | 168 | 317 | 47% |
| guard | 58 | 58 | 0% |

## แยกตามคำลงท้าย

| ค่า | ตรง | ทั้งหมด | % พลาด |
| --- | ---: | ---: | ---: |
| จ้า | 0 | 45 | 100% |
| อะ | 0 | 18 | 100% |
| ค้าบ | 0 | 31 | 100% |
| ค่า | 0 | 13 | 100% |
| ครับ | 18 | 97 | 81% |
| คับ | 8 | 38 | 79% |
| ค่ะ | 32 | 125 | 74% |
| คะ | 12 | 37 | 68% |
| (none) | 52 | 127 | 59% |
| นะ | 49 | 76 | 36% |
| - | 58 | 58 | 0% |

## ตัวอย่างข้อความที่พลาด (ไม่ซ้ำ)

| ข้อความ | ควรเป็น | ได้จริง | บุคลิก | การพิมพ์ |
| --- | --- | --- | --- | --- |
| `สวัสดีครับบบ` | GREETING | UNKNOWN | ชายสุภาพ | elongate |
| `ช่วยหน่อยครับ!` | HELP | UNKNOWN | ชายสุภาพ | exclaim |
| `ทำไรได้บ้างครับ??` | BOT_CAPABILITIES | UNKNOWN | ชายสุภาพ | double_q |
| `ขอบคุณครับบบบบ` | THANKS | UNKNOWN | ชายสุภาพ | elongate |
| `ขอตัวก่อน ครับ` | FAREWELL | UNKNOWN | ชายสุภาพ | space_before_particle |
| `หวัดดีนะ` | GREETING | UNKNOWN | วัยรุ่น | none |
| `คุณคือใครรร` | BOT_IDENTITY | UNKNOWN | วัยรุ่น | elongate |
| `ขอบคุณมากจ้า :)` | THANKS | UNKNOWN | วัยรุ่น | emoji |
| `บายจ้า😄` | FAREWELL | UNKNOWN | วัยรุ่น | emoji |
| `ทักทายค่ะ :)` | GREETING | UNKNOWN | หญิงสุภาพ | emoji |
| `ช่วยฉันหน่อย ค่ะ` | HELP | UNKNOWN | หญิงสุภาพ | space_before_particle |
| `ทำอะไรได้มั่งคะ??` | BOT_CAPABILITIES | UNKNOWN | หญิงสุภาพ | double_q |
| `ชื่ออะไรคะะะะะ` | BOT_IDENTITY | UNKNOWN | หญิงสุภาพ | elongate |
| `ขอบคุณมากค่ะ :)` | THANKS | UNKNOWN | หญิงสุภาพ | emoji |
| `ขอตัวก่อนค่ะ :)` | FAREWELL | UNKNOWN | หญิงสุภาพ | emoji |
| `หวัดดีค่ะ!` | GREETING | UNKNOWN | หญิงสุภาพ | exclaim |
| `ขอความช่วยเหลือหน่อยค่ะ😊` | HELP | UNKNOWN | หญิงสุภาพ | emoji |
| `นี่คือบอตอะไรคะ` | BOT_IDENTITY | UNKNOWN | หญิงสุภาพ | none |
| `ขอบคุณค่ะ😄` | THANKS | UNKNOWN | หญิงสุภาพ | emoji |
| `แล้วพบกันใหม่ค่ะ` | FAREWELL | UNKNOWN | หญิงสุภาพ | none |
| `สวัสดีค่ะะะะ` | GREETING | UNKNOWN | หญิงทั่วไป | elongate |
| `ขอบใจค่ะ😊` | THANKS | UNKNOWN | หญิงทั่วไป | emoji |
| `แล้วพบกันใหม่จ้า` | FAREWELL | UNKNOWN | หญิงทั่วไป | none |
| `ทักทายครับ😊` | GREETING | UNKNOWN | ชายสุภาพ | emoji |
| `คุณคือใครครับ` | BOT_IDENTITY | UNKNOWN | ชายสุภาพ | none |
| `ขอบใจ ครับ` | THANKS | UNKNOWN | ชายสุภาพ | space_before_particle |
| `ลาก่อน ครับ` | FAREWELL | UNKNOWN | ชายสุภาพ | space_before_particle |
| `สวัสดีจ้า :)` | GREETING | UNKNOWN | วัยรุ่น | emoji |
| `นี่คือบอตอะไรอะ🙏` | BOT_IDENTITY | UNKNOWN | วัยรุ่น | emoji |
| `ทำอะไรได้บ้างอะ😊` | BOT_CAPABILITIES | UNKNOWN | วัยรุ่น | emoji |
| `ขอบคุณสำหรับความช่วยเหลือจ้า!` | THANKS | UNKNOWN | วัยรุ่น | exclaim |
| `ขอตัวก่อน😄` | FAREWELL | UNKNOWN | วัยรุ่น | emoji |
| `ช่วยหน่อยค่ะะ` | HELP | UNKNOWN | หญิงสุภาพ | elongate |
| `ไปก่อนค่ะะ` | FAREWELL | UNKNOWN | หญิงสุภาพ | elongate |
| `หวัดดีนะ😄` | GREETING | UNKNOWN | วัยรุ่น | emoji |
| `ขอความช่วยเหลือหน่อยนะ🙏` | HELP | UNKNOWN | วัยรุ่น | emoji |
| `ขอความช่วยเหลือหน่อย` | HELP | UNKNOWN | ชายพิมพ์เร็ว | none |
| `ช่วยอะไรได้บ้างคับ??` | BOT_CAPABILITIES | UNKNOWN | ชายพิมพ์เร็ว | double_q |
| `คุณเป็นใคร` | BOT_IDENTITY | UNKNOWN | ชายพิมพ์เร็ว | none |
| `ขอบคุณมากคับ` | THANKS | UNKNOWN | ชายพิมพ์เร็ว | none |
| `ไปก่อนค้าบ` | FAREWELL | UNKNOWN | ชายพิมพ์เร็ว | none |
| `สวัสดีนะะะะ` | GREETING | UNKNOWN | วัยรุ่น | elongate |
| `ขอความช่วยเหลือหน่อย🙏` | HELP | UNKNOWN | วัยรุ่น | emoji |
| `ขอบคุณสำหรับความช่วยเหลือ!` | THANKS | UNKNOWN | วัยรุ่น | exclaim |
| `บาย` | FAREWELL | UNKNOWN | วัยรุ่น | none |
| `สวัสดีค่ะะ` | GREETING | UNKNOWN | หญิงสุภาพ | elongate |
| `ขอบคุณสำหรับความช่วยเหลือค่ะะ` | THANKS | UNKNOWN | หญิงสุภาพ | elongate |
| `ลาก่อนค่ะ!` | FAREWELL | UNKNOWN | หญิงสุภาพ | exclaim |
| `ทักทายค่ะ` | GREETING | UNKNOWN | หญิงสุภาพ | none |
| `ชื่อไรคะ🙏` | BOT_IDENTITY | UNKNOWN | หญิงสุภาพ | emoji |
| `ขอบคุณมากค่ะะะะะ` | THANKS | UNKNOWN | หญิงสุภาพ | elongate |
| `บายค่ะ` | FAREWELL | UNKNOWN | หญิงสุภาพ | none |
| `ทักทายจ้าาาาา` | GREETING | UNKNOWN | หญิงทั่วไป | elongate |
| `ขอบคุณมากค่า` | THANKS | UNKNOWN | หญิงทั่วไป | none |
| `ลาก่อนจ้า🙏` | FAREWELL | UNKNOWN | หญิงทั่วไป | emoji |
| `สวัสดีตอนเช้าค้าบ` | GREETING | UNKNOWN | ชายพิมพ์เร็ว | none |
| `ช่วยหน่อยยย` | HELP | UNKNOWN | ชายพิมพ์เร็ว | elongate |
| `คุณชื่ออะไรคับ??` | BOT_IDENTITY | UNKNOWN | ชายพิมพ์เร็ว | double_q |
| `ขอบคุณสำหรับความช่วยเหลือค้าบ😊` | THANKS | UNKNOWN | ชายพิมพ์เร็ว | emoji |
| `ทักทาย ครับ` | GREETING | UNKNOWN | ชายสุภาพ | space_before_particle |
