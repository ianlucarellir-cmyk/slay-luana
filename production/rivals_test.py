"""Phone captures and reproducible simulations with a fixed progression profile."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
tag=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--no-sandbox'])
    p=b.new_page(viewport=dict(width=360,height=640),is_mobile=True,has_touch=True)
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(90000)
    p.add_init_script("""localStorage.setItem('slay-luana-v1',JSON.stringify({introSeen:true}));
        const raf=requestAnimationFrame;window.requestAnimationFrame=f=>raf(t=>{if(f.name!=='frame'||!window.stopLoop)f(t)})""")
    html=Path('index.html').read_text().replace('window.__slay={','window.__slay={hud,hideBanner,loadStage,sync,placeCamera,camera,tabElenco,vilDetail,closeModal,')
    p.route('http://localhost:8765/',lambda route:route.fulfill(body=html,content_type='text/html'))
    p.goto('http://localhost:8765/')
    p.wait_for_selector('#loading',state='hidden')
    p.evaluate("window.stopLoop=true;__slay.closeModal()")
    def shot(name):
        p.wait_for_timeout(500)
        p.screenshot(path=f'/tmp/{tag}-{name}.png')
    shot('home')
    p.set_viewport_size(dict(width=320,height=568))
    p.evaluate("__slay.renderer.render(__slay.scene,__slay.camera)")
    assert p.evaluate("sideL.getBoundingClientRect().bottom < wcard.getBoundingClientRect().top")
    shot("small")
    p.set_viewport_size(dict(width=360,height=640))
    p.evaluate("__slay.save.level=35;__slay.setTab('elenco');__slay.tabElenco('vil')")
    shot('gallery')
    p.evaluate("__slay.vilDetail('comite')")
    shot('profile')
    assert p.evaluate("""()=>{const img=document.querySelector('.dossier img'),src=img.src;img.parentElement.click();return img.src!==src&&img.src.startsWith('data:image')}""")
    p.evaluate('__slay.closeModal();__slay.save.tut.drag=1')
    for lv in [1,3,5,8,12,20,27,35]:
        print(lv,p.evaluate("""lv=>{
          const a=__slay,results=[];
          for(const seed of [52,91,173]){
            let x=seed;Math.random=()=> (x=x*16807%2147483647)/2147483647;
            const n=Math.floor(lv/6);
            Object.assign(a.save.up,{rate:n,power:n,wall:n,supreme:n});
            a.play(lv);let r=a.sim(100);
            results.push([r.state,r.t,r.hp,r.stage,r.kills])
          }return results
        }""",lv),flush=True)
    for lv in [5,10,15,20,25,30,35]:
        print('boss',lv,p.evaluate("""lv=>{const a=__slay;a.play(lv);a.loadStage(2);a.G.camExtra=0;a.G.menuK=0;
        a.sync(0);a.placeCamera();a.renderer.render(a.scene,a.camera);return a.G.B.kind}""",lv),flush=True)
    p.evaluate("""()=>{const a=__slay;a.play(8);a.G.camExtra=0;a.G.menuK=0;a.G.flank.warning=1;a.hideBanner();a.sync(0);a.placeCamera();a.hud(true);a.renderer.render(a.scene,a.camera)}""")
    shot("hud")
    assert not errors,errors
