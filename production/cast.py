"""Render original and revised portraits using the game's own portrait camera."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from subprocess import check_output
from base64 import b64decode

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--no-sandbox'])
    for label,html in [('base',check_output(['git','show','63ed659:index.html']).decode()),('final',Path('index.html').read_text())]:
        p=b.new_page(viewport=dict(width=390,height=780),has_touch=True)
        p.on('pageerror',lambda e: print('ERROR',e))
        html=html.replace('window.__slay={','window.__slay={unitPortrait,')
        p.route('http://localhost:8765/',lambda route: route.fulfill(body=html,content_type='text/html'))
        p.goto('http://localhost:8765/')
        for name in ['intern','fashionista','produtora','stylist','dra']:
            url=p.evaluate('k=>__slay.unitPortrait(k)',name)
            Path('/tmp/'+label+name+'.png').write_bytes(b64decode(url.split(',')[1]))
        p.wait_for_selector('#loading',state='hidden',timeout=90000)
        p.evaluate('__slay.play(1);__slay.G.menuK=0')
        session=p.context.new_cdp_session(p)
        for kind,x in [('touchStart',190),('touchMove',280),('touchEnd',0)]:
            session.send('Input.dispatchTouchEvent',dict(type=kind,touchPoints=[dict(x=x,y=570)] if x else []))
            p.wait_for_timeout(500)
            print(label,kind,p.evaluate('__slay.G.cannonX'),flush=True)
        print(label,p.evaluate('__slay.sim(5)'),flush=True)
        p.wait_for_timeout(500)
        print(p.evaluate('__slay.renderer.info.render'),flush=True)
        p.close()
