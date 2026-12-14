"""Check installed assets offline and capture the actual Three.js portrait views."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from base64 import b64decode

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--no-sandbox'])
    page=browser.new_page(viewport=dict(width=740,height=620))
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_default_timeout(90000)
    page.add_init_script("const raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>raf.call(window,t=>{if(!window.stopArt||f.name!=='frame')f(t)})")
    page.goto('http://localhost:8765/')
    page.evaluate('navigator.serviceWorker.register("sw.js").then(()=>navigator.serviceWorker.ready).then(()=>true)')
    page.context.set_offline(True)
    page.reload()
    page.wait_for_selector('#loading',state='hidden')
    assert page.evaluate('typeof SINDICATO==="object" && typeof ELENCO==="object" && __slay.KIT.ok')
    page.evaluate('__slay.play(1);__slay.G.menuK=0')
    page.add_style_tag(content='#cv {position:fixed!important;z-index:999999!important}')
    page.evaluate('async()=>{for(let i=0;i<3;i++)await new Promise(requestAnimationFrame);window.stopArt=true}')
    page.screenshot(path='production/review/cidade.png')
    print('offline',page.evaluate('__slay.sim(4)'),flush=True)
    page.close()
    page=browser.new_page(viewport=dict(width=390,height=780))
    page.on('pageerror',lambda e: errors.append(str(e)))
    html=Path('index.html').read_text().replace('window.__slay={','window.__slay={unitPortrait,UM,castLegs,')
    page.route('http://localhost:8765/',lambda route:route.fulfill(body=html,content_type='text/html'))
    page.goto('http://localhost:8765/')
    for name in ['intern','fashionista','produtora','stylist','dra']:
        url,n=page.evaluate("""k=>{
          const a=__slay;
          return [a.unitPortrait(k),(a.UM[k].geometry.index.count+2*a.castLegs['u'+k].geometry.index.count)/3];
        }""",name)
        print(name,n,flush=True)
        Path('/tmp/final'+name+'.png').write_bytes(b64decode(url.split(',')[1]))
    assert not errors,errors
