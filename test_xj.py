#!/usr/bin/env python3
"""
321theology-parts / test_xj.py —— 「我的小家」瀏覽器實測（假後端）。
沙盒連不到 workers.dev，所以用 Playwright 攔截 church-news / church-chat 的請求，回傳假資料。
用法：先開伺服器 python3 -m http.server 8766 --bind 127.0.0.1（在 repo 根目錄），再 python3 -I test_xj.py --app p20 [--shots /tmp/xjshots]
      --app 可以是 pNN，或別的資料夾名稱（例如三冊的測試複本）。
檢查：入口卡（工具頁最上方、今日頁最下方）、點入口進 xj.html、建立小家、聊天室送訊息、今天完成、
      關懷名單頁、中／簡／英三語、無 JS 錯誤、返回鍵。
"""
import argparse, json, pathlib, re, sys, time
from playwright.sync_api import sync_playwright

FAILS = []
CJK = re.compile(r'[㐀-䶿一-鿿]')


def ok(c, m):
    print(('  ✔ ' if c else '  ✘ ') + m)
    if not c:
        FAILS.append(m)


class Backend:
    def __init__(self):
        self.groups = {}
        self.msgs = []
        self.done = []
        self.seq = 1

    def news(self, method, path, body):
        if method == 'POST' and path == '/create':
            code = 'T3ST'
            self.groups[code] = {'ok': True, 'code': code, 'name': body['name'], 'news': [], 'day': body.get('day'), 'v': 1}
            return self.groups[code]
        m = re.match(r'/c/([A-Za-z0-9]+)(\?.*)?$', path)
        if m and method == 'GET':
            g = self.groups.get(m.group(1).upper())
            return g if g else {'ok': False, 'err': 'nochurch'}
        return {'ok': True}

    def chat(self, method, path, body):
        if re.search(r'/msgs', path):
            dv = re.search(r'dev=([^&]*)', path)
            dv = dv.group(1) if dv else ''
            from urllib.parse import unquote
            dv = unquote(dv)
            return {'ok': True, 'msgs': [dict(m, mine=(m.get('dev') == dv)) for m in self.msgs], 'dels': []}
        if path.endswith('/send') and method == 'POST':
            self.seq += 1
            m = {'id': self.seq, 'ts': int(time.time() * 1000), 'nick': body.get('nick') or body.get('name') or '我', 'text': body.get('text', ''),
                 'dev': body.get('dev', ''), 'name': body.get('nick') or body.get('name') or '我'}
            for k in ('kind', 'att', 'meta', 'reply', 'stk'):
                if k in body:
                    m[k] = body[k]
            self.msgs.append(m)
            return {'ok': True, 'id': m['id'], 'ts': m['ts'], 'msgs': [dict(x, mine=(x.get('dev') == body.get('dev'))) for x in self.msgs if x['id'] > (body.get('after') or 0)]}
        if re.search(r'/today', path):
            return {'ok': True, 'list': self.done, 'n': len(self.done)}
        if path.endswith('/done') and method == 'POST':
            self.done.append({'nick': body.get('nick') or '我', 'name': body.get('nick') or '我', 'ts': int(time.time() * 1000), 'dev': body.get('dev', '')})
            return {'ok': True, 'n': len(self.done), 'rank': len(self.done), 'list': self.done}
        if re.search(r'/dms', path):
            return {'ok': True, 'list': [], 'dms': []}
        return {'ok': True}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--app', default='p20')
    ap.add_argument('--port', type=int, default=8766)
    ap.add_argument('--base', default='321theology-parts')
    ap.add_argument('--shots', default='')
    a = ap.parse_args()
    root = f'http://127.0.0.1:{a.port}/{a.app}/'
    shots = pathlib.Path(a.shots) if a.shots else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
    be = Backend()
    errs = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, service_workers='block')
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)

        def handler(route):
            req = route.request
            u = req.url
            body = None
            try:
                body = json.loads(req.post_data) if req.post_data else {}
            except Exception:
                body = {}
            host = re.match(r'https://([^/]+)(.*)', u)
            h, path = host.group(1), host.group(2)
            if req.method == 'OPTIONS':
                route.fulfill(status=204, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'})
                return
            j = be.news(req.method, path, body) if 'church-news' in h else be.chat(req.method, path, body) if 'church-chat' in h else None
            if j is None:
                route.abort()
                return
            route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(j))
        ctx.route(re.compile(r'https://church-(news|chat)\.spch321\.workers\.dev/.*'), handler)

        # 1) 入口卡
        print('入口卡')
        pg.goto(root + 'index.html', wait_until='load')
        pg.wait_for_selector('#tabs button', timeout=60000)
        pg.click('#tabs button[data-tab="tools"]')
        pg.wait_for_selector('#xjEntry', timeout=8000)
        ok(pg.evaluate("document.getElementById('view').firstElementChild.id") == 'xjEntry', '工具頁：入口卡在最上方')
        href = pg.get_attribute('#xjEntry', 'href')
        ok(bool(re.match(r'xj\.html\?l=(zh-Hant|zh-Hans|en)$', href or '')), f'入口連結帶語言：{href}')
        if shots:
            pg.screenshot(path=str(shots / '1-tools.png'))
        pg.click('#tabs button[data-tab="today"]')
        pg.wait_for_function("document.querySelector('#xjEntry') && document.getElementById('view').lastElementChild.id==='xjEntry'", timeout=8000)
        ok(True, '今日頁：入口卡在最下方')
        pg.click('#tabs button[data-tab="courses"]')
        pg.wait_for_timeout(500)
        ok(pg.query_selector('#xjEntry') is None, '課程頁：沒有入口卡')

        # 2) 進入小家：建立
        print('建立小家')
        pg.goto(root + 'xj.html?l=zh-Hant', wait_until='load')
        pg.wait_for_selector('#view .card', timeout=8000)
        if shots:
            pg.screenshot(path=str(shots / '2-join.png'))
        txt = pg.inner_text('#view')
        ok('小家' in txt and ('建立' in txt or '加入' in txt), '未加入時顯示建立／加入')
        pg.evaluate("document.querySelectorAll('[data-xj]').length")
        btns = pg.evaluate("Array.from(document.querySelectorAll('#view [data-xj]')).map(b=>b.getAttribute('data-xj')+':'+b.textContent.trim().slice(0,12))")
        print('   ', btns)
        a_create = [b.split(':')[0] for b in btns if '建立' in b]
        if a_create:
            pg.click(f'#view [data-xj="{a_create[0]}"]')
            pg.wait_for_timeout(300)
        ids = pg.evaluate("Array.from(document.querySelectorAll('#view input, #view textarea')).map(e=>e.id)")
        print('    inputs', ids)
        for i, v in (('xjNm', '測試小家'), ('xjCNick', '小明'), ('xjP', '1234'), ('xjP2c', '1234'), ('xjKey', 'abc')):
            if i in ids:
                pg.fill('#' + i, v)
        if shots:
            pg.screenshot(path=str(shots / '3-create.png'))
        sub = pg.evaluate("Array.from(document.querySelectorAll('#view [data-xj]')).map(b=>b.getAttribute('data-xj'))")
        print('    actions', sub)
        go = [x for x in sub if 'create' in x.lower() or x in ('mk', 'docreate', 'cgo')]
        if go:
            pg.click(f'#view [data-xj="{go[0]}"]')
        pg.wait_for_selector('.xjcode', timeout=8000)
        ok('T3ST' in pg.inner_text('.xjcode'), '建立後顯示小家代碼')
        if shots:
            pg.screenshot(path=str(shots / '4-created.png'))
        pg.click('.xjbtns .btn.ghost')
        pg.wait_for_timeout(500)
        txt = pg.inner_text('#view')
        ok('測試小家' in txt, '小家主頁顯示小家名稱')
        ok('學習' in txt and '晨讀' not in txt, '用語「晨讀／晚禱」已換成「學習」')
        if shots:
            pg.screenshot(path=str(shots / '5-home.png'), full_page=True)

        # 3) 今天完成
        print('今天完成')
        fin = pg.query_selector('#view [data-xj="finish"]')
        ok(fin is not None, '有「我今天完成學習了」按鈕')
        if fin:
            fin.click()
            pg.wait_for_timeout(1200)
            ok(len(be.done) >= 1, '完成名單已送出')
            ok(pg.query_selector('#xjRw') is not None, '完成後跳出獎勵畫面')
            if shots:
                pg.screenshot(path=str(shots / '5b-reward.png'))
            if pg.query_selector('[data-xj="rwclose"]'):
                pg.click('[data-xj="rwclose"]')
                pg.wait_for_timeout(300)

        # 4) 聊天室
        print('聊天室')
        pg.evaluate("window.X321.xj.go('xjchat')")
        pg.wait_for_selector('#xjIn', timeout=8000)
        pg.fill('#xjIn', '平安，這是測試訊息')
        sendbtn = pg.evaluate("Array.from(document.querySelectorAll('[data-xj]')).map(b=>b.getAttribute('data-xj'))")
        print('    chat actions', sendbtn)
        pg.click('[data-xj="send"]')
        pg.wait_for_timeout(800)
        ok(any('測試訊息' in (m.get('text') or '') for m in be.msgs), '訊息送到後端')
        ok('這是測試訊息' in pg.inner_text('#view'), '訊息顯示在聊天室')
        if shots:
            pg.screenshot(path=str(shots / '6-chat.png'))
        # 輸入欄是否在可視範圍內
        pos = pg.evaluate("(function(){var e=document.getElementById('xjIn'); if(!e) return null; var r=e.getBoundingClientRect(); return {t:r.top,b:r.bottom,h:innerHeight};})()")
        ok(pos and 0 < pos['t'] and pos['b'] <= pos['h'] + 2, f'輸入欄在畫面內：{pos}')
        # 返回
        pg.click('#backBtn')
        pg.wait_for_timeout(500)
        ok(pg.evaluate("location.hash") in ('#/xj', ''), '聊天室返回 → 小家主頁')

        # 5) 關懷名單頁（沒有家長密碼驗證前只看得到密碼提示）
        pg.evaluate("window.X321.xj.go('xjcare')")
        pg.wait_for_timeout(600)
        ok('關懷' in pg.inner_text('#view'), '關懷名單頁可開')
        if shots:
            pg.screenshot(path=str(shots / '7-care.png'))

        # 6) 簡體、英文
        print('語言')
        pg.goto(root + 'xj.html?l=zh-Hans#/xj', wait_until='load')
        pg.wait_for_selector('#view .card', timeout=8000)
        t = pg.inner_text('#view')
        ok('测试小家' in t or '学习' in t, '簡體：文字已轉簡體')
        if shots:
            pg.screenshot(path=str(shots / '8-sc.png'))
        pg.goto(root + 'xj.html?l=en#/xj', wait_until='load')
        pg.wait_for_selector('#view .card', timeout=8000)
        t = pg.inner_text('#view')
        left = CJK.findall(re.sub(r'測試小家|小明', '', t))
        ok(not left, f'英文：畫面沒有中文殘留（{"".join(left[:20])}）')
        pg.evaluate("window.X321.xj.go('xjchat')")
        pg.wait_for_selector('#xjIn', timeout=8000)
        t = pg.inner_text('#app')
        left = CJK.findall(re.sub(r'測試小家|小明|平安，這是測試訊息', '', t))
        ok(not left, f'英文：聊天室沒有中文殘留（{"".join(left[:20])}）')
        if shots:
            pg.screenshot(path=str(shots / '9-en-chat.png'))

        ok(not errs, 'JS 錯誤：' + ('；'.join(errs[:4]) if errs else '無'))
        br.close()
    print('\n全部通過 ✔' if not FAILS else f'\n有 {len(FAILS)} 項失敗 ✘')
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
