"""Compare fixed gameplay cameras at 9:16 and 390x844 CSS points."""
from playwright.sync_api import sync_playwright
from pathlib import Path
from base64 import b64decode
import sys
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--no-sandbox'])
    errors=[]
    p=b.new_page(viewport={'width':360,'height':640},is_mobile=True,has_touch=True)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.add_init_script("""const raf=window.requestAnimationFrame;
      window.requestAnimationFrame=f=>raf.call(window,t=>{if(!window.hold||f.name!=='frame')f(t);else window.go=f;});
      let seed=73;Math.random=()=> (seed=seed*16807%2147483647)/2147483647;""")
    html=Path('index.html').read_text().replace('window.__slay={','window.__slay={SKINS,applySkin,camera,cannon,')
    p.route('http://localhost:8765/',lambda route:route.fulfill(body=html,content_type='text/html'))
    p.goto('http://localhost:8765/')
    p.wait_for_selector('#loading',state='hidden',timeout=90000)
    p.evaluate("__slay.save.tut.drag=1;__slay.save.introSeen=true")
    p.add_style_tag(content='#banner,#hint,#coach,#intro,#loading,#toast,#bosscard{display:none!important}')
    for width,height,level,skin in [(360,640,1,0),(360,640,6,1),(360,640,11,2),(360,640,16,3),
            (360,640,21,4),(360,640,26,0),(360,640,31,1),(360,640,35,2),(320,568,31,0),
            (390,844,1,0),(390,844,31,4)]:
        p.set_viewport_size(dict(width=width,height=height))
        if height==844:
            p.add_style_tag(content='.hud.top{padding-top:57px!important}.hud.bot{padding-bottom:44px!important}')
        stats=p.evaluate("""async([lv,id])=>{
          window.hold=false;if(window.go){requestAnimationFrame(window.go);window.go=null}
          const a=__slay;a.save.skin=a.SKINS[id].id;a.applySkin();a.play(lv);a.G.menuK=0;a.G.camExtra=0;
          await new Promise(requestAnimationFrame);await new Promise(requestAnimationFrame);window.hold=true;
          const buttons=[...document.querySelectorAll('.ab')].map(el=>el.getBoundingClientRect());
          const center=a.cannon.position.clone().project(a.camera);
          return [buttons.length,new Set(buttons.map(b=>Math.round(b.top))).size,
             Math.round(innerHeight*(1-center.y)/2),buttons.length?buttons[0].top:document.querySelector('.botrow').getBoundingClientRect().top];
        }""",[level,skin])
        p.add_style_tag(content='#banner,#hint,#coach,#intro,#loading{display:none!important}')
        p.screenshot(path='/tmp/'+sys.argv[1]+str(width)+'-'+str(level)+'.png')
        print(width,level,stats,p.evaluate('__slay.renderer.info.render'),flush=True)
        assert stats[1]<=1 and stats[3]-stats[2]>22,stats
    # Render the actual skin meshes with a dedicated camera for art review.
    urls=p.evaluate("""()=>{
      const a=__slay,s=new THREE.Scene(),cam=new THREE.OrthographicCamera(-1.94,1.94,1.78,-1.78,.1,40);
      const r=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
      r.setSize(440,404);s.background=new THREE.Color(0x37154e);
      s.add(new THREE.HemisphereLight(0xfff5ff,0x9e77aa,.85));
      const lamp=new THREE.DirectionalLight(0xffecdb,.83);lamp.position.set(-4,6,-2);s.add(lamp);
      cam.position.set(2.4,6,-4);cam.lookAt(0,.85,0);
      const urls=[];
      for(const skin of a.SKINS){
        a.save.skin=skin.id;a.applySkin();
        const item=a.cannon.clone();item.position.set(0,0,0);s.add(item);
        r.render(s,cam);urls.push(r.domElement.toDataURL());s.remove(item);
      }
      r.dispose();return urls;
    }""")
    for i,url in enumerate(urls):
        Path(f'/tmp/skin{i}.png').write_bytes(b64decode(url.split(',')[1]))
    assert len(set(urls))==5 and not errors,errors
