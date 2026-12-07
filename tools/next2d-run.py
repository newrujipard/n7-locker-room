import asyncio, os, base64
from playwright.async_api import async_playwright
D = '/home/claude/t'
CSS = """@font-face{font-family:'Anton';src:url(https://test.n7/anton.woff) format('woff')}
@font-face{font-family:'Chakra Petch';font-weight:700;src:url(https://test.n7/cp700.woff) format('woff')}
@font-face{font-family:'Chakra Petch';font-weight:600;src:url(https://test.n7/cp600.woff) format('woff')}
@font-face{font-family:'Chakra Petch';font-weight:600;src:url(https://test.n7/cpth600.woff) format('woff');unicode-range:U+0E00-0E7F}
@font-face{font-family:'IBM Plex Sans Thai';font-weight:500;src:url(https://test.n7/ip500la.woff) format('woff')}
@font-face{font-family:'IBM Plex Sans Thai';font-weight:500;src:url(https://test.n7/ip500th.woff) format('woff');unicode-range:U+0E00-0E7F}"""
TYPES = {'.html':'text/html','.json':'application/json','.png':'image/png','.svg':'image/svg+xml','.woff':'font/woff','.js':'application/javascript'}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        pg = await b.new_page(viewport={'width': 1280, 'height': 860}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:400]))
        async def route(r):
            u = r.request.url
            if u.startswith('https://test.n7/'):
                f = u[len('https://test.n7/'):].split('?')[0]; path = os.path.join(D, f)
                if os.path.isfile(path): return await r.fulfill(path=path, content_type=TYPES.get(os.path.splitext(f)[1], 'application/octet-stream'), headers={'access-control-allow-origin':'*'})
                return await r.fulfill(status=404, body='')
            if 'three.min.js' in u: return await r.fulfill(path=os.path.join(D, 'three.min.js'), content_type='application/javascript')
            if 'fonts.googleapis' in u: return await r.fulfill(body=CSS, content_type='text/css')
            return await r.abort()
        await pg.route('**/*', route)
        await pg.goto('https://test.n7/dbg.html', timeout=120000)
        await pg.wait_for_function('window.__n7 && window.__n7.shirts && window.__n7.shirts.length > 10', timeout=300000)
        await pg.evaluate('window.__n7.pick(15)'); await pg.wait_for_timeout(3000)
        await pg.evaluate("""async () => { const k = window.__n7.cur(); const N = ['NEW','BEST','AOM','TANA','KRIT','PONG','JAME','BANK','TON','FLUK','GOLF','MOS','PETCH','OAT','NONT'], Z = ['M','L','S','XL','M','L','M','2XL','L','M','S','L','XL','M','L'];
            k.roster = N.map((n, i) => ({ name:n, num:String([1,7,9,4,11,10,8,5,3,6,14,17,19,22,23][i]), size:Z[i], cap:i===0 })); k.row = 0; k.qty = 15; k.d.chest = 'N7 FC';
            await document.fonts.load('58px "Anton"'); }""")
        await pg.add_script_tag(url='https://test.n7/opentype.min.js')
        await pg.add_script_tag(path='/home/claude/w/vec.js')
        svg = await pg.evaluate("""async () => { const t = await (await fetch('https://test.n7/tpl.svg')).text(); const f = await (await fetch('https://test.n7/anton.woff')).arrayBuffer(); return await window.n7Vector(t, f); }""")
        open('/home/claude/w/N7-G6HZ-next-2D.svg', 'w', encoding='utf-8').write(svg)
        print('svg bytes', len(svg.encode()), 'errors', errs[-5:])
        # preview + pdf
        p2 = await b.new_page(viewport={'width': 1640, 'height': 752})
        await p2.set_content('<html><body style="margin:0;background:#fff">' + svg.replace('<svg ', '<svg style="display:block;width:1640px;height:752px" ', 1) + '</body></html>')
        await p2.wait_for_timeout(1500)
        await p2.screenshot(path='/home/claude/w/vec_preview.png')
        await p2.pdf(path='/home/claude/w/N7-G6HZ-next-2D.pdf', width='1640px', height='752px', print_background=True, page_ranges='1')
        await b.close()
asyncio.run(main())
