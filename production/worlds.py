"""Smoke test the start of each campaign world and a boss in Chromium."""
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--enable-unsafe-swiftshader','--no-sandbox'])
    page = browser.new_page(viewport=dict(width=300,height=550))
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.add_init_script("const raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>raf.call(window,t=>{if(!window.hold||f.name!=='frame')f(t);else window.resumeFrame=f;})")
    page.goto('http://localhost:8765/')
    page.wait_for_selector('#loading',state='hidden',timeout=90000)
    page.add_style_tag(content='#cv {position:fixed!important;z-index:999999!important}')
    for level in [1,6,11,16,21,26,31,35,-1,-2,-3,-4]:
        result=page.evaluate("""async level=>{
            const a=__slay;window.hold=false;if(window.resumeFrame){requestAnimationFrame(window.resumeFrame);window.resumeFrame=null;}
            a.play(level,level<0?a.MISSIONS[-level-1]:null);a.G.menuK=0;
            await new Promise(requestAnimationFrame);
            await new Promise(requestAnimationFrame);
            window.hold=true;return [a.G.lv,a.G.wi,a.G.stages,a.KIT.ok,a.renderer.info.render.calls];
        }""",level)
        print(result,flush=True)
        assert (result[0]==level if level>0 else result[1] in range(7,11)) and result[3] and result[4]>0
        page.screenshot(path=f'/tmp/world{level}.png')
    assert not errors,errors
