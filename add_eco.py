#!/usr/bin/env python3
"""把二十部（p01–p20）接上 321 App 生態系。build.py 重建某一部之後要再跑一次（可重複執行，已套用就略過）。
    python3 add_eco.py            # 全部二十部
    python3 add_eco.py 20         # 只處理第二十部
每一部做三件事：
1. index.html 結尾載入書架的 ../eco321.js（data-auto：設定頁「檢查更新」下面多一顆「更多 321 App」；
   從空中團契總入口進來時左下角有「⌂」回入口；記下最近用過；小智回答下面有延伸閱讀）。
2. xz2.js 套用「讀者資料全家族共用」補丁（k321.xzprofile）。
3. 版號加尾碼（sw.js、version.json、index.html 一致），手機才會換新版。"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent
ECO_V = 'eco1231c'; SUF = '-eco1231'
A = "try { ST = JSON.parse(localStorage.getItem(LSK()) || '{}') || {}; } catch (e) { ST = {}; }"
B = "function save() { try { localStorage.setItem(LSK(), JSON.stringify(ST)); } catch (e) {}"
A2 = A + """
    /* 讀者資料全家族共用（pf1230）：在任何一個 321 App 填過，其他 App 直接沿用；較新的那一份為準 */
    try { const sh = JSON.parse(localStorage.getItem('k321.xzprofile') || 'null'); if (ST && typeof ST === 'object' && sh && Array.isArray(sh.profiles) && sh.profiles.length && (sh.t || 0) > (ST.pft || 0)) { ST.profiles = sh.profiles; ST.pfIdx = sh.pfIdx || 0; ST.pft = sh.t; } } catch (e) {}"""
B2 = """function save() { try { if (ST && Array.isArray(ST.profiles) && ST.profiles.some(p => p && Object.keys(p).some(k => p[k]))) { let sh = null; try { sh = JSON.parse(localStorage.getItem('k321.xzprofile') || 'null'); } catch (e) {} if (!sh || JSON.stringify(sh.profiles) !== JSON.stringify(ST.profiles) || (sh.pfIdx || 0) !== (ST.pfIdx || 0)) { ST.pft = Date.now(); localStorage.setItem('k321.xzprofile', JSON.stringify({ profiles: ST.profiles, pfIdx: ST.pfIdx || 0, t: ST.pft })); } } } catch (e) {}
    try { localStorage.setItem(LSK(), JSON.stringify(ST)); } catch (e) {}"""
def rd(p): return p.read_text(encoding='utf-8')
def wr(p, s): p.write_text(s, encoding='utf-8')
def one(n):
    d = ROOT / ('p%02d' % n); out = []
    ix = d / 'index.html'; s = rd(ix)
    tag = ("<script>/* 321 App 生態系 */window.ECO321_ME='321theology-parts/p%02d';window.ECO321_BASE=/github\\.io$/.test(location.hostname)?'/':'../../';</script>\n"
           '<script src="../eco321.js?v=%s" data-auto></script>\n') % (n, ECO_V)
    if 'eco321.js' in s:
        t = re.sub(r'\.\./eco321\.js\?v=eco\w+', '../eco321.js?v=' + ECO_V, s)
        if t != s: wr(ix, t); s = t; out.append('eco版本')
    else:
        i = s.rfind('</body>'); assert i > 0, 'no </body>'
        s = s[:i] + tag + s[i:]; wr(ix, s); out.append('eco')
    xz = d / 'xz2.js'; x = rd(xz)
    if 'k321.xzprofile' not in x:
        assert x.count(A) == 1 and x.count(B) == 1, 'xz2 anchors'
        wr(xz, x.replace(A, A2).replace(B, B2)); out.append('xz2')
    if out:
        v = json.loads(rd(d / 'version.json'))['v']
        if not v.endswith(SUF):
            nv = v + SUF; c = 0
            for f in ['version.json', 'sw.js', 'index.html', 'xj.html']:
                p = d / f
                if p.exists():
                    t = rd(p)
                    if v in t: wr(p, t.replace(v, nv)); c += 1
            out.append('版號×%d' % c)
    return out
if __name__ == '__main__':
    for n in ([int(a) for a in sys.argv[1:]] or range(1, 21)):
        print('p%02d' % n, one(n) or '已套用')
