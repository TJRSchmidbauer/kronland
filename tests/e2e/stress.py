"""T11. Build an isolated synthetic copy. Run from repository root after npm ci."""
import functools
import http.server
import json
from os import getenv
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading
from playwright.sync_api import sync_playwright

root = Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    for folder in ('src', 'data', 'public'):
        shutil.copytree(root / folder, work / folder)
    for file in ('package.json', 'tsconfig.json', 'index.html', 'vite.config.ts'):
        shutil.copy(root / file, work)
    (work / 'node_modules').symlink_to(root / 'node_modules', target_is_directory=True)
    file = work / 'data/history/places-1250.json'
    data = json.loads(file.read_text())
    for i in range(301):
        data['places'].append(dict(data['places'][0], id=f'test-{i}', name=f'Test {i}',
            position=dict(longitude=7.1 + (i % 22)*.62, latitude=45.15 + (i // 22)*.51)))
    file.write_text(json.dumps(data))
    subprocess.run([root/'node_modules/.bin/vite','build'],cwd=work,check=True)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=work/'dist')
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),handler) as server, sync_playwright() as pw:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        browser=pw.chromium.launch(executable_path='/usr/bin/chromium', args=['--enable-unsafe-swiftshader'])
        page=browser.new_page(viewport=dict(width=1180,height=820),has_touch=True)
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.goto(f'http://127.0.0.1:{server.server_port}/')
        page.locator('#atlas').tap()
        assert page.locator('#place option').count()==351
        page.locator('#mode').tap()
        page.locator('#place').select_option('test-300')
        assert page.inner_text('h2')=='Test 300'
        page.locator('aside button').tap()
        perf=page.context.new_cdp_session(page)
        print('heap before',perf.send('Runtime.getHeapUsage'))
        intervals=page.evaluate("""async()=>{
          const times=[]
          for(let i=0;i<60;i++){
            const start=performance.now()
            document.querySelector(i%2?'#minus':'#plus').click()
            await new Promise(requestAnimationFrame)
            times.push(performance.now()-start)
          }
          return times.sort((a,b)=>a-b)
        }""")
        print('heap after',perf.send('Runtime.getHeapUsage'))
        print('350 cells, 60 zoom steps, ms p50/p95/max',intervals[29],intervals[56],intervals[-1])
        page.screenshot(path=getenv('KRONLAND_STRESS_SHOT', 'reports/qa/stress.jpg'), quality=85)
        assert not errors,errors
        browser.close()
        server.shutdown()
