#!/usr/bin/env python3
"""
321theology-parts / add_volparts.py —— 三冊全書合集版第二批更新（接在 add_xj_volumes.py 之後）：
  1. 換成新版 xjentry.js（讀完一課＝任何一步被點亮，自動記入小家「今天完成」）
  2. 加入 volparts.js：「工具」頁的「各部單獨版」卡片（連到 ../321theology-parts/pNN/ 與書架）
  3. 重寫 xj.html（新增 didToday 掛鉤）；版本加尾碼 -vp1230（sw.js、version.json、index.html 全部出現處）
可重複執行。用法：python3 add_volparts.py /home/claude/321theology 321theology 第一冊 1 6
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
ROOT = pathlib.Path(__file__).resolve().parent
TAIL = '-vq1230'


def main():
    vdir = pathlib.Path(sys.argv[1]); vol_zh = sys.argv[3]; lo, hi = int(sys.argv[4]), int(sys.argv[5])
    vol_en = {'第一冊': 'Volume 1', '第二冊': 'Volume 2', '第三冊': 'Volume 3'}[vol_zh]
    idx = (vdir / 'index.html').read_text(encoding='utf-8')
    sw = (vdir / 'sw.js').read_text(encoding='utf-8')
    man = json.loads((vdir / 'manifest.json').read_text(encoding='utf-8'))
    old = re.search(r"const CACHE_VERSION = '([^']+)'", sw).group(1)
    if old.endswith(TAIL):
        print('已經加過，略過'); return
    new = old + TAIL
    names = json.loads((ROOT / 'partnames.json').read_text(encoding='utf-8'))
    scm = json.loads((ROOT / 'xj' / 'scm.json').read_text(encoding='utf-8'))['m']
    tbl = dict(zip(scm[0], scm[1]))
    parts = [{'n': n, 'zh': names[str(n)]['zh'], 'zhs': ''.join(tbl.get(c, c) for c in names[str(n)]['zh']),
              'en': names[str(n)]['en']} for n in range(lo, hi + 1)]
    vp = (ROOT / 'xj' / 'volparts.js').read_text(encoding='utf-8').replace('/*__PARTS__*/[]', json.dumps(parts, ensure_ascii=False), 1)
    assert '/*__PARTS__*/' not in vp
    ent = (ROOT / 'xj' / 'xjentry.js').read_text(encoding='utf-8')
    # 換掉舊的入口卡腳本
    m = re.search(r'<script>\n/\* 321學神神學｜「我的小家」入口卡.*?</script>\n', idx, re.S)
    assert m, '找不到舊的 xjentry 區塊'
    idx = idx[:m.start()] + '<script>\n' + ent + '</script>\n<script>\n' + vp + '</script>\n' + idx[m.end():]
    assert idx.count(old) >= 1
    idx = idx.replace(old, new)
    (vdir / 'index.html').write_text(idx, encoding='utf-8')
    assert sw.count(old) >= 1
    (vdir / 'sw.js').write_text(sw.replace(old, new), encoding='utf-8')
    (vdir / 'version.json').write_text(json.dumps({'v': new}), encoding='utf-8')
    # xj.html 就地修改（別的工作階段可能已在裡面加了東西，不整份重寫）
    xh = (vdir / 'xj.html').read_text(encoding='utf-8')
    tpl = (ROOT / 'xj' / 'xj.tpl.html').read_text(encoding='utf-8')
    line = re.search(r"    goRead: leave,\n(    didToday: .*\n)", tpl).group(1)
    if 'didToday' not in xh:
        assert xh.count('    goRead: leave\n') == 1
        xh = xh.replace('    goRead: leave\n', '    goRead: leave,\n' + line, 1)
        (vdir / 'xj.html').write_text(xh, encoding='utf-8')
    rd = (vdir / 'README.md').read_text(encoding='utf-8')
    head, sep, rest = rd.partition('\n\n')
    note = (f'> **{new}**：① 讀完一課（點亮任何一步）自動記入「我的小家」的「今天完成」，打開小家頁就會送出；'
            '② 「工具」頁新增「各部單獨版」卡片，列出本冊各部的獨立 App 連結與書架頁。')
    (vdir / 'README.md').write_text(head + sep + note + '\n\n' + rest, encoding='utf-8')
    print(f'{vdir.name}：版本 {old} → {new}')


if __name__ == "__main__":
    main()
