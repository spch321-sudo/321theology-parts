#!/usr/bin/env python3
"""
321theology-parts / build.py
把《321學神神學》某一冊的單檔 index.html，依「部」拆成獨立 PWA（pNN/）。

用法（試點：第三冊第二十部）：
    python3 build.py --src /path/to/321theology3 --part 20

只動「殼層程式」裡寫死的冊名、前綴與計數文字；課程資料（APPCORE／APPLESSONS／ENC）
只做「依部過濾」，內容一個字都不改。所有替換都要求出現次數符合預期，不符就停下來，
避免誤傷或漏改。
"""
import argparse, json, re, shutil, sys, pathlib, datetime, random, importlib.util
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import transform as TR
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent
ZH_NUM = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四',
          '十五', '十六', '十七', '十八', '十九', '二十']
EN_NUM = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve',
          'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty']
EN_LOW = [w.lower() for w in EN_NUM]
# 簡體部名（只用在 coread 的 data-app-zs 這類靜態屬性；頁面內文由 App 自己轉簡體）
PART_ZS = {1: '神学导论', 2: '圣经论', 3: '释经学', 4: '圣约论', 5: '神论', 6: '三一神论', 7: '创造论与护理论', 8: '人论',
           9: '罪论', 10: '苦难神学', 11: '基督论', 12: '救恩论', 13: '属灵操练', 14: '圣灵论', 15: '教会论',
           16: '基督教伦理', 17: '华人处境神学', 18: '神国论', 19: '末世论', 20: '无己'}
SHARED_JS = ['xz2.js', 'xzm.js', 'coread.js', 'cpar.js', 'peerjs.min.js']
BUILD_TAG = 'b' + datetime.date.today().strftime('%m%d')



# 各冊殼層的識別字串（來源冊 → 該冊獨有的名稱、前綴、範圍）
VOLS = {
    1: dict(src='321theology', gid='g321theo', th='th1-', app='theology', slug='321theology',
            t_zh=re.compile(r'321學神神學(?!（|｜)'), t_sc=re.compile(r'321学神神学(?!（|｜)'), t_en='\0none', t_en_par='\0none',
            short=None, rng='第一至六部', rng_en='Parts One to Six', v1=True,
            counters=[("六部 · 三十九課", '第{z}部 · {zk}課', 3), ('四部二十五課', '第{z}部・{zk}課', 1),
                      ("'6 Parts · 39 Lessons'", "'Part {n} · {k} Lessons'", 1),
                      ('"Six Parts · thirty-nine lessons"', '"Part {n} · {ek} lessons"', 1),
                      ('二十五課中，你開始了', '{zk}課中，你開始了', 1),
                      ('Of twenty-five lessons you have begun', 'Of {ek} lessons you have begun', 1)]),
    2: dict(src='321theology2', gid='g321theo2', th='th2-', app='321theology2', slug='321theology2',
            t_zh='321學神神學（二）', t_sc='321学神神学（二）', t_en='321 Theology II', t_en_par='321 Theology (II)',
            short='321神學二', rng='第七至十二部', rng_en='Parts Seven to Twelve',
            counters=[("'6 Parts · 39 Lessons'", "'Part {n} · {k} Lessons'", 1),
                      ('"Six Parts · thirty-nine lessons"', '"Part {n} · {ek} lessons"', 1),
                      ('二十五課中，你開始了', '{zk}課中，你開始了', 1),
                      ('Of twenty-five lessons you have begun', 'Of {ek} lessons you have begun', 1)]),
    3: dict(src='321theology3', gid='g321theo3', th='th3-', app='321theology3', slug='321theology3',
            t_zh='321學神神學（三）', t_sc='321学神神学（三）', t_en='321 Theology III', t_en_par='321 Theology (III)',
            short='321神學三', rng='第十三至二十部', rng_en='Parts Thirteen to Twenty',
            counters=[("'8 Parts · 46 Lessons'", "'Part {n} · {k} Lessons'", 1),
                      ('"Eight Parts · forty-six lessons"', '"Part {n} · {ek} lessons"', 1),
                      ('四十六課中，你開始了', '{zk}課中，你開始了', 1),
                      ('Of forty-six lessons you have begun', 'Of {ek} lessons you have begun', 1)]),
}


def vol_of(part):
    return 2 if 7 <= part <= 12 else 3 if 13 <= part <= 20 else 1

# ───────────────────────── 解析 ─────────────────────────
def script_span(s, open_tag, start=0):
    i = s.index(open_tag, start)
    a = i + len(open_tag)
    return a, s.index('</script>', a)


def json_literal_end(js, start):
    """從 start（第一個 '{'）開始，字串感知的括號配對，回傳結尾（不含）位置。"""
    depth, i, instr, esc = 0, start, False, False
    while True:
        c = js[i]
        if instr:
            if esc:
                esc = False
            elif c == '\\':
                esc = True
            elif c == '"':
                instr = False
        else:
            if c == '"':
                instr = True
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    return i + 1
        i += 1


def dump_for_script(obj):
    """寫回 <script> 內：不能出現 </script>，也避開 <!--。"""
    t = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    return t.replace('</', '<\\/').replace('<!--', '\\u003c!--')


class Parsed:
    pass


def parse_volume(html):
    p = Parsed()
    p.single = '<script id="APPDATA" type="application/json">' in html   # 第一冊：全部資料在同一個 JSON 區塊
    if p.single:
        a, b = script_span(html, '<script id="APPDATA" type="application/json">')
        D = json.loads(html[a:b])
        p.core_span = (a, b)
        p.les_span = (b, b)          # 沒有獨立的課文區塊：用零長度區間，讓切段邏輯不變
        p.core = {k: D[k] for k in ('index', 'lexicon', 'verses')}
        p.lessons = D['lessons']
    else:
        a, b = script_span(html, '<script id="APPCORE" type="application/json">')
        p.core_span = (a, b)
        p.core = json.loads(html[a:b])
        a2, b2 = script_span(html, '<script id="APPLESSONS" type="application/json">')
        p.les_span = (a2, b2)
        p.lessons = json.loads(html[a2:b2])['lessons']
    xi = html.index('<script id="XZ2I">')
    xe = html.index('</script>', xi)
    m0 = html.index('<script>', xe)
    p.main_span = (m0 + len('<script>'), html.index('</script>', m0))
    js = html[p.main_span[0]:p.main_span[1]]
    e0 = js.index('const ENC = ') + len('const ENC = ')
    e1 = json_literal_end(js, e0)
    p.enc = json.loads(js[e0:e1])
    p.enc_span = (p.main_span[0] + e0, p.main_span[0] + e1)
    # 第二冊的 ENC.partmeta／ENC.parts 是主程式裡獨立的兩行；第三冊則寫在 ENC 常數裡。統一搬進常數，並記下要從殼層刪掉的位置
    p.enc_extra_spans = []
    for key in ('partmeta', 'parts'):
        if key not in p.enc:
            m = re.search(r'^ENC\.%s = (\{.*\});[ \t]*$' % key, js, re.M)
            if not m:
                sys.exit(f'找不到 ENC.{key}')
            p.enc[key] = json.loads(m.group(1))
            p.enc_extra_spans.append((p.main_span[0] + m.start(), p.main_span[0] + m.end() + 1))
    return p


# ───────────────────────── 依部過濾資料 ─────────────────────────
def filter_part(p, n):
    idx = p.core['index']
    lessons_meta = [L for L in idx['lessons'] if L['part'] == n]
    if not lessons_meta:
        sys.exit(f'找不到第 {n} 部的課程（這一冊沒有這一部）')
    ids = [L['id'] for L in lessons_meta]
    idset = set(ids)
    core = {
        'index': {**idx, 'parts': {str(n): idx['parts'][str(n)]}, 'lessons': lessons_meta},
        'lexicon': {c: {**e, 'lessons': [l for l in e['lessons'] if l in idset]}
                    for c, e in p.core['lexicon'].items() if set(e['lessons']) & idset},
        'verses': {r: [l for l in v if l in idset]
                   for r, v in p.core['verses'].items() if set(v) & idset},
    }
    lessons = {i: p.lessons[i] for i in ids}
    enc = {k: v for k, v in p.enc.items() if k not in ('lessons', 'parts', 'partmeta')}   # 第一冊的 loci／groups／topics 等全書資料原樣保留
    enc.update({
        'lessons': {i: p.enc['lessons'][i] for i in ids},
        'parts': {str(n): p.enc['parts'][str(n)]},
        'partmeta': {str(n): p.enc['partmeta'][str(n)]},
    })
    # 一致性檢查：每課自己列的原文字號，都要在這一部的字彙庫裡
    for i in ids:
        miss = [c for c in lessons[i]['lexicon'] if c not in core['lexicon']]
        if miss:
            sys.exit(f'{i} 的原文字號不在字彙庫：{miss}')
    return ids, core, lessons, enc


# ───────────────────────── 殼層文字替換 ─────────────────────────
def cut_spans(html, a, b, spans):
    """回傳 html[a:b]，並刪掉其中落在 spans 的片段。"""
    out, pos = [], a
    for x, y in sorted(spans):
        if x >= a:
            out.append(html[pos:x]); pos = y
    out.append(html[pos:b])
    return ''.join(out)


def find_all(pat, text):
    return sorted(set(re.findall(pat, text)))


def shell_edits(n, ids, meta_zh, meta_en, version, color, V, shell):
    base_title_zh = V['t_zh']
    cpar_old = re.search(r'cpar\.js\?v=[^"\']+', shell).group(0)
    def one(pat):
        r = find_all(pat, shell)
        if len(r) != 1:
            sys.exit(f'殼層裡找不到唯一的 {pat!r}：{r}')
        return r[0]
    z, e = ZH_NUM[n], EN_NUM[n]
    k = len(ids)
    zk, ek = ZH_NUM[k], EN_LOW[k]
    name, name_en = meta_zh['name'], meta_en['name']
    tz = f'321學神神學｜{name}'
    tzs = f'321学神神学｜{PART_ZS.get(n, name)}'
    ten = f'321 Theology | {name_en}'
    short = f'神學{n}{name}'
    slug = f'theology-parts-p{n:02d}'
    store = f'tparts-p{n:02d}'
    pfx = f'tp{n:02d}-'
    old_zh_blurb = one(r'本冊涵蓋' + V['rng'] + r'，[^。<"\'\\]*。')
    new_zh_blurb = f'本 App 是第{z}部「{name}」，其餘各部在其他 App。'
    old_en_blurb = one(r'this volume covers ' + V['rng_en'] + r', and [^.<"\'\\]*\.')
    new_en_blurb = f'this app is Part {e}, {name_en}, and the other Parts are in other apps.'
    first = ids[0]
    # (舊字串, 新字串, 預期次數；None=至少一次)
    return [
        (base_title_zh, tz, None),
        (V['t_sc'], tzs, 1),
        ] + ([
            ('"be": "321 Theology"', f'"be": "{ten}"', 1),
            (f"T('{tz}', '321 Theology')", f"T('{tz}', '{ten}')", 1),
            ('`321 Theology ${f.ch}', '`' + ten + ' ${f.ch}', 1),
            ('data-app-en="321 Theology"', f'data-app-en="{ten}"', 1),
        ] if V.get('v1') else [(V['t_en'], ten, 4)]) + [  # 美圖掛件 CFG.be、BOOK、fmtRef，加上共讀的 data-app-en
        (V['t_en_par'], ten, 'opt'),
        # 英文介面字典：部名標題原本只對應到「321 Theology」（第二冊）
        (f"'{tz}':'321 Theology',", f"'{tz}':'{ten}',", 'opt'),
        # 第二冊來源的預設語言是簡體（第一、三冊是繁體）；單部 App 一律預設繁體，使用者仍可用繁／简／EN 切換
        ("orig:1, lang:'zh-Hans', bg:1", "orig:1, lang:'zh-Hant', bg:1", 'opt'),
        (f'content="{V["short"]}"', f'content="{short}"', 'opt'),
        ] + ([] if V.get('v1') else [
        # 「…・四十六課，另開視窗」是「全書合集版」入口列，要保留
        (re.compile(re.escape(V['rng'] + '・四十六課') + r'(?!，另開視窗)'), f'第{z}部・{zk}課', 1),
        (V['rng'] + ' · 四十六課', f'第{z}部 · {zk}課', 3),
        ]) + [(o, nw.format(n=n, k=k, ek=ek, zk=zk, z=z), c) for o, nw, c in V['counters']] + [
        ('六部三十九課　·　完全離線可用　·　永久免費', f'{zk}課　·　完全離線可用　·　永久免費', 2),
        ('Six Parts, thirty-nine lessons · fully usable offline · free for ever',
         f'{EN_NUM[k]} lessons · fully usable offline · free for ever', 1),
        (old_zh_blurb, new_zh_blurb, 2),
        (old_en_blurb, new_en_blurb, 1),
        (f"const KEY = '{V['gid']}';", f"const KEY = '{store}';", 1),
        (f"const IDB_NAME = '{V['gid']}';", f"const IDB_NAME = '{store}';", 1),
        (f'localStorage.getItem("{V['gid']}")', f'localStorage.getItem("{store}")', 1),
        (cpar_old, f'cpar.js?v={version}', 1),
        (f"app: '{V['app']}', pfx: '{V['th']}'", f"app: '{slug}', pfx: '{pfx}'", 1),
        (f'data-pfx="{V['th']}"', f'data-pfx="{pfx}"', 1),
        (f'"slug": "{V['slug']}"', f'"slug": "{slug}"', 1),
        ((("S.last || 'L01'", f"S.last || '{first}'") if V.get('v1') else (one(r"IDX\.lessons\[0\]\.id : 'L\d+'"), f"IDX.lessons[0].id : '{first}'"))[0],
         (("S.last || 'L01'", f"S.last || '{first}'") if V.get('v1') else (None, f"IDX.lessons[0].id : '{first}'"))[1], 1),
        # 課程頁：原本「沒讀過任何一課時只展開第 7 部」，單部 App 要預設展開自己這一部
        (one(r"return l \? l\.part === p : p === \d+;"), "return l ? l.part === p : true;", 1),
        ('v1.4.0', 'v1.0.0', 1),
        (one(r'data/lessons 裡有 L\d+～L\d+ 共 \d+ 個檔案'), f'data/lessons 裡有 {ids[0]}～{ids[-1]} 共 {k} 個檔案', 1),
        (one(r'<meta name="theme-color" content="#[0-9A-Fa-f]+">'), f'<meta name="theme-color" content="{color}">', 1),
    ]


def apply_edits(text, edits):
    import os
    def count(old):
        return len(old.findall(text)) if hasattr(old, 'findall') else text.count(old)
    def bad(c, want):
        return (c == 0 and want != 'opt') or (want not in (None, 'opt') and c != want)
    if os.environ.get('EDITS_REPORT'):   # 除錯用：一次列出全部對不上的替換
        for old, new, want in edits:
            c = count(old)
            if bad(c, want):
                print(f'  ✘ 預期 {want}、實際 {c}：{(old.pattern if hasattr(old, "pattern") else old)[:70]!r}')
        sys.exit('（僅報告）')
    for old, new, want in edits:
        c = count(old)
        if bad(c, want):
            sys.exit(f'替換次數不符：{(old.pattern if hasattr(old, "pattern") else old)[:48]!r} 預期 {want}、實際 {c}（來源檔可能已更新，請先檢查）')
        text = old.sub(lambda m, new=new: new, text) if hasattr(old, 'sub') else text.replace(old, new)
    return text


# ───────────────────────── 圖示 ─────────────────────────
def hex2rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def font(size):
    for f in ('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',
              '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'):
        try:
            return ImageFont.truetype(f, size, index=0)
        except Exception:
            pass
    return ImageFont.load_default()


def make_icon(base_png, n, name, color, size=512):
    base = Image.open(base_png).convert('RGBA')
    bg = tuple(max(0, int(c * 0.62)) for c in hex2rgb(color))
    cv = Image.new('RGBA', (512, 512), bg + (255,))
    d = ImageDraw.Draw(cv)
    for y in range(512):  # 由上往下的柔和漸層
        t = y / 511
        c = tuple(int(bg[i] * (1 - .35 * t) + hex2rgb(color)[i] * .35 * t) for i in range(3))
        d.line([(0, y), (512, y)], fill=c + (255,))
    # 原圖四角是不透明的白底，先用圓角遮罩切掉，才不會在彩色底上露出白角
    S = 300
    logo = base.resize((S, S), Image.LANCZOS)
    mask = Image.new('L', (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([2, 2, S - 3, S - 3], radius=70, fill=255)
    logo.putalpha(mask)
    cv.alpha_composite(logo, ((512 - S) // 2, 40))
    d = ImageDraw.Draw(cv)
    gold = (240, 214, 140)
    label = f'第{ZH_NUM[n]}部'
    f1, f2 = font(46), font(58)
    w1 = d.textlength(label, font=f1)
    d.text(((512 - w1) / 2, 352), label, font=f1, fill=gold)
    w2 = d.textlength(name, font=f2)
    d.text(((512 - w2) / 2, 414), name, font=f2, fill=(255, 255, 255))
    out = cv.convert('RGBA')
    return out.resize((size, size), Image.LANCZOS) if size != 512 else out



# ───────────────────────── 部際導覽 ─────────────────────────
VOL_LINK = {
    1: dict(ic='📘', zh='第一冊全書合集版（L01–L39）', en='Volume 1, the whole book (L01–L39)', url='https://spch321-sudo.github.io/321theology/'),
    2: dict(ic='📗', zh='第二冊全書合集版（L40–L85）', en='Volume 2, the whole book (L40–L85)', url='https://spch321-sudo.github.io/321theology2/'),
    3: dict(ic='📙', zh='第三冊全書合集版（L86–L131）', en='Volume 3, the whole book (L86–L131)', url='https://spch321-sudo.github.io/321theology3/'),
}


def nav_data(n):
    nm = json.loads((ROOT / 'partnames.json').read_text(encoding='utf-8'))
    def ent(k):
        return {'n': k, 'zh': nm[str(k)]['zh'], 'en': nm[str(k)]['en'], 'zhNum': ZH_NUM[k], 'enNum': EN_NUM[k]}
    return {'prev': ent(n - 1) if n > 1 else None, 'next': ent(n + 1) if n < 20 else None, 'vol': VOL_LINK[vol_of(n)]}


# ───────────────────────── 自我評量 ─────────────────────────
def load_assess(n):
    """讀 assess/pNN.py 的題庫；回傳 {lesson_id:{zh:{quiz,hw},en:{...}}}，選項順序以固定種子重排（答案索引同步更新）。沒有題庫就回傳 None。"""
    f = ROOT / 'assess' / f'p{n:02d}.py'
    if not f.exists():
        return None
    spec = importlib.util.spec_from_file_location(f'assess_p{n:02d}', f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = {}
    for lid, b in m.D.items():
        out[lid] = {}
        for lg in ('zh', 'en'):
            quiz = []
            for i, q in enumerate(b[lg]['quiz']):
                perm = list(range(len(q['o'])))
                random.Random(f'{lid}|{lg}|{i}').shuffle(perm)
                quiz.append({'q': q['q'], 'o': [q['o'][k] for k in perm], 'a': perm.index(q['a']), 'e': q['e']})
            out[lid][lg] = {'quiz': quiz, 'hw': b[lg]['hw']}
    return out


# ───────────────────────── 主流程 ─────────────────────────
def write_xj(pdir, color, app_zh, app_en, version, back='index.html'):
    """我的小家：xj.html（宿主頁）＋xj.js（空中團契小家模組，原樣複製）"""
    tpl = (ROOT / 'xj' / 'xj.tpl.html').read_text(encoding='utf-8')
    cfg = json.dumps({'appZ': app_zh, 'appE': app_en, 'back': back}, ensure_ascii=False)
    scm = (ROOT / 'xj' / 'scm.json').read_text(encoding='utf-8').strip()
    html = (tpl.replace('/*__COLOR__*/', color).replace('/*__CFG__*/{}', cfg)
               .replace('/*__SCM__*/{}', scm).replace('/*__VER__*/', version))
    assert '/*__' not in html
    (pdir / 'xj.html').write_text(html, encoding='utf-8')
    shutil.copy2(ROOT / 'xj' / 'xj.js', pdir / 'xj.js')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, help='來源冊的資料夾（含 index.html 與共用 js、圖示）')
    ap.add_argument('--part', type=int, required=True)
    ap.add_argument('--site-base', default='/321theology-parts/')
    ap.add_argument('--out', default=str(ROOT))
    a = ap.parse_args()
    src, n, out = pathlib.Path(a.src), a.part, pathlib.Path(a.out)

    html = (src / 'index.html').read_text(encoding='utf-8')
    P = parse_volume(html)
    ids, core, lessons, enc = filter_part(P, n)
    lo, hi = TR.part_range(core['index']['lessons'], n)
    hint_rows = []
    for i in ids:  # 修正 ## 標記、加跨部提示（只動文字節點）
        lessons[i], cz = TR.transform_lesson(lessons[i], 'zh', n, lo, hi)
        enc['lessons'][i], ce = TR.transform_lesson(enc['lessons'][i], 'en', n, lo, hi)
        hint_rows += [(i, 'zh', a, b) for a, b in cz.hints] + [(i, 'en', a, b) for a, b in ce.hints]
    for i in ids:
        blob = json.dumps(lessons[i], ensure_ascii=False) + json.dumps(enc['lessons'][i], ensure_ascii=False)
        assert '<p>## ' not in blob, f'{i} 仍有 ## 標記'
    ASSESS = load_assess(n)
    meta_zh = core['index']['parts'][str(n)]
    meta_en = enc['partmeta'][str(n)]
    color = meta_zh['color']
    version = f'tparts-p{n:02d}-v1.0.0-{BUILD_TAG}'
    print(f'第{n}部「{meta_zh["name"]}」：{ids[0]}–{ids[-1]}（{len(ids)} 課），部色 {color}')

    # 1) 切段：殼層文字 與 資料區 分開，替換只套用在殼層
    (c0, c1), (l0, l1), (m0, m1), (e0, e1) = P.core_span, P.les_span, P.main_span, P.enc_span
    segs = [
        ('shell', html[:c0]), ('data', dump_for_script({**core, 'lessons': lessons} if P.single else {**core})),
        ('shell', html[c1:l0]), ('data', '' if P.single else dump_for_script({'lessons': lessons})),
        ('shell', html[l1:e0]), ('data', dump_for_script(enc)),
        ('shell', cut_spans(html, e1, len(html), P.enc_extra_spans)),
    ]
    shell_all = '\u0000'.join(t for k, t in segs if k == 'shell')
    V = VOLS[vol_of(n)]
    edits = shell_edits(n, ids, meta_zh, meta_en, version, color, V, shell_all)
    if ASSESS:
        miss = [i for i in ids if i not in ASSESS]
        assert not miss, f'題庫缺少 {miss}'
        js = (ROOT / 'assess' / 'assess.js').read_text(encoding='utf-8').replace(
            '/*__ASSESS_DATA__*/{}', dump_for_script(ASSESS))
        edits += [
            ('  // 相鄰課\n  const i = IDX.lessons.findIndex(x => x.id === L.id);',
             "  if (typeof assessHTML === 'function') h += assessHTML(L);\n  // 相鄰課\n  const i = IDX.lessons.findIndex(x => x.id === L.id);", 1),
            ('  spkRebind();                                    // 任何重繪之後，朗讀標示都要接回去',
             "  spkRebind();                                    // 任何重繪之後，朗讀標示都要接回去\n  if (typeof asPaint === 'function') asPaint();", 1),
            (f'<script src="cpar.js?v={version}">', '<script>\n' + js + '</script>\n' + f'<script src="cpar.js?v={version}">', 1),
        ]
    xjentry_js = (ROOT / 'xj' / 'xjentry.js').read_text(encoding='utf-8')
    nav_js = (ROOT / 'nav.js').read_text(encoding='utf-8').replace('/*__PARTNAV_DATA__*/{}', dump_for_script(nav_data(n)))
    edits += [
        ('    <button class="row" onclick="vLoci()">', "    ${typeof navRows === 'function' ? navRows() : ''}\n    <button class=\"row\" onclick=\"vLoci()\">", 1),
        (f'<script src="cpar.js?v={version}">', '<script>\n' + nav_js + '</script>\n' + '<script>\n' + xjentry_js + '</script>\n' + f'<script src="cpar.js?v={version}">', 1),
    ]
    shell_all = apply_edits(shell_all, edits)
    shell_parts = iter(shell_all.split('\u0000'))
    new_html = ''.join(next(shell_parts) if k == 'shell' else t for k, t in segs)

    # 2) 輸出
    pdir = out / f'p{n:02d}'
    if pdir.exists():
        shutil.rmtree(pdir)
    pdir.mkdir(parents=True)
    (pdir / 'index.html').write_text(new_html, encoding='utf-8')
    for f in SHARED_JS:
        shutil.copy2(src / f, pdir / f)
    (pdir / 'version.json').write_text(json.dumps({'v': version}), encoding='utf-8')
    write_xj(pdir, color, f'321學神神學｜{meta_zh["name"]}', f'321 Theology | {meta_en["name"]}', version)

    sw = (src / 'sw.js').read_text(encoding='utf-8')
    sw = apply_edits(sw, [
        (V['t_zh'], f'321學神神學｜{meta_zh["name"]}', 'opt'),
        (re.search(r"const CACHE_VERSION = '([^']+)'", sw).group(0), f"const CACHE_VERSION = '{version}'", 1),
        (f"const PFX = '{V['gid']}-';", f"const PFX = 'tparts-p{n:02d}-';", 1),
    ])
    sw = sw.replace("'./peerjs.min.js']", "'./peerjs.min.js', './xj.html', './xj.js']", 1)
    assert './xj.html' in sw, 'sw.js 預快取清單改不到'
    (pdir / 'sw.js').write_text(sw, encoding='utf-8')

    manifest = {
        'id': f'{a.site_base}p{n:02d}/',
        'name': f'321學神神學｜{meta_zh["name"]}',
        'short_name': f'神學{n}{meta_zh["name"]}',
        'description': f'第{ZH_NUM[n]}部：{meta_zh["name"]}——{meta_zh["sub"]}',
        'start_url': './index.html', 'scope': './', 'display': 'standalone',
        'background_color': color, 'theme_color': color, 'lang': 'zh-Hant',
        'icons': [
            {'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any maskable'},
            {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'},
        ],
    }
    (pdir / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')

    base_icon = src / 'icon-512.png'
    make_icon(base_icon, n, meta_zh['name'], color, 512).save(pdir / 'icon-512.png')
    make_icon(base_icon, n, meta_zh['name'], color, 192).save(pdir / 'icon-192.png')
    make_icon(base_icon, n, meta_zh['name'], color, 180).save(pdir / 'apple-touch-icon.png')
    make_icon(base_icon, n, meta_zh['name'], color, 64).save(pdir / 'favicon-64.png')

    # 3) 稽核用：把拆出來的資料也寫成 JSON
    ddir = out / 'data' / f'p{n:02d}'
    ddir.mkdir(parents=True, exist_ok=True)
    for name, obj in (('core', core), ('lessons', lessons), ('enc', enc)):
        (ddir / f'{name}.json').write_text(json.dumps(obj, ensure_ascii=False), encoding='utf-8')

    rd = out / 'reports'
    rd.mkdir(exist_ok=True)
    with open(rd / f'p{n:02d}-hints.md', 'w', encoding='utf-8') as f:
        f.write(f'# 第{n}部 跨部提示（建置時自動加入）\n\n共 {len(hint_rows)} 處（中英合計）。\n\n| 課 | 語言 | 原文 | 加上的提示 |\n|---|---|---|---|\n')
        for r in hint_rows:
            f.write(f'| {r[0]} | {r[1]} | {r[2]} | {r[3].strip()} |\n')
    print(f'跨部提示 {len(hint_rows)} 處（reports/p{n:02d}-hints.md）；自我評量：' + ('有' if ASSESS else '無'))
    mb = lambda p: round(p.stat().st_size / 1048576, 2)
    print(f'完成：{pdir}/index.html {mb(pdir / "index.html")} MB（來源 {round(len(html.encode()) / 1048576, 2)} MB）')
    print(f'版本 {version}；經文索引 {len(core["verses"])} 筆、字彙 {len(core["lexicon"])} 筆')


if __name__ == '__main__':
    main()
