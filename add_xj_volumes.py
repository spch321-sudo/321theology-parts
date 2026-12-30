#!/usr/bin/env python3
"""
321theology-parts / add_xj_volumes.py —— 把「我的小家」加進三冊全書合集版（321theology／2／3 三個 repo）。
做的事：
  1. index.html：在 cpar.js 之前放入口卡腳本（xjentry.js）
  2. 新增 xj.html、xj.js
  3. sw.js 預快取清單加 xj.html、xj.js；版本字串加尾碼（sw.js、version.json、index.html 內所有出現處）
可重複執行：已經加過就不再動。
用法：python3 add_xj_volumes.py /home/claude/321theology 321theology 第一冊
"""
import json, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
ROOT = pathlib.Path(__file__).resolve().parent
TAIL = '-xj1205'


def write_xj(vdir, color, app_zh, app_en, version):
    tpl = (ROOT / 'xj' / 'xj.tpl.html').read_text(encoding='utf-8')
    cfg = json.dumps({'appZ': app_zh, 'appE': app_en, 'back': 'index.html'}, ensure_ascii=False)
    scm = (ROOT / 'xj' / 'scm.json').read_text(encoding='utf-8').strip()
    html = (tpl.replace('/*__COLOR__*/', color).replace('/*__CFG__*/{}', cfg)
               .replace('/*__SCM__*/{}', scm).replace('/*__VER__*/', version))
    assert '/*__' not in html
    (vdir / 'xj.html').write_text(html, encoding='utf-8')
    shutil.copy2(ROOT / 'xj' / 'xj.js', vdir / 'xj.js')


def main():
    vdir = pathlib.Path(sys.argv[1]); gid = sys.argv[2]; vol_zh = sys.argv[3]
    vol_en = {'第一冊': 'Volume 1', '第二冊': 'Volume 2', '第三冊': 'Volume 3'}[vol_zh]
    idx = (vdir / 'index.html').read_text(encoding='utf-8')
    sw = (vdir / 'sw.js').read_text(encoding='utf-8')
    man = json.loads((vdir / 'manifest.json').read_text(encoding='utf-8'))
    old = re.search(r"const CACHE_VERSION = '([^']+)'", sw).group(1)
    if old.endswith(TAIL):
        print('已經加過，略過'); return
    new = old + TAIL
    assert idx.count(old) >= 1
    entry = '<script>\n' + (ROOT / 'xj' / 'xjentry.js').read_text(encoding='utf-8') + '</script>\n'
    tag = f'<script src="cpar.js?v={old}">'
    assert idx.count(tag) == 1
    idx = idx.replace(tag, entry + tag, 1).replace(old, new)
    (vdir / 'index.html').write_text(idx, encoding='utf-8')
    assert sw.count("'./peerjs.min.js']") == 1
    sw = sw.replace("'./peerjs.min.js']", "'./peerjs.min.js', './xj.html', './xj.js']", 1).replace(old, new)
    (vdir / 'sw.js').write_text(sw, encoding='utf-8')
    (vdir / 'version.json').write_text(json.dumps({'v': new}), encoding='utf-8')
    write_xj(vdir, man['theme_color'], f'321學神神學｜{vol_zh}', f'321 Theology | {vol_en}', new)
    print(f'{vdir.name}：版本 {old} → {new}')


if __name__ == "__main__":
    main()
