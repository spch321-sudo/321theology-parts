#!/usr/bin/env python3
"""
321theology-parts / verify_browser.py —— 在真實瀏覽器（Playwright）載入 pNN 並逐項檢查。
用法：先在專案根目錄開伺服器：  python3 -m http.server 8765 --bind 127.0.0.1
      再執行：                  python3 -I verify_browser.py --part 20 [--port 8765]
檢查：無 JS 錯誤、頁面標題、四個主分頁、7 課×5 本（中文）、經文反查只列本部課程、
      想更深則數與資料一致、英文模式逐課逐本零中文殘留、儲存名稱、Service Worker 範圍與快取前綴、離線重開。
"""
import argparse, json, pathlib, re, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
CJK = re.compile(r'[㐀-䶿一-鿿]')
DEPTHS = ['card', 'core8', 'live4', 'full', 'sermon']
FAILS, ERRS = [], []


def ok(cond, msg):
    print(('  ✔ ' if cond else '  ✘ ') + msg)
    if not cond:
        FAILS.append(msg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', type=int, required=True)
    ap.add_argument('--port', type=int, default=8765)
    a = ap.parse_args()
    n = a.part
    PN_ZH = '一二三四五六七八九十'[n-1] if n<=10 else ('十'+'一二三四五六七八九'[n-11] if n<20 else '二十')
    PN_EN = ['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen','Twenty'][n]
    base = f'http://127.0.0.1:{a.port}/p{n:02d}/index.html'
    data = ROOT / 'data' / f'p{n:02d}'
    lessons = json.loads((data / 'lessons.json').read_text(encoding='utf-8'))
    enc = json.loads((data / 'enc.json').read_text(encoding='utf-8'))
    core = json.loads((data / 'core.json').read_text(encoding='utf-8'))
    ids = list(lessons.keys())
    key = f'tparts-p{n:02d}'
    name = core['index']['parts'][str(n)]['name']
    name_en = enc['partmeta'][str(n)]['name']
    exp_deeper = {i: len(re.findall(r'<details class="deeper"', lessons[i]['views']['sermon'])) for i in ids}

    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={'width': 430, 'height': 900}, service_workers='allow')
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: ERRS.append('PAGEERR ' + str(e)[:200]))
        pg.on('console', lambda m: ERRS.append('CONSOLE ' + m.text[:200]) if m.type == 'error' else None)

        print('[A] 載入與主分頁（繁體）')
        pg.goto(base, wait_until='load')
        pg.wait_for_function("typeof IDX!=='undefined' && IDX.lessons && IDX.lessons.length>0", timeout=30000)
        pg.wait_for_timeout(1500)
        ok(pg.title() == f'321學神神學｜{name}', f'頁面標題 =「{pg.title()}」')
        ok(pg.evaluate("IDX.lessons.map(x=>x.id)") == ids, f'IDX.lessons = {ids[0]}–{ids[-1]}（{len(ids)} 課）')
        ok(pg.evaluate("Object.keys(IDX.parts)") == [str(n)], 'IDX.parts 只有本部')
        for tab in ['課程', '工具', '我的', '今日']:
            pg.evaluate("t=>{const b=[...document.querySelectorAll('button')].find(x=>x.textContent.replace(/\\s/g,'').endsWith(t)&&x.closest('nav,#nav,.tabs,footer,.bar'));if(b)b.click();}", tab)
            pg.wait_for_timeout(500)
            txt = pg.evaluate("document.querySelector('#view').innerText")
            ok(len(txt) > 20 and 'undefined' not in txt and '[object' not in txt, f'分頁「{tab}」畫面正常（{len(txt)} 字）')
        pg.evaluate("[...document.querySelectorAll('button')].find(x=>x.textContent.replace(/\\s/g,'').endsWith('課程')).click()")
        pg.wait_for_timeout(600)
        view = pg.evaluate("document.querySelector('#view').innerText")
        ok(name in view, f'課程頁出現部名「{name}」')
        nums = pg.evaluate("[...document.querySelectorAll('#view button.row .num')].map(x=>x.textContent.trim())")
        want = [str(core['index']['lessons'][k]['number']) for k in range(len(ids))]
        ok(nums == want, f'全新使用者第一次開課程頁，本部預設展開並列出 {want[0]}–{want[-1]}（實際 {nums}）')

        print('[B] 逐課逐本（繁體）')
        for i in ids:
            for d in DEPTHS:
                r = pg.evaluate("""async ([i,d])=>{ await openLesson(i,d); await new Promise(r=>setTimeout(r,120));
                    const v=document.querySelector('#view'); return {len:v.innerText.length, deeper:v.querySelectorAll('details.deeper').length,
                    vs:v.querySelectorAll('a.vs').length, bad:/undefined|NaN|\\[object/.test(v.innerText)}; }""", [i, d])
                good = r['len'] > 40 and not r['bad']
                if d == 'sermon':
                    good = good and r['deeper'] == exp_deeper[i]
                ok(good, f'{i} {d}：{r["len"]} 字、經文連結 {r["vs"]}、想更深 {r["deeper"]}'
                   + (f'（資料 {exp_deeper[i]}）' if d == 'sermon' else ''))

        print('[C] 互動：想更深展開、經文反查')
        pg.evaluate("openLesson('" + ids[0] + "','sermon')")
        pg.wait_for_timeout(500)
        opened = pg.evaluate("""(()=>{const d=document.querySelector('details.deeper'); if(!d) return false; d.open=true; return d.open && d.innerText.length>50;})()""")
        ok(opened, '想更深可展開且有內容')
        pg.evaluate("document.querySelector('#view a.vs').click()")
        pg.wait_for_timeout(500)
        sheet_ids = pg.evaluate("[...document.querySelectorAll('#sheet button.row')].map(x=>x.getAttribute('onclick')).join(' ')")
        found = set(re.findall(r"openLesson\('(L\d+)'\)", sheet_ids))
        ok(bool(found) and found <= set(ids), f'經文反查只列本部課程：{sorted(found)}')

        print('[D] 儲存名稱、Service Worker、離線')
        keys = pg.evaluate("Object.keys(localStorage)")
        ok(key in keys, f'本機儲存使用「{key}」（現有鍵：{keys}）')
        ok(not any(k.startswith('g321theo') for k in keys), '沒有寫入三冊合集版的儲存鍵')
        sw = pg.evaluate("""async()=>{ const r=await navigator.serviceWorker.ready; return {scope:r.scope}; }""")
        ok(sw['scope'].endswith(f'/p{n:02d}/'), f'Service Worker 範圍 = {sw["scope"]}')
        pg.wait_for_timeout(2500)
        cks = pg.evaluate("caches.keys()")
        ok(bool(cks) and all(c.startswith(f'tparts-p{n:02d}-') for c in cks), f'快取名稱皆以 tparts-p{n:02d}- 開頭：{cks}')
        ctx.set_offline(True)
        pg2 = ctx.new_page()
        try:
            pg2.goto(base, wait_until='load', timeout=30000)
            pg2.wait_for_function("typeof IDX!=='undefined' && IDX.lessons && IDX.lessons.length>0", timeout=20000)
            ok(pg2.title() == f'321學神神學｜{name}', '離線時重開頁面成功（來自快取）')
        except Exception as e:
            ok(False, '離線重開失敗：' + str(e)[:120])
        pg2.close()
        ctx.set_offline(False)

        print('[E] 英文模式逐課逐本（不得有中文）')
        pg.evaluate("(k)=>{const s=JSON.parse(localStorage.getItem(k)||'{}'); s.settings=s.settings||{}; s.settings.lang='en'; localStorage.setItem(k,JSON.stringify(s));}", key)
        pg.goto(base, wait_until='load')
        pg.wait_for_function("typeof IDX!=='undefined' && IDX.lessons && IDX.lessons.length>0", timeout=30000)
        pg.wait_for_timeout(1500)
        ok(pg.evaluate("lang()") == 'en', '語言已切到英文')
        bar = pg.evaluate("document.querySelector('#ttl').textContent")
        ok(bar == f'321 Theology | {name_en}', f'英文模式 App 標題列 =「{bar}」')
        for tab in ['課程', '工具', '我的', '今日']:
            pg.evaluate("document.querySelector('#view').innerHTML=''")
        for i in ids:
            for d in DEPTHS:
                r = pg.evaluate("""async ([i,d])=>{ await openLesson(i,d); await new Promise(r=>setTimeout(r,120));
                    const v=document.querySelector('#view'); return {len:v.innerText.length, txt:v.innerText,
                    deeper:v.querySelectorAll('details.deeper').length}; }""", [i, d])
                cj = CJK.findall(r['txt'])
                good = r['len'] > 40 and not cj
                if d == 'sermon':
                    good = good and r['deeper'] == exp_deeper[i]
                ok(good, f'{i} {d}：{r["len"]} 字、中文殘留 {len(cj)}'
                   + (f'（{"".join(cj[:12])}）' if cj else ''))

        if (ROOT / "assess" / f"p{n:02d}.py").exists():
            print('[F] 自我評量：測驗、作業、分享報告（繁體）')
            pg.goto(base, wait_until='load')
            pg.wait_for_function("typeof IDX!=='undefined' && IDX.lessons && IDX.lessons.length>0", timeout=30000)
            pg.evaluate("(k)=>{const s=JSON.parse(localStorage.getItem(k)||'{}'); s.settings=s.settings||{}; s.settings.lang='zh-Hant'; localStorage.setItem(k,JSON.stringify(s));}", key)
            pg.goto(base, wait_until='load')
            pg.wait_for_function("typeof assessHTML==='function' && IDX.lessons.length>0", timeout=30000)
            for i in ids:
                for d in DEPTHS:
                    r = pg.evaluate("""async ([i,d])=>{ await openLesson(i,d); await new Promise(r=>setTimeout(r,80));
                        const a=document.querySelector('#assess'); return a? {id:a.getAttribute('data-id'), radios:a.querySelectorAll('input[type=radio]').length, ta:a.querySelectorAll('textarea').length}:null; }""", [i, d])
                    ok(bool(r) and r['id'] == i and r['radios'] == 16 and r['ta'] == 3, f'{i} {d}：有自我評量卡（16 個選項、3 個作業欄）')
            # 完整流程（用 L127）
            lid = ids[2] if len(ids) > 2 else ids[0]
            pg.evaluate("openLesson('%s','core8')" % lid)
            pg.wait_for_timeout(400)
            bank = pg.evaluate("ASSESS['%s'].zh.quiz.map(q=>q.a)" % lid)
            # 先故意不作答就交卷 → 不應交卷成功
            pg.evaluate("asSubmitQuiz()")
            ok(pg.evaluate("asSt('%s').quiz" % lid) is None, '沒作答就交卷：不成立')
            # 前三題答對、最後一題答錯
            for qi, a in enumerate(bank):
                pick = a if qi < 3 else (a + 1) % 4
                pg.evaluate("asPick(%d,%d)" % (qi, pick))
            pg.evaluate("asSubmitQuiz()")
            qz = pg.evaluate("asSt('%s').quiz" % lid)
            ok(qz and qz['score'] == 3 and qz['total'] == 4, f'交卷計分正確：{qz}')
            shown = pg.evaluate("document.querySelector('#assess').innerText")
            ok('3 / 4' in shown and ('✓' in shown and '✗' in shown), '交卷後顯示分數、對錯標記與解釋')
            # 作業：不足字數不能完成
            pg.fill('#assess [data-f="see"]', '太短')
            pg.wait_for_timeout(600)
            pg.evaluate("asSubmitHw()")
            ok(not pg.evaluate("asSt('%s').hwDone" % lid), '作業字數不足：不能完成，只存草稿')
            long = '這是我這一週真實的看見與回應，寫得足夠長度。'
            for k in ('see', 'prob', 'act'):
                pg.fill('#assess [data-f="%s"]' % k, long + k)
            pg.fill('#assess [data-f="cls"]', '測試班A')
            pg.fill('#assess [data-f="name"]', '小明')
            pg.wait_for_timeout(600)
            pg.evaluate("asSubmitHw()")
            ok(pg.evaluate("asSt('%s').hwDone" % lid), '作業三段達標：完成')
            rep = pg.evaluate("asReport('%s')" % lid)
            ok(rep.startswith('【321學神神學｜第' + PN_ZH + '部 ') and '班級：測試班A　姓名：小明' in rep and '測驗：3／4' in rep
               and long + 'see' in rep and long + 'act' in rep, '分享報告開頭帶出班級、姓名、測驗分數與三段作業')
            # 重新載入後資料還在
            pg.goto(base, wait_until='load')
            pg.wait_for_function("typeof assessHTML==='function' && IDX.lessons.length>0", timeout=30000)
            keep = pg.evaluate("JSON.parse(localStorage.getItem('%s')).assess" % key)
            ok(keep['meta']['cls'] == '測試班A' and keep['lessons'][lid]['hwDone'] and keep['lessons'][lid]['quiz']['score'] == 3, '重新載入後班級、測驗、作業都還在')
            # 重做測驗
            pg.evaluate("openLesson('%s','core8')" % lid)
            pg.wait_for_timeout(300)
            pg.evaluate("asRetry()")
            ok(pg.evaluate("asSt('%s').quiz" % lid) is None, '重做測驗：清掉成績')

            print('[F2] 自我評量（英文）')
            pg.evaluate("(k)=>{const s=JSON.parse(localStorage.getItem(k)||'{}'); s.settings.lang='en'; localStorage.setItem(k,JSON.stringify(s));}", key)
            pg.goto(base, wait_until='load')
            pg.wait_for_function("typeof assessHTML==='function' && IDX.lessons.length>0", timeout=30000)
            pg.evaluate("openLesson('%s','core8')" % lid)
            pg.wait_for_timeout(400)
            txt = pg.evaluate("document.querySelector('#assess').innerText + ' ' + [...document.querySelectorAll('#assess input,#assess textarea')].map(x=>x.placeholder||'').join(' ')")
            ok(not CJK.findall(txt), '英文模式：評量卡沒有中文字（含輸入框提示）')
            pg.evaluate("asRetry()")
            for qi, a in enumerate(pg.evaluate("ASSESS['%s'].en.quiz.map(q=>q.a)" % lid)):
                pg.evaluate("asPick(%d,%d)" % (qi, a))
            pg.evaluate("asSubmitQuiz()")
            pg.evaluate("asReopenHw()")
            for k in ('see', 'prob', 'act'):
                pg.fill('#assess [data-f="%s"]' % k, 'This is my honest response for this week, written long enough. ' + k)
            pg.wait_for_timeout(600)
            pg.evaluate("asSubmitHw()")
            rep = pg.evaluate("asReport('%s')" % lid)
            ok(not CJK.findall(rep.replace('測試班A', '').replace('小明', '')) and rep.startswith('[321 Theology | Part ' + PN_EN), '英文分享報告全英文：' + rep.splitlines()[0])


        print('[G] 部際導覽（工具頁）')
        for lg in ('zh-Hant', 'en'):
            pg.evaluate("(a)=>{const s=JSON.parse(localStorage.getItem(a[0])||'{}'); s.settings=s.settings||{}; s.settings.lang=a[1]; localStorage.setItem(a[0],JSON.stringify(s));}", [key, lg])
            pg.goto(base, wait_until='load')
            pg.wait_for_function("typeof navRows==='function' && IDX.lessons.length>0", timeout=30000)
            pg.evaluate("[...document.querySelectorAll('button')].find(x=>x.textContent.replace(/\\s/g,'').endsWith(lang()==='en'?'Tools':'工具')).click()")
            pg.wait_for_timeout(500)
            txt = pg.evaluate("document.querySelector('#view').innerText")
            exp_prev, exp_next = (n > 1), (n < 20)
            if lg == 'en':
                ok(not CJK.findall(txt), '英文工具頁沒有中文字')
                ok('Bookshelf' in txt and ('Previous: Part' in txt) == exp_prev and ('Next: Part' in txt) == exp_next and 'Volume' in txt, '英文工具頁有書架、上／下一部、合集版入口')
            else:
                ok('回書架' in txt and ('上一部：' in txt) == exp_prev and ('下一部：' in txt) == exp_next and '全書合集版' in txt, '繁體工具頁有書架、上／下一部、合集版入口')
            gos = pg.evaluate("""(()=>{ const out=[]; window.navGo=h=>out.push(h); window.open=u=>out.push('open:'+u);
                [...document.querySelectorAll('#view button.row')].filter(b=>/navGo|navVol/.test(b.getAttribute('onclick')||'')).forEach(b=>b.click()); return out; })()""")
            want = ['../'] + ([f'../p{n-1:02d}/'] if n > 1 else []) + ([f'../p{n+1:02d}/'] if n < 20 else [])
            ok(gos[:len(want)] == want and gos[-1].startswith('open:https://spch321-sudo.github.io/321theology'), f'導覽按鈕目標正確：{gos}')
        b.close()

    print('\n瀏覽器錯誤：' + (f'{len(ERRS)} 則' if ERRS else '無'))
    external = [e for e in ERRS if re.search(r'Failed to load resource|net::ERR|ERR_', e)]
    real = [e for e in ERRS if e not in external]
    for e in real[:10]:
        print('   ✘', e)
    for e in external[:6]:
        print('   ℹ（外部連線，沙盒無法連）', e)
    ok(not real, '沒有 JavaScript 錯誤')
    print('\n' + ('全部通過 ✔' if not FAILS else f'有 {len(FAILS)} 項失敗 ✘'))
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
