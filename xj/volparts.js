/* 321學神神學｜三冊合集版的「各部單獨版」入口（volparts）：在「工具」頁最上方放一張卡片，
   列出本冊各部的連結（../321theology-parts/pNN/）與書架頁。只在畫面上補卡片，不動 App 本身。 */
(function () {
  if (window.__vpEntry) return; window.__vpEntry = 1;
  var PARTS = /*__PARTS__*/[];
  var BASE = '../321theology-parts/';
  var T = {
    'zh-Hant': ['各部單獨版', '本冊每一部都有獨立的 App：專心讀一部，進度各自記錄', '書架（全部二十部）'],
    'zh-Hans': ['各部单独版', '本册每一部都有独立的 App：专心读一部，进度各自记录', '书架（全部二十部）'],
    'en': ['Single-Part Apps', 'Each part of this volume also has its own app, with its own progress', 'Bookshelf (all 20 parts)']
  };
  function lg() {
    var v = '';
    try { if (typeof lang === 'function') v = lang(); } catch (e) { }
    if (!v) v = document.documentElement.lang || '';
    if (/^en/i.test(v)) return 'en';
    if (/hans|cn|sg/i.test(v)) return 'zh-Hans';
    return 'zh-Hant';
  }
  var ZN = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四', '十五', '十六', '十七', '十八', '十九', '二十'];
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function card() {
    var l = lg(), t = T[l];
    var d = document.createElement('div');
    d.id = 'vpEntry';
    d.setAttribute('style', 'margin:14px 0;padding:14px 16px;background:var(--card,#fff);border:1px solid var(--line,#E4DFD4);border-left:6px solid var(--accent,#8A6A1F);border-radius:16px');
    var h = '<div style="display:flex;align-items:center;gap:12px"><span style="font-size:1.8em;line-height:1">📚</span><span style="flex:1;min-width:0"><b style="display:block;font-size:.9em">' + t[0] + '</b><span style="display:block;font-size:.62em;line-height:1.6;color:var(--ink3,#79828F)">' + t[1] + '</span></span></div><div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:10px">';
    for (var i = 0; i < PARTS.length; i++) {
      var p = PARTS[i], nm = l === 'en' ? p.en : (l === 'zh-Hans' ? (p.zhs || p.zh) : p.zh);
      var lab = l === 'en' ? 'Part ' + p.n + ' · ' + nm : '第' + ZN[p.n] + '部 ' + nm;
      h += '<a href="' + BASE + 'p' + ('0' + p.n).slice(-2) + '/" style="font-size:.62em;padding:6px 12px;border:1px solid var(--line,#E4DFD4);border-radius:999px;text-decoration:none;color:inherit">' + esc(lab) + '</a>';
    }
    h += '<a href="' + BASE + '" style="font-size:.62em;padding:6px 12px;border-radius:999px;text-decoration:none;background:var(--accent,#8A6A1F);color:#fff">' + t[2] + ' ›</a></div>';
    d.innerHTML = h; return d;
  }
  var busy = false;
  function put() {
    if (busy) return; busy = true;
    try {
      var v = document.getElementById('view'), tb = document.querySelector('#tabs button.on'), bk = document.getElementById('back');
      if (!v || !tb) return;
      var old = document.getElementById('vpEntry');
      var inLesson = bk && !bk.classList.contains('hide');
      if (tb.getAttribute('data-tab') !== 'tools' || inLesson) { if (old && old.parentNode) old.parentNode.removeChild(old); return; }
      if (old && v.contains(old) && old.getAttribute('data-l') === lg()) return;
      if (old && old.parentNode) old.parentNode.removeChild(old);
      var c = card(); c.setAttribute('data-l', lg());
      var xe = document.getElementById('xjEntry');
      if (xe && xe.parentNode === v) v.insertBefore(c, xe.nextSibling); else v.insertBefore(c, v.firstChild);
    } catch (e) { } finally { busy = false; }
  }
  function start() {
    var v = document.getElementById('view'); if (!v) return setTimeout(start, 300);
    var t = null, sched = function () { clearTimeout(t); t = setTimeout(put, 160); };
    new MutationObserver(sched).observe(v, { childList: true });
    var tabs = document.getElementById('tabs');
    if (tabs) new MutationObserver(sched).observe(tabs, { attributes: true, subtree: true, attributeFilter: ['class'] });
    var bk = document.getElementById('back');
    if (bk) new MutationObserver(sched).observe(bk, { attributes: true, attributeFilter: ['class'] });
    put();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
