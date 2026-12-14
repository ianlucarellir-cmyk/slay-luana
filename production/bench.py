"""Compare the same stationary mobile frame, with no live simulation during timing."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from subprocess import check_output

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--no-sandbox'])
    for label,html in [('base',check_output(['git','show','63ed659:index.html']).decode()),('final',Path('index.html').read_text())]:
        p=b.new_page(viewport=dict(width=390,height=780),has_touch=True)
        p.on('pageerror',lambda e: print('ERROR',e))
        html=html.replace('window.__slay={','window.__slay={camera,UM,UGEO,').replace('function frame(now){','function frame(now){if(window.freezeFrame)return;')
        p.route('http://localhost:8765/',lambda route: route.fulfill(body=html,content_type='text/html'))
        p.add_init_script("let seed=81; Math.random=()=> (seed=seed*16807%2147483647)/2147483647")
        p.goto('http://localhost:8765/')
        p.wait_for_selector('#loading',state='hidden',timeout=90000)
        print(label,p.evaluate("""async()=>{
          const a=__slay,r=a.renderer;
          a.play(1);a.G.menuK=0;
          await new Promise(requestAnimationFrame);window.freezeFrame=true;
          const counts=Object.keys(a.UGEO).map(k=>{const g=a.UM[k].geometry;return (g.index||g.attributes.position).count/3;});
          const gl=r.getContext(),pixel=new Uint8Array(4);
          function draw(){
            r.render(a.scene,a.camera);
            gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel);
          }
          draw();const t=performance.now();
          for(let i=0;i<10;i++)draw();
          return [counts,r.info.render,10000/(performance.now()-t)];
        }"""),flush=True)
        p.close()
