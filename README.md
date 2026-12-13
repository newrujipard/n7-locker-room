# N7 Locker Room

โชว์รูมเสื้อ 3D ของ N7 Sportwear ให้ลูกค้าเลือกแบบ ออกแบบเสื้อเอง ดูราคา เข้าสู่ระบบเก็บแบบ และส่งแบบให้แอดมินทาง LINE
พร้อมหน้าหลังบ้านสำหรับทีม (นิว เบส ออม) ดูแบบที่ลูกค้าส่งมาและโหลดไฟล์ส่งโรงงาน

- โชว์รูม: https://n7sportwear.com/
- หลังบ้าน: https://n7sportwear.com/admin/ (ล็อกอิน Google เฉพาะอีเมลทีม)
- เปิดแบบของลูกค้าในโหมดแอดมิน: `https://n7sportwear.com/?admin=N7-XXXX`

## โครงไฟล์

| ที่ | คืออะไร |
|---|---|
| `src/src.html` | ซอร์สหน้าโชว์รูม (แก้ที่นี่) |
| `src/assets.json`, `src/gallery.json` | รูปโลโก้ ผ้า แท็ก และแกลเลอรี ที่ฝังเข้าไปตอน build |
| `src/admin/admin.src.html` | ซอร์สหน้าหลังบ้าน (แก้ที่นี่) |
| `src/build.py` | สร้าง `index.html` และ `admin/index.html` จากซอร์ส: `python3 src/build.py` |
| `src/codes.md` | รหัสลาย (P) ลายพื้นหลัง (B) คอ (K) ชุดสี (C) |
| `index.html`, `admin/index.html` | ไฟล์ที่ขึ้นเว็บจริง (สร้างจาก build อย่าแก้ตรง) |
| `*.json`, `*.jpg`, `ao.png`, `g/` | โมเดล 3D (เสื้อ กางเกง คอ ฮู้ด) รูปผ้า และรูปตู้โชว์ |
| `backend/` | ตั้งค่า Firebase (โปรเจกต์ `n7-locker-room`): กฎฐานข้อมูล `firestore.rules`, `storage.rules`, ทดสอบกฎ |
| `tools/` | เครื่องมือทดลองวางแบบลงแม่แบบ 2D ของโรงงาน Next (SVG/PDF → .ai) |

## วิธีแก้แล้วขึ้นเว็บ

1. แก้ `src/src.html` หรือ `src/admin/admin.src.html`
2. รัน `python3 src/build.py`
3. commit แล้ว push เข้า `main` GitHub Pages จะอัปเดตเองภายใน 1–2 นาที

กติกาทีม: แก้และให้คุณนิวดูก่อนเสมอ ขึ้นเว็บจริงเมื่อคุณนิวสั่ง

## ระบบหลังบ้าน (Firebase)

- ล็อกอิน: Google, ลิงก์ทางอีเมล, ผู้ใช้ไม่ระบุตัว (ตอนกดส่งแบบโดยไม่ล็อกอิน)
- ข้อมูล: `designs/{N7-XXXX}` = แบบเสื้อ 1 แบบ, `designs/{code}/admin/info` = สถานะงานและโน้ตของทีม (ลูกค้าไม่เห็น)
- แอดมิน = อีเมลในรายชื่อ (ร้าน นิว เบส ออม) ที่ยืนยันแล้ว ถ้าเพิ่มคน ต้องแก้ 3 ที่: `ADMINS` ใน `src/src.html`, ใน `src/admin/admin.src.html` และใน `backend/firestore.rules` (แล้ว publish กฎใน Firebase console)
- ค่า firebaseConfig ในโค้ดเป็นค่าสาธารณะ ไม่ใช่ความลับ ความปลอดภัยอยู่ที่ `firestore.rules`

## หน้า SEO (ให้ Google อ่าน)
- `src/seo_pages.py` สร้าง `custom-football-jersey/`, `fishing-shirt/`, `price/`, `sitemap.xml`, `robots.txt`: `python3 src/seo_pages.py`
- ราคาในหน้าเหล่านี้คัดจาก `PRICE` ใน `src/src.html` แก้ราคาเมื่อไรต้องแก้ทั้งสองที่
