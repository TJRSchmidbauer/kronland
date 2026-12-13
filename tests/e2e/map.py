"""Run from repository root with npm run preview running on port 4173."""
from pathlib import Path
from os import getenv
from playwright.sync_api import sync_playwright
from urllib.parse import urlparse

url = getenv('KRONLAND_URL', 'http://127.0.0.1:4173/')
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--enable-unsafe-swiftshader'])
    print(browser.version)
    context = browser.new_context(viewport=dict(width=1180,height=820),has_touch=True)
    page = context.new_page()
    errors, external = [], []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('console', lambda m: print(m.text[:250]) if m.type=='error' else None)
    context.on('request',lambda r: external.append(r.url) if urlparse(r.url).hostname not in (None,'127.0.0.1') else None)
    page.set_default_timeout(30000)
    page.goto(url)
    page.get_by_text('Offline bereit').wait_for()
    target = Path(getenv('SHOTS', 'reports/qa/donau'))
    target.mkdir(parents=True,exist_ok=True)
    assert page.is_hidden('#lost')
    def shot(name):
        page.wait_for_timeout(300)
        page.screenshot(path=target/(name+'.jpg'),quality=90)
    def tap(selector):
        page.locator(selector).tap()
    shot('overview')
    tap('#pause')
    assert 'Weiter' in page.inner_text('#pause')
    for i in range(30):
        x,y,name=[(586,552,'Regensburg'),(222,501,'Kelheim'),(896,549,'Straubing')][i%3]
        page.touchscreen.tap(x,y)
        assert page.inner_text('h2')==name and page.is_visible('aside')
        tap('aside button')
        assert page.is_hidden('aside')
    tap('#motion')
    assert page.get_attribute('#motion','aria-pressed')=='true'
    tap('#plus')
    shot('regional')
    tap('#plus')
    tap('#mode')
    assert 'Testgebiete' in page.inner_text('#mode')
    page.touchscreen.tap(583,670)
    assert page.is_visible('aside') and page.inner_text('h2')=='Regensburg'
    shot('detail')
    tap('aside button')
    page.mouse.move(400,400)
    page.mouse.down()
    page.mouse.move(950,790)
    page.mouse.up()
    tap('#mode')
    tap('#minus')
    tap('#minus')
    session=context.new_cdp_session(page)
    def touch(kind,points):
        session.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=[dict(x=x,y=410,id=i) for i,x in enumerate(points)]))
    def state():
        return page.evaluate("JSON.parse(localStorage['kronland.camera.v1'])")
    for i in range(20):
        anchor = state()
        touch('Start',[490,690])
        touch('Move',[440,740])
        touch('End',[])
        assert state()['zoom']>1.4
        assert abs(state()['x']-anchor['x'])<1 and abs(state()['y']-anchor['y'])<1, (anchor,state())
        touch('Start',[440,740])
        touch('Move',[490,690])
        touch('End',[])
        assert abs(state()['zoom']-1)<.01 and page.is_hidden('aside')
    tap('#plus')
    touch('Start',[500])
    touch('Move',[950])
    touch('End',[])
    assert state()['x']<768 and page.is_hidden('aside')
    assert abs(state()['x']-590/(820/1024*1.35))<1, state()
    page.touchscreen.tap(796,597)
    assert page.is_visible('aside') and page.inner_text('h2')=='Regensburg'
    tap('aside button')
    tap('#pause')
    page.set_viewport_size(dict(width=820,height=1180))
    assert page.is_visible('#portrait')
    page.set_viewport_size(dict(width=1180,height=820))
    print('frame ms',page.evaluate('''async()=>{let a=[],p=performance.now();for(let i=0;i<60;i++){let t=await new Promise(requestAnimationFrame);a.push(t-p);p=t}return a.sort((a,b)=>a-b).filter((_,i)=>[30,56,59].includes(i))}'''))
    page.evaluate("""Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'));delete document.hidden""")
    assert 'Weiter' in page.inner_text('#pause')
    context.set_offline(True)
    page.close()
    page=context.new_page()
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.goto(url)
    page.get_by_text('Offline bereit').wait_for(timeout=30000)
    assert page.is_visible('canvas')
    assert not errors and not external,(errors,external)
    print('OK')
