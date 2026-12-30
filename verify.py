#!/usr/bin/env python3
"""
321theology-parts / verify.py —— 驗證 pNN 的靜態部分（不需要瀏覽器）。
用法：python3 verify.py --src /path/to/321theology3 --part 20
檢查項目：
  1 資料與來源逐課完全相同（中文 lessons、英文 ENC.lessons，一個字都不能差）
  2 課程範圍、部別、字彙、經文索引自洽
  3 每課中英 data-ref 清單一致（經文連結沒有掉）
  4 殼層裡沒有殘留第三冊識別字串
  5 所有內嵌 <script> 通過 node --check
  6 快取前綴與本機儲存名稱，不會被別的 App 誤清或誤讀
  7 跨部引用報告（本部課文提到本部以外的課次或部別）
"""
import argparse, json, re, subprocess, sys, pathlib, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build as B
import transform as TR

ROOT = pathlib.Path(__file__).resolve().parent
FAILS = []


def ok(cond, msg):
    print(('  ✔ ' if cond else '  ✘ ') + msg)
    if not cond:
        FAILS.append(msg)


def refs(html):
    return re.findall(r'data-ref=\\?"([^"\\]+)\\?"', html)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--part', type=int, required=True)
    a = ap.parse_args()
    n = a.part
    pdir = ROOT / f'p{n:02d}'
    src = B.pathlib.Path(a.src)

    S_html = (src / 'index.html').read_text(encoding='utf-8')
    S = B.parse_volume(S_html)
    out_html = (pdir / 'index.html').read_text(encoding='utf-8')
    O = B.parse_volume(out_html)
    ids = [L['id'] for L in S.core['index']['lessons'] if L['part'] == n]

    print(f'[1] 資料與來源一致（{ids[0]}–{ids[-1]}）')
    ok(list(O.lessons.keys()) == ids, f'中文課程 id 與順序 = {ids}')
    ok(list(O.enc['lessons'].keys()) == ids, '英文課程 id 與順序相同')
    lo_, hi_ = TR.part_range(S.core['index']['lessons'], n)
    for i in ids:
        ez, _ = TR.transform_lesson(S.lessons[i], 'zh', n, lo_, hi_)
        ee, _ = TR.transform_lesson(S.enc['lessons'][i], 'en', n, lo_, hi_)
        ok(O.lessons[i] == ez, f'{i} 中文＝來源＋（## 標記修正、跨部提示）')
        ok(O.enc['lessons'][i] == ee, f'{i} 英文＝來源＋（## 標記修正、跨部提示）')
        # 還原檢查：拿掉提示、把 <strong> 標題換回 ## 之後，必須與來源逐字相同（證明沒有誤改其他內容）
        def undo(o):
            t = json.dumps(o, ensure_ascii=False)
            XP = r'<a class=\\"xpart\\" href=\\"\.\./p\d\d/\\" style=\\"[^"\\]*\\">'
            t = re.sub(r'（見' + XP + r'第[一二三四五六七八九十]+部</a>）', '', t)
            t = re.sub(r' \(see ' + XP + r'Part [A-Za-z]+</a>\)', '', t)
            t = re.sub(r'（見第[一二三四五六七八九十]+部）', '', t)
            t = re.sub(r' \(see Part [A-Za-z]+\)', '', t)
            return t
        src_t = json.dumps(S.lessons[i], ensure_ascii=False)
        out_t = undo(O.lessons[i])
        src_t = TR.MARK_RE.sub(r'<p><strong>\1</strong></p>', src_t)
        ok(out_t == src_t, f'{i} 中文：拿掉提示後與來源完全相同（只多了提示與標題修正）')
        src_e = TR.MARK_RE.sub(r'<p><strong>\1</strong></p>', json.dumps(S.enc['lessons'][i], ensure_ascii=False))
        ok(undo(O.enc['lessons'][i]) == src_e, f'{i} 英文：拿掉提示後與來源完全相同')
        ok('<p>## ' not in json.dumps(O.lessons[i], ensure_ascii=False) + json.dumps(O.enc['lessons'][i], ensure_ascii=False), f'{i} 沒有殘留 ## 標記')

    print('[2] 自洽')
    idx = O.core['index']
    ok(list(idx['parts'].keys()) == [str(n)], f'index.parts 只有第 {n} 部')
    ok([L['id'] for L in idx['lessons']] == ids, 'index.lessons 與課程一致')
    ok(all(L['part'] == n for L in idx['lessons']), '每課 part 欄位 = ' + str(n))
    ok(list(O.enc['parts']) == [str(n)] and list(O.enc['partmeta']) == [str(n)], 'ENC.parts／partmeta 只有本部')
    lx = O.core['lexicon']
    ok(all(c in lx for i in ids for c in O.lessons[i]['lexicon']), '每課列出的原文字號都在字彙庫')
    ok(all(set(e['lessons']) <= set(ids) for e in lx.values()), '字彙庫的課次只剩本部')
    vs = O.core['verses']
    used = {r for i in ids for r in refs(json.dumps(O.lessons[i], ensure_ascii=False))}
    used_src = {r for i in ids for r in refs(json.dumps(S.lessons[i], ensure_ascii=False))}
    miss_out, miss_src = used - set(vs), used_src - set(S.core['verses'])
    ok(miss_out <= miss_src, f'課文用到的 {len(used)} 處經文都在經文索引（來源本來就缺的 {len(miss_src)} 處：{sorted(miss_src)} 不算）')
    ok(all(set(v) <= set(ids) for v in vs.values()), '經文索引的課次只剩本部')

    print('[3] 中英經文連結一致')
    for i in ids:
        zh = refs(json.dumps(O.lessons[i], ensure_ascii=False))
        en = refs(json.dumps(O.enc['lessons'][i], ensure_ascii=False))
        # 中文含五個版本；英文講章／教師本等同樣各一份。只比「去重後集合」避免版本欄位差異
        zs_ = refs(json.dumps(S.lessons[i], ensure_ascii=False)); es_ = refs(json.dumps(S.enc['lessons'][i], ensure_ascii=False))
        rel = lambda z_, e_: (set(e_) <= set(z_), len(set(z_) - set(e_)) <= max(5, len(set(z_)) // 20))
        # 以來源的中英對應關係為準：拆部不得讓它變差（第一冊來源本來就有少數中英經文連結不一致）
        ok(rel(zh, en) == rel(zs_, es_) or all(rel(zh, en)),
           f'{i} 英文連結與中文的對應與來源相同（中文 {len(set(zh))}、英文 {len(set(en))} 處不同經文）')

    V = B.VOLS[B.vol_of(n)]
    has_assess = (ROOT / 'assess' / f'p{n:02d}.py').exists()
    print('[3b] 自我評量題庫' + ('' if has_assess else '（本部尚無題庫，略過）'))
    CJKR = re.compile(r'[㐀-䶿一-鿿]')
    m_ = re.search(r'const ASSESS = (\{.*?\});\nlet AS_TMR', out_html, re.S)
    if has_assess:
        ok(bool(m_), '殼層內含 ASSESS 題庫')
    else:
        ok(not m_, '沒有題庫的部，殼層不含評量程式')
    if m_ and has_assess:
        A = json.loads(m_.group(1))
        ok(list(A.keys()) == ids, '每課都有題庫')
        pos = [0, 0, 0, 0]
        for i in ids:
            for lg in ('zh', 'en'):
                qz = A[i][lg]['quiz']
                good = len(qz) == 4 and all(len(q['o']) == 4 and len(set(q['o'])) == 4 and 0 <= q['a'] < 4 and q['e'] for q in qz)
                good = good and set(A[i][lg]['hw']) == {'see', 'prob', 'act'}
                ok(good, f'{i} {lg}：4 題、每題 4 個不同選項、有解釋、作業三段提示')
                if lg == 'zh':
                    for q in qz:
                        pos[q['a']] += 1
            en_txt = json.dumps(A[i]['en'], ensure_ascii=False)
            ok(not CJKR.search(en_txt), f'{i} 英文題庫沒有中文字')
        ok(max(pos) <= (4 * len(ids)) // 2, f'正確答案位置分佈平均：{pos}（共 {4 * len(ids)} 題）')

    print('[4] 殼層沒有殘留第三冊字串')
    segs = [out_html[:O.core_span[0]], out_html[O.core_span[1]:O.les_span[0]],
            out_html[O.les_span[1]:O.enc_span[0]], out_html[O.enc_span[1]:]]
    shell = '\n'.join(segs)
    # 「321學神神學（一）／（二）」是合集版入口窗的冊名，「本冊涵蓋第一至六部」是其他冊的字典詞條，皆刻意保留
    src_shell = '\n'.join([S_html[:S.core_span[0]], S_html[S.core_span[1]:S.les_span[0]], S_html[S.les_span[1]:S.enc_span[0]], S_html[S.enc_span[1]:]])
    # 本冊自己的識別字串不得殘留；其他冊的名稱（合集版入口列、字典詞條）刻意保留
    banned = [f"const KEY = '{V['gid']}'", f"IDB_NAME = '{V['gid']}'", f"pfx: '{V['th']}'", f'data-pfx="{V["th"]}"', f'"slug": "{V["slug"]}"',
              V['t_zh'], V['t_en'], '本冊涵蓋' + V['rng'], 'this volume covers ' + V['rng_en']]
    for bad in banned:
        if bad == '\0none':
            continue
        c = len(bad.findall(shell)) if hasattr(bad, 'findall') else shell.count(bad)
        ok(c == 0 or bad == '\0none', f'殼層無「{bad.pattern if hasattr(bad, "pattern") else bad}」（{c} 處）')
    # 工具頁的「第N冊 App」入口列就是「全書合集版」連結，與來源逐項相同
    for tok in ['openVol1()', 'openVol2()', 'openVol3()', "'https://spch321-sudo.github.io/321theology/'",
                "'https://spch321-sudo.github.io/321theology2/'", "'https://spch321-sudo.github.io/321theology3/'"]:
        ok(src_shell.count(tok) == shell.count(tok), f'合集版入口 {tok}：來源 {src_shell.count(tok)} 處、輸出 {shell.count(tok)} 處')
    print('  ℹ 本部所屬冊的合集版入口列待步驟 3 新增')

    print('[5] 內嵌 script 語法（node --check）')
    tmp = pathlib.Path(tempfile.mkdtemp())
    scripts = re.findall(r'<script(?![^>]*\bsrc=)(?![^>]*type="application/json")[^>]*>(.*?)</script>', out_html, re.S)
    bad = 0
    for k, js in enumerate(scripts):
        f = tmp / f's{k}.js'
        f.write_text(js, encoding='utf-8')
        r = subprocess.run(['node', '--check', str(f)], capture_output=True, text=True)
        if r.returncode:
            bad += 1
            print('     ', r.stderr.strip().splitlines()[:3])
    ok(bad == 0, f'{len(scripts)} 個內嵌 script 全部語法正確')
    for js in B.SHARED_JS:
        r = subprocess.run(['node', '--check', str(pdir / js)], capture_output=True, text=True)
        ok(r.returncode == 0, f'{js} 語法正確')

    print('[6] 快取前綴、儲存名稱')
    sw = (pdir / 'sw.js').read_text(encoding='utf-8')
    pfx = re.search(r"const PFX = '([^']+)'", sw).group(1)
    cv = re.search(r"const CACHE_VERSION = '([^']+)'", sw).group(1)
    others = ['g321theo-', 'g321theo2-', 'g321theo3-', 'g321theo1-', 'g321theo']
    ok(cv.startswith(pfx), f'CACHE_VERSION 以自己的前綴 {pfx} 開頭')
    ok(not any(pfx.startswith(o) or o.startswith(pfx) for o in others), '前綴與三冊合集版互不是對方的開頭（不會被誤清）')
    ok(json.loads((pdir / 'version.json').read_text())['v'] == cv, 'version.json 與 sw.js 版本相同')
    key = re.search(r"const KEY = '([^']+)'", shell).group(1)
    idb = re.search(r"const IDB_NAME = '([^']+)'", shell).group(1)
    ok(key == idb == f'tparts-p{n:02d}', f'localStorage／IndexedDB 名稱 = {key}')
    ok(not any(key.startswith(o) for o in ['g321theo']), '儲存名稱不以三冊的名稱開頭')
    m = json.loads((pdir / 'manifest.json').read_text(encoding='utf-8'))
    ok(m['scope'] == './' and m['start_url'] == './index.html' and m['id'].endswith(f'/p{n:02d}/'),
       f'manifest：id={m["id"]}、scope、start_url 正確')
    ok(all((pdir / i['src']).exists() for i in m['icons']), 'manifest 圖示檔都存在')
    core_list = re.search(r'const CORE = \[(.*?)\]', sw, re.S).group(1)
    ok(all((pdir / f.strip().strip("'").lstrip('./')).exists() for f in core_list.split(',')
           if f.strip().strip("'") not in ('./',)), 'sw.js 預快取清單的檔案都存在')

    print('[7] 跨部引用報告')
    ln = {L['id']: L['number'] for L in S.core['index']['lessons']}
    lo, hi = min(ln[i] for i in ids), max(ln[i] for i in ids)
    num = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}

    def zhn(t):
        if '百' in t:
            h, r = t.split('百', 1)
            return (num.get(h, 1) if h else 1) * 100 + (zhn(r) if r else 0)
        if '十' in t:
            h, r = t.split('十', 1)
            return (num.get(h, 1) if h else 1) * 10 + (num.get(r, 0) if r else 0)
        return num.get(t, 0)

    rows = []
    for i in ids:
        blob = re.sub(r'<[^>]+>', '', json.dumps(O.lessons[i], ensure_ascii=False).replace('\\n', ' '))
        blob = re.sub(r'（見<a class="xpart"[^>]*>第[一二三四五六七八九十]+部</a>）', '', blob)
        blob = re.sub(r'（見第[一二三四五六七八九十]+部）', '', blob)  # 建置時加的提示不算原文引用
        for mm in re.finditer(r'第([一二三四五六七八九十百]+)課', blob):
            k = zhn(mm.group(1))
            before = blob[max(0, mm.start() - 14):mm.start()]
            if f'第{B.ZH_NUM[n]}部' in before or '這一部' in before or '本部' in before:
                continue  # 「第二十部〈無己〉的第一課」說的是本部自己的第一課，不是外部引用
            if not (lo <= k <= hi):
                rows.append((i, f'第{mm.group(1)}課', blob[max(0, mm.start() - 18):mm.end() + 18]))
        for mm in re.finditer(r'(前十九部|第([一二三四五六七八九十]+)部)', blob):
            if mm.group(1) == '前十九部' or zhn(mm.group(2)) != n:
                rows.append((i, mm.group(1), blob[max(0, mm.start() - 18):mm.end() + 18]))
    rd = ROOT / 'reports'
    rd.mkdir(exist_ok=True)
    with open(rd / f'p{n:02d}-crossrefs.md', 'w', encoding='utf-8') as f:
        f.write(f'# 第{n}部 跨部引用（本部課文提到本部以外的課或部）\n\n共 {len(rows)} 處。\n\n')
        f.write('| 課 | 引用 | 前後文 |\n|---|---|---|\n')
        for r in rows:
            f.write(f'| {r[0]} | {r[1]} | …{r[2].replace("|", "｜")}… |\n')
    print(f'  ℹ 共 {len(rows)} 處，已寫入 reports/p{n:02d}-crossrefs.md')

    print('\n' + ('全部通過 ✔' if not FAILS else f'有 {len(FAILS)} 項失敗 ✘'))
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
