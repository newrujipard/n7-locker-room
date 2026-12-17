/* ค่าจัดส่ง N7 (ใช้ร่วมกันในหลังบ้านและหน้าติดตามออเดอร์ของลูกค้า)
   - Flash Express: คิดจากน้ำหนักเสื้อ ตามตารางราคาจริงจากต้นทางกรุงเทพฯ (+ค่าน้ำมัน 3 บาท) ปัดขึ้นเป็นหลักสิบ
     20 ตัวขึ้นไปส่งฟรีเมื่อปลายทางอยู่ กทม.-ปริมณฑล; หนักเกิน 20 กก. แบ่งเป็นหลายกล่อง
   - Lalamove (ถึงในวันเดียว): ระยะทางจากร้าน x 1.3 (ถนนจริงอ้อมกว่าเส้นตรง) มอเตอร์ไซค์ถ้าไม่เกิน 20 กก. เกินนั้นใช้รถเก๋ง ไม่มีส่งฟรี
   - รับเอง / เรียกรถมารับเองที่บางบอน 3: 0 บาท
   ทีมแก้ตัวเลขได้ในแท็บตั้งค่า (S.set.ship) ค่าด้านล่างคือค่าเริ่มต้น */
const SHIP_DEF = {
  flashBkk:[30,40,40,50,50,70,80,100,110,130,140,160,170,190,200,220,230,250,260,280],   // 1-20 กก. ปลายทาง กทม.-ปริมณฑล
  flashUp:[40,50,50,60,60,70,80,90,100,110,120,130,140,150,160,170,180,190,200,210],     // 1-20 กก. ปลายทางต่างจังหวัด
  moto:[40,8], car:[90,10],        // Lalamove: ค่าเริ่ม + ต่อ กม.
  pcsFee:[[3,60],[5,80],[10,100]],   // อัตราเหมาของ Next ตามจำนวนตัว (ไม่เกิน 3 ตัว 60, 4-5 ตัว 80, 6-10 ตัว 100) เกิน 10 ตัวคิดตามน้ำหนักกล่อง แต่ไม่ต่ำกว่าขั้นสุดท้าย
  freeMin:20, origin:[13.6630, 100.4090]   // ร้าน บางบอน 3 (แก้พิกัดจริงได้ในตั้งค่า)
};
const SHIP_KG = { football:.2, run:.15, polo:.25, tee:.2, baseball:.25, hawaii:.2, fish:.25, piste:.45, jacket:.6, shorts:.15, bib:.1, bag:.12, tote:.15, sock:.06, other:.25 };
const SHIP_VIC = ['กรุงเทพมหานคร','นนทบุรี','ปทุมธานี','สมุทรปราการ','สมุทรสาคร','นครปฐม'];
const PROVINCES = ['กรุงเทพมหานคร','นนทบุรี','ปทุมธานี','สมุทรปราการ','สมุทรสาคร','นครปฐม','กระบี่','กาญจนบุรี','กาฬสินธุ์','กำแพงเพชร','ขอนแก่น','จันทบุรี','ฉะเชิงเทรา','ชลบุรี','ชัยนาท','ชัยภูมิ','ชุมพร','เชียงราย','เชียงใหม่','ตรัง','ตราด','ตาก','นครนายก','นครพนม','นครราชสีมา','นครศรีธรรมราช','นครสวรรค์','นราธิวาส','น่าน','บึงกาฬ','บุรีรัมย์','ประจวบคีรีขันธ์','ปราจีนบุรี','ปัตตานี','พระนครศรีอยุธยา','พะเยา','พังงา','พัทลุง','พิจิตร','พิษณุโลก','เพชรบุรี','เพชรบูรณ์','แพร่','ภูเก็ต','มหาสารคาม','มุกดาหาร','แม่ฮ่องสอน','ยะลา','ยโสธร','ร้อยเอ็ด','ระนอง','ระยอง','ราชบุรี','ลพบุรี','ลำปาง','ลำพูน','เลย','ศรีสะเกษ','สกลนคร','สงขลา','สตูล','สมุทรสงคราม','สระแก้ว','สระบุรี','สิงห์บุรี','สุโขทัย','สุพรรณบุรี','สุราษฎร์ธานี','สุรินทร์','หนองคาย','หนองบัวลำภู','อ่างทอง','อำนาจเจริญ','อุดรธานี','อุตรดิตถ์','อุทัยธานี','อุบลราชธานี'];
const SHIP_M = { flash:'Flash Express (2-3 วัน)', lala:'Lalamove ถึงในวันเดียว', pickup:'เรียกรถมารับเอง / รับที่ร้าน บางบอน 3' };
const shipCfg = s => { const c = Object.assign({}, SHIP_DEF, s || {}); ['flashBkk','flashUp'].forEach(k => { if (!Array.isArray(c[k]) || c[k].length < 20) c[k] = SHIP_DEF[k]; }); if (!Array.isArray(c.pcsFee) || !c.pcsFee.every(t => Array.isArray(t) && t.length === 2)) c.pcsFee = SHIP_DEF.pcsFee; return c; };
// items: [{ kind, qty, set }] -> pieces (garments counted for the free rule) and kg incl. 0.3 kg packing per box
function shipLoad(items){ let pcs = 0, kg = 0; (items || []).forEach(i => { const q = +i.qty || 0, k = SHIP_KG[i.kind] !== undefined ? SHIP_KG[i.kind] : SHIP_KG.other; kg += q*(k + (i.set ? SHIP_KG.shorts : 0)); if (!['bag','tote','sock'].includes(i.kind)) pcs += q; });
  const boxes = Math.max(1, Math.ceil(kg/19.5)); return { pcs, kg:Math.round((kg + .3*boxes)*10)/10, boxes }; }
function shipKm(cfg, lat, lng){ if (!isFinite(+lat) || !isFinite(+lng) || (!+lat && !+lng)) return null; const [a, b] = cfg.origin, R = 6371, r = x => x*Math.PI/180, dLa = r(lat - a), dLo = r(lng - b);
  const h = Math.sin(dLa/2)**2 + Math.cos(r(a))*Math.cos(r(lat))*Math.sin(dLo/2)**2; return Math.round(2*R*Math.asin(Math.sqrt(h))*1.3*10)/10; }
const up10 = n => Math.ceil(n/10)*10;
// -> { fee, free, note, kg, pcs, km }  (fee null = not enough info yet)
function shipQuote(to, items, set){ const c = shipCfg(set), L = shipLoad(items), m = (to || {}).method || 'flash', out = Object.assign({ fee:null, free:false, note:'' }, L);
  if (m === 'pickup'){ out.fee = 0; out.note = 'รับเองที่ร้าน'; return out; }
  if (m === 'lala'){ const km = shipKm(c, (to || {}).lat, (to || {}).lng); out.km = km; if (km === null){ out.note = (to || {}).link ? 'ร้านเปิดลิงก์แผนที่แล้วคิดค่าส่งให้' : 'ปักหมุดที่ส่งก่อน'; return out; }
    const car = L.kg > 20, [b, k] = car ? c.car : c.moto; out.fee = up10(b + k*km); out.note = (car ? 'รถเก๋ง' : 'มอเตอร์ไซค์') + ' ≈' + km + ' กม.'; return out; }
  const prov = (to || {}).prov || ''; if (!prov){ out.note = 'เลือกจังหวัดก่อน'; return out; }
  const vic = SHIP_VIC.includes(prov); if (vic && L.pcs >= c.freeMin){ out.fee = 0; out.free = true; out.note = 'ส่งฟรี ' + c.freeMin + ' ตัวขึ้นไป กทม.-ปริมณฑล'; return out; }
  const P = c.pcsFee.slice().sort((a, b) => a[0] - b[0]), tier = P.find(t => Math.max(1, L.pcs) <= t[0]);
  if (tier){ out.fee = tier[1]; out.note = 'เหมา ' + Math.max(1, L.pcs) + ' ตัว (ไม่เกิน ' + tier[0] + ' ตัว)'; return out; }
  const T = vic ? c.flashBkk : c.flashUp; let left = L.kg, fee = 0; for (let i = 0; i < L.boxes; i++){ const w = Math.min(20, Math.max(1, Math.ceil(left/(L.boxes - i)))); fee += T[w - 1]; left -= w; }
  out.fee = Math.max(fee, P.length ? P[P.length - 1][1] : 0); out.note = L.kg + ' กก.' + (L.boxes > 1 ? ' ' + L.boxes + ' กล่อง' : '') + (vic ? ' กทม.-ปริมณฑล' : ' ต่างจังหวัด'); return out; }
const shipText = to => { to = to || {}; return [to.name, to.tel, [to.addr, to.prov, to.zip].filter(Boolean).join(' '), to.lat ? 'แผนที่ https://maps.google.com/?q=' + (+to.lat).toFixed(6) + ',' + (+to.lng).toFixed(6) : to.link ? 'แผนที่ ' + to.link : ''].filter(Boolean).join('\n'); };
// coordinates from a pasted Google Maps link or 'lat, lng' text (short maps.app.goo.gl links carry none: those are kept as a link for the team to open)
function mapCoords(s){ s = String(s || ''); const P = [/@(-?\d{1,2}\.\d+),(-?\d{2,3}\.\d+)/, /!3d(-?\d{1,2}\.\d+)!4d(-?\d{2,3}\.\d+)/, /[?&](?:q|query|ll|destination|center)=(-?\d{1,2}\.\d+)(?:,|%2C)\s*(-?\d{2,3}\.\d+)/i, /(-?\d{1,2}\.\d{3,})\s*,\s*(-?\d{2,3}\.\d{3,})/];
  for (const r of P){ const m = s.match(r); if (m){ const a = +m[1], b = +m[2]; if (Math.abs(a) <= 90 && Math.abs(b) <= 180) return [a, b]; } } return null; }
