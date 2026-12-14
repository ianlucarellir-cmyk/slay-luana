"""Exercise dragging and pausing on a small portrait touchscreen."""
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--enable-unsafe-swiftshader','--no-sandbox'])
    p=browser.new_page(viewport=dict(width=320,height=568),is_mobile=True,has_touch=True)
    p.set_default_timeout(90000)
    p.goto('http://localhost:8765/')
    p.wait_for_selector('#loading',state='hidden')
    p.evaluate('__slay.play(31);__slay.G.menuK=0;__slay.G.camExtra=0')
    session=p.context.new_cdp_session(p)
    for kind,x in [('touchStart',160),('touchMove',248),('touchMove',282),('touchEnd',0)]:
        session.send('Input.dispatchTouchEvent',dict(type=kind,touchPoints=[dict(x=x,y=420)] if x else []))
        p.wait_for_timeout(200)
    x=p.evaluate('__slay.G.cannonX')
    print('drag',x,flush=True)
    assert x>2
    p.locator('#pauseBtn').tap()
    assert p.evaluate('__slay.state')=='paused'
    print('pause OK')
