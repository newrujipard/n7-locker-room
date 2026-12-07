// builds a print-layout SVG: the design laid into the factory's own 2D template (vector outline, collar, seams),
// pattern as an embedded high-res image per panel, names / numbers / team name as vector outlines.
window.n7Vector = async function(tplText, fontBuf){
  const D = window.__dbg, k = D.shirtKit(), S = 4, Q = 1024*S;
  const font = opentype.parse(fontBuf);
  const mk = () => { const c = document.createElement('canvas'); c.width = c.height = Q; const x = c.getContext('2d'); x.scale(S, S); return [c, x]; };
  const kd = (o, dd) => Object.assign({}, k, o || {}, { d:Object.assign({}, k.d, { sleeveLen:'short', collar:'raw' }, dd || {}) });
  const img = (c, x0, y0, x1, y1, type) => { const o = document.createElement('canvas'); o.width = Math.round((x1 - x0)*S); o.height = Math.round((y1 - y0)*S); o.getContext('2d').drawImage(c, x0*S, y0*S, o.width, o.height, 0, 0, o.width, o.height); return o.toDataURL(type || 'image/jpeg', .92); };
  // template into the page so its geometry can be measured
  const host = document.createElement('div'); host.style.cssText = 'position:fixed;left:0;top:0;opacity:0;pointer-events:none'; host.innerHTML = tplText; document.body.append(host);
  const svg = host.querySelector('svg'), NS = 'http://www.w3.org/2000/svg', vb = svg.viewBox.baseVal;
  const ctm = el => svg.getScreenCTM().inverse().multiply(el.getScreenCTM());
  const rootPt = (el, x, y) => { const m = ctm(el), p = svg.createSVGPoint(); p.x = x; p.y = y; return p.matrixTransform(m); };
  const pts = el => { const L = el.getTotalLength(), P = []; for (let i = 0; i <= 400; i++){ const q = el.getPointAtLength(L*i/400); const r = rootPt(el, q.x, q.y); P.push([r.x, r.y]); } return P; };
  const bbox = P => { let a = [1e9, 1e9, -1e9, -1e9]; P.forEach(([x, y]) => { a = [Math.min(a[0], x), Math.min(a[1], y), Math.max(a[2], x), Math.max(a[3], y)]; }); return a; };
  const panels = [...svg.querySelectorAll('path')].filter(e => !e.closest('defs') && getComputedStyle(e).fill === 'rgb(35, 31, 32)' && getComputedStyle(e).stroke !== 'none').map(e => { const P = pts(e); return { e, P, b:bbox(P) }; });
  const midX = vb.x + vb.width/2, seen = {};
  const parts = []; panels.forEach(p => { const w = p.b[2] - p.b[0], h = p.b[3] - p.b[1], side = (p.b[0] + p.b[2])/2 < midX ? 'front' : 'back', key = side + p.b.map(Math.round).join();
    if (seen[key]){ p.e.style.fill = 'none'; return; } seen[key] = 1;
    if (h < 60) parts.push({ side, kind:'band', p });
    else if (w > 300) parts.push({ side, kind:'body', p });
    else { const bodyMid = side === 'front' ? vb.x + vb.width/4 : vb.x + vb.width*3/4; parts.push({ side, kind:(p.b[0] + p.b[2])/2 < bodyMid ? 'sleeveL' : 'sleeveR', p }); } });
  // affine from three point pairs
  const aff = (A, B) => { const [[x1, y1], [x2, y2], [x3, y3]] = A, [[u1, v1], [u2, v2], [u3, v3]] = B, d = x1*(y2 - y3) + x2*(y3 - y1) + x3*(y1 - y2);
    const a = (u1*(y2 - y3) + u2*(y3 - y1) + u3*(y1 - y2))/d, c = (u1*(x3 - x2) + u2*(x1 - x3) + u3*(x2 - x1))/d, e = (u1*(x2*y3 - x3*y2) + u2*(x3*y1 - x1*y3) + u3*(x1*y2 - x2*y1))/d;
    const b = (v1*(y2 - y3) + v2*(y3 - y1) + v3*(y1 - y2))/d, dd = (v1*(x3 - x2) + v2*(x1 - x3) + v3*(x2 - x1))/d, f = (v1*(x2*y3 - x3*y2) + v2*(x3*y1 - x1*y3) + v3*(x1*y2 - x2*y1))/d; return [a, b, c, dd, e, f]; };
  const ext = (P, f) => P.reduce((m, q) => f(q) > f(m) ? q : m, P[0]);
  // the web's own flat garment (1024 units): body box and sleeve key points
  const OUR = { body:[[264, 150], [760, 150], [264, 852]], sleeveL:[[100, 331], [198, 471], [284.6, 206.2]], sleeveR:[[924, 331], [826, 471], [739.4, 206.2]] };
  const mapOf = pt => { const P = pt.p.P, b = pt.p.b;
    if (pt.kind === 'body') return aff(OUR.body, [[b[0], b[1]], [b[2], b[1]], [b[0], b[3]]]);
    const L = pt.kind === 'sleeveL', cuffTop = ext(P, q => L ? -q[0] : q[0]), cuffBot = ext(P, q => q[1]), shoulder = ext(P, q => -q[1] + (L ? q[0] : -q[0])*.15);
    return aff(OUR[pt.kind], [cuffTop, cuffBot, shoulder]); };
  const crop = { body:[250, 140, 774, 870], sleeveL:[0, 100, 520, 620], sleeveR:[504, 100, 1024, 620] };
  const out = {}; const defs = document.createElementNS(NS, 'defs'), layer = document.createElementNS(NS, 'g'), top = document.createElementNS(NS, 'g'); layer.setAttribute('id', 'N7-print'); top.setAttribute('id', 'N7-names-numbers');
  let cid = 0; const ink = k.d.ink || '#111111', row = k.roster[k.row] || { name:'', num:'' };
  for (const side of ['front', 'back']){
    const [cB, xB] = mk(); D.drawSide(xB, kd({ noText:true, plain:true, logo:null, arts:[], art:null }, { crest:null, chest:'' }), side, true);
    const [cN, xN] = mk(); D.drawSide(xN, kd({ noText:true }, { chest:'' }), side, true);
    const [cF, xF] = mk(); D.drawSide(xF, kd({}), side, true);
    // overlay = what the full drawing adds besides text (crest, brand, tags, customer pictures)
    const ov = document.createElement('canvas'); ov.width = ov.height = Q; const xo = ov.getContext('2d'); xo.drawImage(cN, 0, 0);
    const a = xB.getImageData(0, 0, Q, Q).data, n = xN.getImageData(0, 0, Q, Q), f = xF.getImageData(0, 0, Q, Q).data, nd = n.data;
    const rows = new Uint32Array(1024);   // ink rows of the text (in 1024 units)
    for (let i = 0; i < nd.length; i += 4){ const diffO = Math.abs(nd[i] - a[i]) + Math.abs(nd[i+1] - a[i+1]) + Math.abs(nd[i+2] - a[i+2]); if (diffO < 24) nd[i+3] = 0;
      const dT = Math.abs(f[i] - nd[i]) + Math.abs(f[i+1] - nd[i+1]) + Math.abs(f[i+2] - nd[i+2]); if (dT > 60){ const p = i/4, y = Math.floor(p/Q/S), x = (p % Q)/S; if (x > 250 && x < 774) rows[y]++; } }
    xo.putImageData(n, 0, 0);
    // text lines: runs of rows with ink
    const lines = []; let st = -1; for (let y = 0; y < 1024; y++){ const on = rows[y] > 2; if (on && st < 0) st = y; if ((!on || y === 1023) && st >= 0){ if (y - st > 6) lines.push([st, y]); st = -1; } }
    const xr = ([y0, y1]) => { let x0 = 1e9, x1 = -1e9; for (let y = y0*S; y < y1*S; y++) for (let x = 250*S; x < 774*S; x++){ const i = (y*Q + x)*4; if (Math.abs(f[i] - nd[i]) + Math.abs(f[i+1] - nd[i+1]) + Math.abs(f[i+2] - nd[i+2]) > 60){ if (x < x0) x0 = x; if (x > x1) x1 = x; } } return [x0/S, x1/S]; };
    const texts = side === 'front' ? [k.d.chest ? k.d.chest.toUpperCase() : null, k.d.frontNum !== 'off' ? String(row.num || '') : null].filter(Boolean) : [row.name ? String(row.name).toUpperCase() : null, String(row.num || ''), k.d.backText ? String(k.d.backText).toUpperCase() : null].filter(Boolean);
    const tl = lines.slice(0, texts.length).map((L, i) => ({ t:texts[i], y0:L[0], y1:L[1], x:xr(L) }));
    for (const pt of parts.filter(q => q.side === side)){
      if (pt.kind === 'band'){ pt.p.e.style.fill = k.d.trim || '#111'; continue; }
      const m = mapOf(pt), cr = crop[pt.kind], id = 'n7c' + (cid++);
      const cp = document.createElementNS(NS, 'clipPath'); cp.setAttribute('id', id); const cl = pt.p.e.cloneNode(); cl.removeAttribute('class'); cl.removeAttribute('style'); const M = ctm(pt.p.e); cl.setAttribute('transform', `matrix(${M.a} ${M.b} ${M.c} ${M.d} ${M.e} ${M.f})`); cp.append(cl); defs.append(cp);
      const g = document.createElementNS(NS, 'g'); g.setAttribute('clip-path', `url(#${id})`); g.setAttribute('id', 'N7-' + side + '-' + pt.kind);
      const add = (cv, type, name) => { const im = document.createElementNS(NS, 'image'); im.setAttribute('x', cr[0]); im.setAttribute('y', cr[1]); im.setAttribute('width', cr[2] - cr[0]); im.setAttribute('height', cr[3] - cr[1]); im.setAttribute('preserveAspectRatio', 'none');
        im.setAttributeNS('http://www.w3.org/1999/xlink', 'xlink:href', img(cv, cr[0], cr[1], cr[2], cr[3], type)); im.setAttribute('transform', `matrix(${m.join(' ')})`); if (name) im.setAttribute('id', name); g.append(im); };
      add(cB, 'image/jpeg', 'N7-' + side + '-' + pt.kind + '-pattern');
      if (pt.kind === 'body') add(ov, 'image/png', 'N7-' + side + '-logos');
      layer.append(g); pt.p.e.style.fill = 'none';
      if (pt.kind === 'body') tl.forEach(T => { // vector text fitted to where the web drew it
        const gl = font.stringToGlyphs(T.t), fs = 100; let adv = 0; const P = new opentype.Path(); gl.forEach((g2, i) => { const gp = g2.getPath(adv, 0, fs); P.extend(gp); adv += g2.advanceWidth*fs/font.unitsPerEm; });
        const bb = P.getBoundingBox(), w0 = bb.x2 - bb.x1, h0 = bb.y2 - bb.y1, sc = (T.y1 - T.y0)/h0, track = gl.length > 1 ? ((T.x[1] - T.x[0]) - w0*sc)/(gl.length - 1) : 0;
        const P2 = new opentype.Path(); adv = 0; gl.forEach((g2, i) => { const gp = g2.getPath(adv, 0, fs); P2.extend(gp); adv += g2.advanceWidth*fs/font.unitsPerEm + track/sc; });
        const b2 = P2.getBoundingBox(), pe = document.createElementNS(NS, 'path'); pe.setAttribute('d', P2.toPathData(2)); pe.setAttribute('fill', ink);
        const ox = T.x[0] - b2.x1*sc, oy = T.y0 - b2.y1*sc; // our 1024 units
        pe.setAttribute('transform', `matrix(${m.join(' ')}) translate(${ox} ${oy}) scale(${sc})`); pe.setAttribute('data-text', T.t); top.append(pe); });
    }
  }
  // collar pieces in the web's colours
  svg.querySelectorAll('.cls-98,.cls-99').forEach(e => e.style.fill = k.d.trim || '#111');
  svg.querySelectorAll('.cls-54,.cls-55').forEach(e => e.style.fill = k.d.c2 || '#444');
  svg.prepend(layer); svg.prepend(defs); svg.append(top);
  const s = new XMLSerializer().serializeToString(svg); host.remove(); return s;
};
