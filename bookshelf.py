#!/usr/bin/env python3
"""
321theology-parts / bookshelf.py —— 產生 20 部的書架入口頁（repo 根目錄的 index.html）。
資料來自各部建置時寫出的 data/pNN/core.json（部名、副題、部色、課數、課次範圍），不手填。
用法：python3 bookshelf.py
"""
import json, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent
ZH = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四', '十五', '十六',
      '十七', '十八', '十九', '二十']
VOLS = [
    ('第一冊', '第一至六部', 'https://spch321-sudo.github.io/321theology/', range(1, 7)),
    ('第二冊', '第七至十二部', 'https://spch321-sudo.github.io/321theology2/', range(7, 13)),
    ('第三冊', '第十三至二十部', 'https://spch321-sudo.github.io/321theology3/', range(13, 21)),
]


def part_info(n):
    f = ROOT / 'data' / f'p{n:02d}' / 'core.json'
    if not f.exists():
        return None
    c = json.loads(f.read_text(encoding='utf-8'))
    m = c['index']['parts'][str(n)]
    ls = c['index']['lessons']
    return dict(n=n, name=m['name'], sub=m.get('sub', ''), color=m['color'], k=len(ls),
                lo=ls[0]['number'], hi=ls[-1]['number'])


def card(i):
    if not i:
        return ''
    e = html.escape
    rng = f'第{i["lo"]}–{i["hi"]}課' if i['lo'] != i['hi'] else f'第{i["lo"]}課'
    return (f'<a class="card" href="p{i["n"]:02d}/" style="--c:{e(i["color"])}">'
            f'<span class="no">第{ZH[i["n"]]}部</span><b>{e(i["name"])}</b>'
            f'<span class="sub">{e(i["sub"])}</span><span class="meta">{i["k"]} 課　·　{rng}</span></a>')


def main():
    infos = {n: part_info(n) for n in range(1, 21)}
    built = sum(1 for v in infos.values() if v)
    sections = ''
    for vol, rng, url, parts in VOLS:
        cards = ''.join(card(infos[n]) for n in parts)
        sections += (f'<section><h2>{vol}<small>{rng}</small></h2><div class="grid">{cards}</div>'
                     f'<p class="all"><a href="{url}">開啟{vol}全書合集版 →</a></p></section>')
    page = f'''<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>321學神神學｜二十部書架</title>
<meta name="description" content="321學神神學二十部，每一部都是一個獨立的 App，可以單獨安裝、單獨離線使用。">
<meta name="theme-color" content="#0F4A40">
<link rel="icon" href="p20/favicon-64.png">
<style>
:root{{--bg:#FAF7F0;--ink:#1F2A2A;--ink2:#5B6663;--card:#FFFFFF;--line:#E5DFD1;--accent:#0F4A40}}
@media (prefers-color-scheme:dark){{:root{{--bg:#14191A;--ink:#EEF1EE;--ink2:#A5B0AC;--card:#1D2425;--line:#2E3839;--accent:#7FC5B3}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:"Noto Serif TC","Songti TC","PingFang TC",serif;line-height:1.7}}
main{{max-width:880px;margin:0 auto;padding:28px 16px 56px}}
header h1{{margin:0 0 6px;font-size:1.7em;letter-spacing:.02em}}
header p{{margin:0 0 4px;color:var(--ink2)}}
section{{margin-top:30px}}
h2{{font-size:1.15em;margin:0 0 12px;border-bottom:1px solid var(--line);padding-bottom:6px}}
h2 small{{font-weight:400;color:var(--ink2);margin-left:10px;font-size:.8em}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}}
.card{{display:flex;flex-direction:column;gap:2px;padding:14px 14px 12px;background:var(--card);border:1px solid var(--line);border-left:6px solid var(--c);border-radius:12px;text-decoration:none;color:inherit}}
.card:hover,.card:focus-visible{{outline:2px solid var(--c);outline-offset:1px}}
.no{{font-size:.8em;color:var(--c);font-weight:700}}
.card b{{font-size:1.12em}}
.sub{{font-size:.86em;color:var(--ink2)}}
.meta{{font-size:.78em;color:var(--ink2);margin-top:4px}}
.all{{margin:10px 0 0;font-size:.9em}} .all a{{color:var(--accent)}}
.note{{margin-top:34px;padding:14px 16px;border:1px dashed var(--line);border-radius:12px;color:var(--ink2);font-size:.9em}}
.note b{{color:var(--ink)}}
footer{{margin-top:26px;color:var(--ink2);font-size:.85em;text-align:center}}
</style>
</head>
<body>
<main>
<header>
<h1>321學神神學</h1>
<p>二十部，每一部都是一個獨立的 App。選一部開始，也可以只把這一部安裝到手機。</p>
<p>共二十部，目前開放 {built} 部。</p>
</header>
{sections}
<div class="note"><b>怎麼選？</b>每一部的進度、筆記、畫線與自我評量，都只存在那一部自己的 App 裡，彼此不會混在一起；
想要整冊一起讀，請用各冊的「全書合集版」。要安裝到手機，請先點進某一部，再用瀏覽器的「加入主畫面」。</div>
<footer>國度321空中團契</footer>
</main>
</body>
</html>
'''
    (ROOT / 'index.html').write_text(page, encoding='utf-8')
    print(f'書架頁：已上架 {built} 部 → index.html')


if __name__ == '__main__':
    main()
