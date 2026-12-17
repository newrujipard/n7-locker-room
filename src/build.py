# Build the two web pages from their sources (run from anywhere: python3 src/build.py)
#   src/src.html + src/assets.json + src/gallery.json  ->  index.html        (showroom)
#   src/admin/admin.src.html + logos from assets.json  ->  admin/index.html  (staff page)
#   src/track/track.src.html + logos                   ->  track/index.html  (customer's order tracking page)
import json, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
rd = lambda p: open(os.path.join(here, p), encoding='utf-8').read()
assets = rd('assets.json')
SHIPJS = rd('ship.js')
page = rd('src.html').replace('/*%%SHIP%%*/', SHIPJS).replace('/*ASSETS*/{}', assets).replace('/*GALLERY*/[]', rd('gallery.json')).replace('/*VLOGO*/{}', rd('vlogos.json')).replace('/*CMYKLUT*/{}', rd('cmyk_lut.json'))
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(page)
A = json.loads(assets)
adm = rd('admin/admin.src.html').replace('/*%%SHIP%%*/', SHIPJS).replace('%%N7%%', A['n7']).replace('%%HLOGO%%', A['hlogo'])
os.makedirs(os.path.join(root, 'admin'), exist_ok=True)
open(os.path.join(root, 'admin', 'index.html'), 'w', encoding='utf-8').write(adm)
trk = rd('track/track.src.html').replace('/*%%SHIP%%*/', SHIPJS).replace('%%N7%%', A['n7']).replace('%%HLOGO%%', A['hlogo'])
os.makedirs(os.path.join(root, 'track'), exist_ok=True)
open(os.path.join(root, 'track', 'index.html'), 'w', encoding='utf-8').write(trk)
print('track/index.html', len(trk.encode()), 'bytes')
print('index.html', len(page.encode()), 'bytes / admin/index.html', len(adm.encode()), 'bytes')

# ---- other languages: /en/ and /ja/ are the same page with the Thai text swapped from src/i18n_<lang>.json ----
# Keys are the exact Thai text units in src.html (see i18n_scan.py); a unit missing from the file stays Thai
# (the staff-only parts are left Thai on purpose: the factory sheet and Next order form must stay in Thai).
import re, sys
sys.path.insert(0, here)
from i18n_scan import scan, units
CANON = {'en': 'https://n7sportwear.com/en/', 'ja': 'https://n7sportwear.com/ja/'}
def esc(t, kind):
    if kind == 'sq': return re.sub(r"(?<!\\)'", r"\\'", t)
    if kind == 'dq': return re.sub(r'(?<!\\)"', r'\\"', t)
    if kind == 'tpl': return t.replace('`', '\\`').replace('${', '\\${')
    if kind == 'attr': return t.replace('"', '&quot;')
    return t
def localise(src, lang):
    path = os.path.join(here, 'i18n_' + lang + '.json')
    if not os.path.exists(path): return None
    D = json.load(open(path, encoding='utf-8')); edits = []; miss = set()
    for a, b, kind in scan(src):
        if kind == 'json': continue
        for x, y in units(src[a:b], a):
            t = src[x:y]
            if t in D:
                tr = D[t]
                # Thai is written without spaces, so code joins pieces with no gap ('ต่อ' + unit); English needs one
                if kind in ('sq', 'dq', 'tpl') and lang != 'ja':
                    if y == b and re.match(r'[A-Za-z0-9)]', tr[-1:]) and (re.match(r'\s*\+', src[b + 1:b + 4]) or src.startswith('${', b)): tr += ' '
                    if x == a and re.match(r'[A-Za-z0-9(]', tr[:1]) and (re.search(r'\+\s*$', src[a - 4:a - 1]) or src[a - 1:a] == '}'): tr = ' ' + tr
                edits.append((x, y, esc(tr, kind)))
            else: miss.add(t)
    out = src
    for x, y, t in sorted(edits, reverse=True): out = out[:x] + t + out[y:]
    if lang == 'en':   # '1 player', '2 players'
        out = re.sub(r"(\b[A-Za-z_$][\w$.]*) \+ ' players'", r"\1 + (\1 == 1 ? ' player' : ' players')", out)
    if lang == 'en':   # units are plural in English ('20 shirts'); after '/' and 'per' they must be singular
        out = re.sub(r"((?:THB/|per )' \+ )((?:[\w.]+(?:\([^()]*\))?)|\([^()]*\))", r"\1one(\2)", out)
    out = out.replace('<html lang="th">', '<html lang="' + lang + '">', 1)
    out = out.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">', 1)   # the page lives in /en/ but loads models and pictures from /
    out = out.replace('<link rel="canonical" href="https://n7sportwear.com/">', '<link rel="canonical" href="' + CANON[lang] + '">', 1)
    out = out.replace('<meta property="og:url" content="https://n7sportwear.com/">', '<meta property="og:url" content="' + CANON[lang] + '">', 1)
    gal = rd('gallery.json')
    if lang == 'ja':   # Thai university faculty shirts mean nothing to Japanese teams: not shown on /ja/
        gal = json.dumps([g for g in json.loads(gal) if g.get('cat') != 'uni'], ensure_ascii=False)
    gal = re.sub(r'"label": "([^"]*)"', lambda m: '"label": "' + D.get(m.group(1), m.group(1)) + '"', gal)
    return out, gal, len(edits), miss
for lang in ('en', 'ja'):
    r = localise(rd('src.html'), lang)
    if not r: continue
    out, gal, n, miss = r
    out = out.replace('/*%%SHIP%%*/', SHIPJS).replace('/*ASSETS*/{}', assets).replace('/*GALLERY*/[]', gal).replace('/*VLOGO*/{}', rd('vlogos.json')).replace('/*CMYKLUT*/{}', rd('cmyk_lut.json'))
    os.makedirs(os.path.join(root, lang), exist_ok=True)
    open(os.path.join(root, lang, 'index.html'), 'w', encoding='utf-8').write(out)
    print(lang + '/index.html', len(out.encode()), 'bytes,', n, 'texts swapped,', len(miss), 'left in Thai')
