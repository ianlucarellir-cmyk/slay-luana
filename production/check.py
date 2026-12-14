from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--no-sandbox'])
 for width,height in [(390,780),(1024,700)]:
  p=b.new_page(viewport=dict(width=width,height=height),has_touch=width<500)
  p.on('pageerror',lambda e: print('ERROR',e))
  p.on('console',lambda e: print(e.text) if e.type=='error' else None)
  p.add_init_script("let seed=81; Math.random=()=> (seed=seed*16807%2147483647)/2147483647")
  p.goto('http://localhost:8765/')
  p.wait_for_selector('#loading',state='hidden')
  p.evaluate("document.querySelector('#home').hidden=true;__slay.play(1);__slay.G.menuK=0")
  p.wait_for_function('__slay.renderer.info.render.frame>12')
  p.screenshot(path=f'/tmp/{sys.argv[1]}{width}.png')
  print(width,p.evaluate('''async()=>{const a=__slay,r=a.renderer,t=performance.now();for(let i=0;i<12;i++)await new Promise(requestAnimationFrame);return [a.state,a.KIT.ok,r.info.render,r.info.memory,12000/(performance.now()-t),a.sim(3)]}'''),flush=True)
  p.evaluate('navigator.serviceWorker.register("sw.js").then(()=>navigator.serviceWorker.ready).then(()=>true)')
  p.context.set_offline(True)
  p.reload()
  p.wait_for_selector('#loading',state='hidden')
  print('offline',p.evaluate('__slay.KIT.ok'))
  p.close()
