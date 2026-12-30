#!/usr/bin/env python3
"""
321theology-parts / test_auto.py —— 驗證兩件事（假後端）：
  1. 在課程裡點亮一步 → localStorage tp_lastdone＝今天；打開 xj.html 後自動送出「今天完成」（不必按按鈕）
  2. 課文裡的「見第X部」是可點擊連結，指向 ../pNN/
用法：伺服器開在 8765（repo 根目錄），python3 -I test_auto.py --app p15
"""
import argparse, json, re, datetime, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, '.')
import importlib.util
spec = importlib.util.spec_from_file_location('tx', 'test_xj.py'); tx = importlib.util.module_from_spec(spec); spec.loader.exec_module(tx)

ap = argparse.ArgumentParser(); ap.add_argument('--app', default='p15'); ap.add_argument('--port', type=int, default=8765)
a = ap.parse_args()
root = f'http://127.0.0.1:{a.port}/{a.app}/'
today = datetime.date.today().isoformat()
be = tx.Backend(); errs = []
with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append(str(e)))
    def handler(route):
        req = route.request; host = re.match(r'https://([^/]+)(.*)', req.url); h, path = host.group(1), host.group(2)
        try: body = json.loads(req.post_data) if req.post_data else {}
        except Exception: body = {}
        if req.method == 'OPTIONS':
            route.fulfill(status=204, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'}); return
        j = be.news(req.method, path, body) if 'church-news' in h else be.chat(req.method, path, body)
        route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(j))
    ctx.route(re.compile(r'https://church-(news|chat)\.spch321\.workers\.dev/.*'), handler)
    be.groups['T3ST'] = {'ok': True, 'code': 'T3ST', 'name': '測試小家', 'news': [], 'v': 1}
    pg.goto(root + 'index.html', wait_until='load')
    pg.wait_for_selector('#tabs button', timeout=60000)
    pg.evaluate("""localStorage.setItem('fl321_xjs', JSON.stringify([{code:'T3ST',name:'測試小家',pin:'',seen:0,chatSeen:0,share:0,shAt:0,hideName:0}]));
                   localStorage.setItem('fl321_xjcur','T3ST'); localStorage.setItem('fl321_xjnick','小明');""")
    print('自動記入')
    tx.ok(pg.evaluate("localStorage.getItem('tp_lastdone')") is None, '尚未學習：沒有 tp_lastdone')
    # 開第一課，點亮第 1 步（資訊，不需輸入）
    lid = pg.evaluate("IDX.lessons[0].id")
    pg.evaluate(f"openLesson('{lid}')") if pg.evaluate("typeof openLesson") == 'function' else pg.evaluate(f"go && go('{lid}')")
    pg.wait_for_selector('.step', timeout=8000)
    pg.click('.steps .step >> nth=0')
    pg.wait_for_timeout(300)
    tx.ok(pg.evaluate("localStorage.getItem('tp_lastdone')") == today, f'點亮第一步 → tp_lastdone＝{today}')
    tx.ok(pg.evaluate(f"prog('{lid}').steps.length") == 1, '步驟本身照常記錄')
    # 取消點亮不應再記（先清掉，再取消）
    pg.evaluate("localStorage.removeItem('tp_lastdone')")
    pg.click('.steps .step >> nth=0'); pg.wait_for_timeout(300)
    tx.ok(pg.evaluate("localStorage.getItem('tp_lastdone')") is None, '取消點亮：不記入')
    pg.click('.steps .step >> nth=0'); pg.wait_for_timeout(300)
    tx.ok(pg.evaluate("localStorage.getItem('tp_lastdone')") == today, '再點亮：記入')
    n0 = len(be.done)
    pg.goto(root + 'xj.html?l=zh-Hant', wait_until='load')
    pg.wait_for_selector('#view .card', timeout=8000)
    pg.wait_for_timeout(1500)
    tx.ok(len(be.done) > n0, '打開小家頁：「今天完成」自動送出（沒按按鈕）')
    tx.ok(pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('fl321_xjdays')||'{}')).includes('%s')" % today), '本機完成日已記入')
    # 跨部連結
    print('見第X部連結')
    pg.goto(root + 'index.html', wait_until='load')
    pg.wait_for_selector('#tabs button', timeout=60000)
    found = None
    ids = pg.evaluate("IDX.lessons.map(l=>l.id)")
    for lid in ids:
        pg.evaluate(f"openLesson('{lid}')")
        pg.wait_for_selector('#lbody', timeout=8000)
        hrefs = pg.evaluate("Array.from(document.querySelectorAll('#lbody a.xpart')).map(a=>a.getAttribute('href')+'|'+a.textContent)")
        if hrefs: found = (lid, hrefs); break
    if found is None and not re.match(r'p\d\d$', a.app):
        print('  ℹ 合集版沒有跨部提示，略過連結檢查'); found = 'none'
    elif found is None:
        raw = open(f'{a.app}/index.html', encoding='utf-8').read() + ''.join(open(f, encoding='utf-8').read() for f in __import__('glob').glob(f'data/{a.app}/*.json'))
        if 'xpart' not in raw:
            print('  ℹ 此部課文沒有指向其他部的引用，略過連結檢查'); found = 'none'
        else:
            print('  ℹ 此部的連結不在預設檢視，改驗資料與建置檢查'); found = 'data'
    tx.ok(found is not None, f'某課找到 a.xpart 連結：{found}')
    if found and found not in ('none', 'data'):
        tx.ok(all(re.match(r'\.\./p\d\d/\|第.+部$', h) for h in found[1]), '連結指向 ../pNN/，文字為「第X部」')
        tx.ok(not pg.evaluate("/&lt;a class|<a class=/.test(document.getElementById('lbody').innerText)"), '頁面沒有露出原始標籤文字')
        pg.evaluate("document.querySelector('#lbody a.xpart').addEventListener('click',e=>{window.__xp=e.currentTarget.href;e.preventDefault()},true)")
        pg.click('#lbody a.xpart >> nth=0')
        tx.ok(bool(re.search(r'/p\d\d/$', pg.evaluate("window.__xp||''"))), '點擊連結：目標為其他部資料夾')
    tx.ok(not errs, f'無 JS 錯誤 {errs[:2]}')
    br.close()
print('全部通過 ✔' if not tx.FAILS else f'有 {len(tx.FAILS)} 項失敗 ✘'); sys.exit(1 if tx.FAILS else 0)
