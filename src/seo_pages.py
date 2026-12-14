# Static Thai pages that Google can read (the showroom itself is a 3D app with little text).
# Run: python3 src/seo_pages.py   -> writes custom-football-jersey/, fishing-shirt/, price/, sitemap.xml, robots.txt
# Prices here are copied from PRICE in src/src.html (sale price 1-50 pcs). Change both together.
import json, os, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://n7sportwear.com'
LINE = 'https://lin.ee/UiNQcqM'
TODAY = datetime.date.today().isoformat()

CSS = """
:root{--bg:#efeeea;--card:#f8f7f4;--ink:#17171a;--mute:#625f59;--line:rgba(0,0,0,.12);--go:#06c755;--max:1120px;--pad:clamp(18px,4vw,40px);--r:14px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.7 "IBM Plex Sans Thai",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}img{display:block;max-width:100%;height:auto}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
header{position:sticky;top:0;z-index:5;background:rgba(239,238,234,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;height:64px}
header img{height:26px;width:auto}
nav{display:flex;gap:22px;font-size:15px}nav a{text-decoration:none;color:var(--mute);background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .25s,color .2s}
nav a:hover,nav a[aria-current]{color:var(--ink);background-size:100% 1px}
h1,h2,h3{font-family:"Chakra Petch","IBM Plex Sans Thai",sans-serif;line-height:1.2;margin:0 0 .5em;letter-spacing:-.01em}
h1{font-size:clamp(34px,5.4vw,60px);font-weight:700}h2{font-size:clamp(26px,3.4vw,38px);font-weight:700}h3{font-size:19px;font-weight:600}
.hero{min-height:calc(100svh - 64px);display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(24px,4vw,56px);align-items:center;padding:40px 0}
.hero p.lead{font-size:clamp(17px,1.6vw,19px);color:var(--mute);max-width:34em}
.fact{display:inline-block;font-weight:600;border:1px solid var(--ink);border-radius:999px;padding:4px 14px;margin:0 0 18px;font-size:14px}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 22px;border-radius:999px;font-weight:600;text-decoration:none;border:1px solid var(--ink);transition:transform .15s,background .2s}
.btn:active{transform:scale(.97)}.btn.main{background:var(--ink);color:#fff}.btn.main:hover{background:#000}
.btn.line{background:#fff}.btn.line svg{width:20px;height:20px;fill:var(--go)}.btn.line:hover{background:#fff;border-color:var(--go)}
.shots{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.shots figure{margin:0;background:#fff;border-radius:var(--r);overflow:hidden;aspect-ratio:3/4}
.shots img{width:100%;height:100%;object-fit:contain;transition:transform .35s}.shots figure:hover img{transform:scale(1.03)}
section{padding:clamp(56px,9vw,104px) 0;border-top:1px solid var(--line)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px;transition:transform .2s}
.card:hover{transform:translateY(-2px)}.card p{margin:0;color:var(--mute)}
.steps{counter-reset:s;list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.steps li{counter-increment:s;border-top:2px solid var(--ink);padding-top:14px}.steps li::before{content:counter(s,decimal-leading-zero);font:700 15px "Chakra Petch",sans-serif;display:block;margin-bottom:6px}
table{width:100%;border-collapse:collapse;margin-top:24px;background:var(--card);border-radius:var(--r);overflow:hidden}
th,td{text-align:left;padding:13px 16px;border-bottom:1px solid var(--line);vertical-align:top}th{font-weight:600;background:#e7e5df}td.n{white-space:nowrap;font-weight:600}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}.tags span{background:#fff;border:1px solid var(--line);border-radius:999px;padding:4px 12px;font-size:14px}
details{border-bottom:1px solid var(--line);padding:16px 0}summary{cursor:pointer;font-weight:600;list-style:none;min-height:28px}summary::-webkit-details-marker{display:none}
summary::after{content:"+";float:right;font-weight:400}details[open] summary::after{content:"–"}details p{color:var(--mute);margin:.6em 0 0}
.note{color:var(--mute);font-size:14px;margin-top:14px}
.cta{text-align:center}.cta .btns{justify-content:center}
footer{border-top:1px solid var(--line);padding:32px 0;color:var(--mute);font-size:14px}footer .wrap{display:flex;flex-wrap:wrap;gap:10px 28px;justify-content:space-between}
@media(max-width:900px){.hero{grid-template-columns:1fr;min-height:0}.grid{grid-template-columns:1fr 1fr}.steps{grid-template-columns:1fr 1fr}}
@media(max-width:560px){nav{display:none}.grid,.steps{grid-template-columns:1fr}.shots{grid-template-columns:repeat(3,1fr);gap:6px}th,td{padding:11px 10px;font-size:15px}.btn{width:100%;justify-content:center}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""

LINE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19.365 9.863c.349 0 .63.285.63.631 0 .345-.281.63-.63.63H17.61v1.125h1.755c.349 0 .63.283.63.63 0 .344-.281.629-.63.629h-2.386c-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63h2.386c.346 0 .627.285.627.63 0 .349-.281.63-.63.63H17.61v1.125h1.755zm-3.855 3.016c0 .27-.174.51-.432.596-.064.021-.133.031-.199.031-.211 0-.391-.09-.51-.25l-2.443-3.317v2.94c0 .344-.279.629-.631.629-.346 0-.626-.285-.626-.629V8.108c0-.27.173-.51.43-.595.06-.023.136-.033.194-.033.195 0 .375.104.495.254l2.462 3.33V8.108c0-.345.282-.63.63-.63.345 0 .63.285.63.63v4.771zm-5.741 0c0 .344-.282.629-.631.629-.345 0-.627-.285-.627-.629V8.108c0-.345.282-.63.63-.63.346 0 .628.285.628.63v4.771zm-2.466.629H4.917c-.345 0-.63-.285-.63-.629V8.108c0-.345.285-.63.63-.63.348 0 .63.285.63.63v4.141h1.756c.348 0 .629.283.629.63 0 .344-.282.629-.629.629M24 10.314C24 4.943 18.615.572 12 .572S0 4.943 0 10.314c0 4.811 4.27 8.842 10.035 9.608.391.082.923.258 1.058.59.12.301.079.766.038 1.08l-.164 1.02c-.045.301-.24 1.186 1.049.645 1.291-.539 6.916-4.078 9.436-6.975C23.176 14.393 24 12.458 24 10.314"/></svg>'

PAGES = [('custom-football-jersey', 'สั่งทำเสื้อฟุตบอล'), ('fishing-shirt', 'เสื้อตกปลา'), ('price', 'ราคา')]

def page(slug, title, desc, body, jsonld, crumb):
    nav = ''.join(f'<a href="/{s}/"{" aria-current=page" if s == slug else ""}>{n}</a>' for s, n in PAGES)
    ld = [{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"N7 Sportwear","item":SITE+"/"},
        {"@type":"ListItem","position":2,"name":crumb,"item":f"{SITE}/{slug}/"}]}] + jsonld
    return f'''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/{slug}/">
<meta property="og:type" content="website"><meta property="og:site_name" content="N7 Sportwear">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{slug}/"><meta property="og:image" content="{SITE}/og-cover.jpg?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/brand/icon-512.png" type="image/png"><link rel="apple-touch-icon" href="/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600;700&family=IBM+Plex+Sans+Thai:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap"><a href="/" aria-label="N7 Sportwear หน้าแรก"><img src="/brand/n7-sportwear.png" alt="N7 Sportwear" width="186" height="26"></a><nav>{nav}<a href="/">ออกแบบเสื้อ 3D</a></nav></div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap"><span>© N7 Sportwear · เสื้อกีฬาพิมพ์ลายสั่งทำ</span><span><a href="/">ออกแบบเสื้อ 3D</a> · <a href="/custom-football-jersey/">สั่งทำเสื้อฟุตบอล</a> · <a href="/fishing-shirt/">เสื้อตกปลา</a> · <a href="/price/">ราคา</a> · <a href="{LINE}" rel="noopener">LINE</a></span></div></footer>
</body>
</html>
'''

def shots(nums, alt):
    return '<div class="shots">' + ''.join(
        f'<figure><img src="/g/{n:03d}.jpg" alt="{alt}" loading="{"eager" if i < 3 else "lazy"}" width="525" height="700"></figure>'
        for i, n in enumerate(nums)) + '</div>'

def btns(main_text='ออกแบบเสื้อเองแบบ 3D'):
    return f'<div class="btns"><a class="btn main" href="/">{main_text}</a><a class="btn line" href="{LINE}" rel="noopener">{LINE_SVG}ขอราคาทาง LINE</a></div>'

def faq(items):
    html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in items]}
    return html, ld

FAB = ['เรียบไมโคร', 'เม็ดข้าวโพด', 'เม็ดข้าวสาร', 'ดาวกระจาย', 'ตารางเล็ก', 'รังผึ้ง', 'สายฝน', 'ริ้วเงา', 'ผ้า X', 'ม้าลาย', 'ตาข่าย', 'ริ้วตรง']
COL = ['คอกลม', 'คอกลมไขว้', 'คอกลมเปลือย', 'คอวี', 'คอวีไขว้', 'คอวีตัดชน', 'คอวาย', 'คอวี 5 เหลี่ยม', 'คอวีซ้อน', 'คอปก', 'คอวีปก', 'คอจีน', 'คอปกซิป']
tags = lambda xs: '<div class="tags">' + ''.join(f'<span>{x}</span>' for x in xs) + '</div>'

def product_ld(name, desc, low, high, img):
    return {"@context":"https://schema.org","@type":"Product","name":name,"description":desc,"brand":{"@type":"Brand","name":"N7 Sportwear"},
            "image":[f"{SITE}/g/{n:03d}.jpg" if isinstance(n, int) else SITE + n for n in img],
            "offers":{"@type":"AggregateOffer","priceCurrency":"THB","lowPrice":str(low),"availability":"https://schema.org/InStock","url":SITE+"/"}}

# ---------- สั่งทำเสื้อฟุตบอล ----------
q1 = [
    ('สั่งทำเสื้อฟุตบอลขั้นต่ำกี่ตัว', 'ขั้นต่ำ 5 ตัว ถ้าสั่งน้อยกว่า 5 ตัว มีค่าทำแบบ 300 บาทต่อแบบ'),
    ('เสื้อฟุตบอลสั่งทำราคาเท่าไร', 'เสื้อฟุตบอลพิมพ์ลายทั้งตัว ผ้าเรียบไมโคร คอกลม เริ่มที่ 250 บาทต่อตัว (สั่ง 1–50 ตัว) คอบางแบบ ผ้าบางแบบ และแขนยาว (+50 บาท) มีบวกเพิ่ม ดูราคาจริงได้ทันทีตอนออกแบบบนเว็บ'),
    ('ใส่ชื่อ เบอร์ โลโก้ทีม สปอนเซอร์ได้ไหม', 'ได้ทั้งหมด เป็นงานพิมพ์ซับลิเมชั่นทั้งตัว ใส่ชื่อ เบอร์ โลโก้ สปอนเซอร์ หรือรูปอะไรก็ได้ ไม่คิดเพิ่มตามจำนวนสี'),
    ('ออกแบบเองไม่เป็น ทำยังไง', 'เลือกแบบตัวอย่างบนราวในเว็บแล้วแก้สี ใส่โลโก้ทีม หรือทักแอดมินทาง LINE ให้ทีม N7 ช่วยออกแบบให้'),
    ('มีกางเกงเข้าชุดไหม', 'มี กางเกงฟุตบอลพิมพ์ลายเข้าชุดกับเสื้อ ตัวละ 180 บาท เพิ่มได้ตอนออกแบบเสื้อ'),
]
f1, f1ld = faq(q1)
body1 = f'''
<div class="hero">
  <div>
    <span class="fact">ขั้นต่ำ 5 ตัว · เริ่ม 250 บาท</span>
    <h1>สั่งทำเสื้อฟุตบอล<br>ออกแบบเองแบบ 3D</h1>
    <p class="lead">เสื้อฟุตบอลพิมพ์ลายทั้งตัวสำหรับทีมฟุตบอล ทีมบริษัท โรงเรียน และงานกีฬาสี เลือกลาย สี คอ ผ้า ใส่โลโก้ ชื่อ เบอร์ แล้วเห็นเสื้อจริงแบบ 3D พร้อมราคาทันที</p>
    {btns()}
  </div>
  {shots([3, 15, 22, 17, 20, 6], 'เสื้อฟุตบอลสั่งทำ งานจริงของ N7 Sportwear')}
</div>
<section>
  <h2>ทำไมสั่งเสื้อทีมกับ N7</h2>
  <div class="grid">
    <div class="card"><h3>เห็นเสื้อก่อนสั่ง</h3><p>ออกแบบบนเสื้อ 3D หมุนดูได้รอบตัว ซูมดูเนื้อผ้าได้ ไม่ต้องรอแบบไปกลับหลายรอบ</p></div>
    <div class="card"><h3>พิมพ์ได้ทุกอย่าง</h3><p>พิมพ์ซับลิเมชั่นทั้งตัว ลายเต็มตัว โลโก้ สปอนเซอร์ ชื่อ เบอร์ สีไม่ลอก ไม่คิดเพิ่มตามจำนวนสี</p></div>
    <div class="card"><h3>รู้ราคาทันที</h3><p>ราคาขึ้นตามที่เลือกจริงทุกขั้น คอ ผ้า แขนยาว ไซซ์ และจำนวน</p></div>
  </div>
</section>
<section>
  <h2>สั่งทำเสื้อฟุตบอลใน 4 ขั้น</h2>
  <ol class="steps">
    <li><h3>เลือกแบบ</h3>เริ่มจากเสื้อเปล่าหรือแบบตัวอย่างบนราว</li>
    <li><h3>แต่งเสื้อ</h3>ลาย สี คอ ผ้า โลโก้ทีม ชื่อ เบอร์</li>
    <li><h3>ใส่รายชื่อทีม</h3>ชื่อ เบอร์ ไซซ์ของแต่ละคน</li>
    <li><h3>ส่งแบบทาง LINE</h3>แอดมินยืนยันแบบ ราคา และวันส่ง</li>
  </ol>
</section>
<section>
  <h2>คอเสื้อและเนื้อผ้าให้เลือก</h2>
  <h3 style="margin-top:22px">คอเสื้อ</h3>{tags(COL)}
  <h3 style="margin-top:28px">เนื้อผ้า</h3>{tags(FAB)}
  <p class="note">ปกทอ แขนทอ และโลโก้ 3D แบบติดนูน (+25 บาทต่อจุด) เลือกเพิ่มได้ในเว็บ</p>
</section>
<section>
  <h2>คำถามที่พบบ่อย</h2>
  {f1}
</section>
<section class="cta">
  <h2>เริ่มออกแบบเสื้อทีมของคุณ</h2>
  {btns('เริ่มออกแบบเสื้อฟุตบอล')}
</section>'''
write1 = page('custom-football-jersey',
    'สั่งทำเสื้อฟุตบอล ออกแบบเองแบบ 3D ขั้นต่ำ 5 ตัว | N7 Sportwear',
    'สั่งทำเสื้อฟุตบอล เสื้อทีม พิมพ์ลายทั้งตัว ออกแบบเองบนเสื้อ 3D เลือกลาย สี คอ ผ้า ใส่โลโก้ ชื่อ เบอร์ เริ่มตัวละ 250 บาท ขั้นต่ำ 5 ตัว',
    body1, [f1ld, product_ld('เสื้อฟุตบอลสั่งทำ พิมพ์ลายทั้งตัว', 'เสื้อฟุตบอลพิมพ์ซับลิเมชั่นทั้งตัว ออกแบบเองได้ ใส่ชื่อ เบอร์ โลโก้', 250, 450, [3, 15, 22])],
    'สั่งทำเสื้อฟุตบอล')

# ---------- เสื้อตกปลา ----------
q2 = [
    ('เสื้อตกปลาสั่งทำราคาเท่าไร', 'เสื้อตกปลาคอตั้ง 340 บาท แบบมีฮู้ด 440 บาท ถ้าเพิ่มผ้าปิดปากในฮู้ด +10 บาท (ราคาต่อตัว สั่ง 1–50 ตัว)'),
    ('สั่งทำเสื้อตกปลาขั้นต่ำกี่ตัว', 'ขั้นต่ำ 5 ตัว ถ้าน้อยกว่า 5 ตัว มีค่าทำแบบ 300 บาทต่อแบบ'),
    ('ใส่โลโก้ร้าน ชื่อกลุ่ม หรือรูปปลาได้ไหม', 'ได้ พิมพ์ซับลิเมชั่นทั้งตัว อัปโหลดรูปหรือโลโก้ขึ้นบนเสื้อในเว็บแล้ววางตำแหน่งเองได้'),
]
f2, f2ld = faq(q2)
body2 = f'''
<div class="hero">
  <div>
    <span class="fact">คอตั้ง 340 · ฮู้ด 440 บาท</span>
    <h1>สั่งทำเสื้อตกปลา<br>พิมพ์ลายทั้งตัว</h1>
    <p class="lead">เสื้อตกปลาแขนยาว ซิปครึ่งอก เลือกแบบคอตั้งหรือมีฮู้ด เพิ่มผ้าปิดปากในฮู้ดได้ สำหรับกลุ่มตกปลา ร้านอุปกรณ์ และงานแข่ง ออกแบบลายและใส่โลโก้เองบนเว็บ</p>
    {btns('ออกแบบเสื้อตกปลา')}
  </div>
  <figure style="margin:0"><img src="/og-cover.jpg?v=2" alt="ออกแบบเสื้อตกปลาและเสื้อทีมแบบ 3D บนเว็บ N7 Sportwear" width="1200" height="630" style="border-radius:14px"></figure>
</div>
<section>
  <h2>แบบเสื้อตกปลา</h2>
  <table>
    <tr><th>แบบ</th><th>รายละเอียด</th><th>ราคา/ตัว</th></tr>
    <tr><td>คอตั้ง</td><td>แขนยาว ซิปครึ่งอก คอตั้งกันแดด</td><td class="n">340 บาท</td></tr>
    <tr><td>มีฮู้ด</td><td>แขนยาว ซิปครึ่งอก ฮู้ดคลุมหัว</td><td class="n">440 บาท</td></tr>
    <tr><td>ฮู้ด + ผ้าปิดปาก</td><td>ผ้าปิดปากต่อจากฮู้ด</td><td class="n">450 บาท</td></tr>
  </table>
  <p class="note">ราคาสั่ง 1–50 ตัว ขั้นต่ำ 5 ตัว</p>
</section>
<section>
  <h2>คำถามที่พบบ่อย</h2>
  {f2}
</section>
<section class="cta"><h2>ออกแบบเสื้อตกปลาของกลุ่มคุณ</h2>{btns('เริ่มออกแบบเสื้อตกปลา')}</section>'''
write2 = page('fishing-shirt',
    'สั่งทำเสื้อตกปลา คอตั้ง มีฮู้ด พิมพ์ลายทั้งตัว | N7 Sportwear',
    'สั่งทำเสื้อตกปลาแขนยาว ซิปครึ่งอก แบบคอตั้งหรือมีฮู้ด เพิ่มผ้าปิดปากได้ พิมพ์ลายทั้งตัว ใส่โลโก้กลุ่ม ออกแบบเองแบบ 3D เริ่ม 340 บาท ขั้นต่ำ 5 ตัว',
    body2, [f2ld, product_ld('เสื้อตกปลาสั่งทำ', 'เสื้อตกปลาแขนยาว ซิปครึ่งอก คอตั้งหรือมีฮู้ด พิมพ์ลายทั้งตัว', 340, 450, ['/og-cover.jpg'])],
    'เสื้อตกปลา')

# ---------- ราคา ----------
ROWS = [('เสื้อฟุตบอล คอกลม ผ้าเรียบไมโคร', 'เริ่ม 250'), ('แขนยาว', '+50'), ('โปโล (คอปก)', 'เริ่ม 290'), ('เสื้อเบสบอล', '360'),
        ('กางเกงฟุตบอล', '180'), ('เสื้อตกปลา คอตั้ง / มีฮู้ด', '340 / 440'), ('ชุดวอร์ม (piste)', '470'),
        ('แจ็คเก็ต ไม่มีฮู้ด / มีฮู้ด', '640 / 740'), ('เอี๊ยม', 'เริ่ม 180'), ('กระเป๋าหูรูด', '300'), ('กระเป๋าผ้า', '400'),
        ('ถุงเท้า', '80–90'), ('โลโก้ 3D ติดนูน', '+25 ต่อจุด')]
q3 = [
    ('ราคานี้รวมพิมพ์ชื่อ เบอร์ โลโก้หรือยัง', 'รวมแล้ว เป็นงานพิมพ์ซับลิเมชั่นทั้งตัว ไม่คิดเพิ่มตามจำนวนสีหรือจำนวนโลโก้ที่พิมพ์'),
    ('อะไรทำให้ราคาเพิ่ม', 'แบบคอ เนื้อผ้า แขนยาว ไซซ์ใหญ่ และโลโก้ 3D ติดนูน ราคาจริงขึ้นให้ดูทันทีตอนออกแบบบนเว็บ'),
    ('สั่งน้อยกว่า 5 ตัวได้ไหม', 'ได้ มีค่าทำแบบ 300 บาทต่อแบบ'),
]
f3, f3ld = faq(q3)
rows = ''.join(f'<tr><td>{a}</td><td class="n">{b} บาท</td></tr>' for a, b in ROWS)
body3 = f'''
<div class="hero" style="min-height:0;grid-template-columns:1fr">
  <div>
    <span class="fact">ราคาต่อตัว สั่ง 1–50 ตัว</span>
    <h1>ราคาเสื้อทีมสั่งทำ</h1>
    <p class="lead">ราคาเสื้อฟุตบอล โปโล เสื้อตกปลา แจ็คเก็ต และอุปกรณ์ทีม พิมพ์ลายทั้งตัว ขั้นต่ำ 5 ตัว ออกแบบบนเว็บแล้วเห็นราคาจริงตามที่เลือกทันที</p>
    {btns('ออกแบบแล้วดูราคาจริง')}
  </div>
</div>
<section style="border-top:0;padding-top:0">
  <table><tr><th>สินค้า</th><th>ราคา</th></tr>{rows}</table>
  <p class="note">ราคาอาจเปลี่ยนตามแบบคอและเนื้อผ้าที่เลือก ราคาที่ถูกต้องที่สุดคือราคาที่เว็บคำนวณให้ตอนออกแบบ</p>
</section>
<section><h2>คำถามที่พบบ่อย</h2>{f3}</section>
<section class="cta"><h2>อยากรู้ราคาแบบของคุณ</h2>{btns('ออกแบบเสื้อแล้วดูราคา')}</section>'''
write3 = page('price', 'ราคาเสื้อทีมสั่งทำ เสื้อฟุตบอล โปโล เสื้อตกปลา | N7 Sportwear',
    'ราคาสั่งทำเสื้อฟุตบอลเริ่ม 250 บาท โปโล เสื้อเบสบอล กางเกง เสื้อตกปลา แจ็คเก็ต เอี๊ยม กระเป๋า ถุงเท้า พิมพ์ลายทั้งตัว ขั้นต่ำ 5 ตัว',
    body3, [f3ld], 'ราคา')

for slug, html in [('custom-football-jersey', write1), ('fishing-shirt', write2), ('price', write3)]:
    os.makedirs(os.path.join(root, slug), exist_ok=True)
    open(os.path.join(root, slug, 'index.html'), 'w', encoding='utf-8').write(html)

urls = [('/', '1.0'), ('/custom-football-jersey/', '0.9'), ('/price/', '0.8'), ('/fishing-shirt/', '0.8'), ('/en/', '0.9'), ('/ja/', '0.9')]
open(os.path.join(root, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in urls) + '</urlset>\n')
open(os.path.join(root, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /track/\n\nSitemap: {SITE}/sitemap.xml\n')
print('ok')
