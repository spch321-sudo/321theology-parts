/* 321學神神學｜「我的小家」入口卡（xjentry）：在「工具」頁最上方、「今日」頁最下方各放一張卡片，
   點進去開同資料夾的 xj.html（空中團契小家：建立／加入、聊天室、今天完成、關懷名單）。
   只在畫面上補一張卡片，不動 App 本身的任何行為。 */
(function () {
  if (window.__xjEntry) return; window.__xjEntry = 1;
  var T = {
    'zh-Hant': ['我的小家', '建立或加入小家：聊天室、彼此代禱、一起學習', '進入'],
    'zh-Hans': ['我的小家', '建立或加入小家：聊天室、彼此代祷、一起学习', '进入'],
    'en': ['My Small Group', 'Create or join a group: chat, pray for one another, learn together', 'Open']
  };
  function lg() {
    var v = '';
    try { if (typeof lang === 'function') v = lang(); } catch (e) { }
    if (!v) v = document.documentElement.lang || '';
    if (/^en/i.test(v)) return 'en';
    if (/hans|cn|sg/i.test(v)) return 'zh-Hans';
    return 'zh-Hant';
  }
  function card() {
    var l = lg(), t = T[l];
    var a = document.createElement('a');
    a.id = 'xjEntry'; a.href = 'xj.html?l=' + l;
    a.setAttribute('style', 'display:flex;align-items:center;gap:14px;margin:14px 0;padding:14px 16px;background:var(--card,#fff);border:1px solid var(--line,#E4DFD4);border-left:6px solid var(--accent,#8A6A1F);border-radius:16px;text-decoration:none;color:inherit');
    a.innerHTML = '<span style="font-size:2em;line-height:1">🏡</span>' +
      '<span style="flex:1;min-width:0"><b style="display:block;font-size:.9em">' + t[0] + '</b>' +
      '<span style="display:block;font-size:.62em;line-height:1.6;color:var(--ink3,#79828F)">' + t[1] + '</span></span>' +
      '<span style="font-size:.62em;color:var(--ink3,#79828F)">' + t[2] + ' ›</span>';
    return a;
  }
  var busy = false;
  function put() {
    if (busy) return; busy = true;
    try {
      var v = document.getElementById('view'), tb = document.querySelector('#tabs button.on'), bk = document.getElementById('back');
      if (!v || !tb) return;
      var old = document.getElementById('xjEntry');
      var tab = tb.getAttribute('data-tab');
      var inLesson = bk && !bk.classList.contains('hide');
      if ((tab !== 'tools' && tab !== 'today') || inLesson) { if (old && old.parentNode) old.parentNode.removeChild(old); return; }
      if (old && v.contains(old) && old.getAttribute('data-tab') === tab && old.getAttribute('data-l') === lg()) return;
      if (old && old.parentNode) old.parentNode.removeChild(old);
      var c = card(); c.setAttribute('data-tab', tab); c.setAttribute('data-l', lg());
      if (tab === 'tools') v.insertBefore(c, v.firstChild); else v.appendChild(c);
    } catch (e) { } finally { busy = false; }
  }
  /* 讀完一課自動記入小家：任何一步被點亮（新增）就記下今天有學習，
     小家頁（xj.html）打開時會把它送進「今天完成」名單。 */
  function ymd() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function nSteps(id) { try { return prog(id).steps.length; } catch (e) { return -1; } }
  function hook() {
    try {
      var ts = window.toggleStep;
      if (typeof ts !== 'function' || ts.__xj) return;
      var w = function (id) {
        var b = nSteps(id), r = ts.apply(this, arguments), a = nSteps(id);
        if (a > b && b >= 0) { try { localStorage.setItem('tp_lastdone', ymd()); } catch (e) { } }
        return r;
      };
      w.__xj = 1; window.toggleStep = w;
    } catch (e) { }
  }
  function start() {
    hook();
    var v = document.getElementById('view'); if (!v) return setTimeout(start, 300);
    var t = null;
    new MutationObserver(function () { clearTimeout(t); t = setTimeout(put, 120); }).observe(v, { childList: true });
    var tabs = document.getElementById('tabs');
    if (tabs) new MutationObserver(function () { clearTimeout(t); t = setTimeout(put, 120); }).observe(tabs, { attributes: true, subtree: true, attributeFilter: ['class'] });
    var bk = document.getElementById('back');
    if (bk) new MutationObserver(function () { clearTimeout(t); t = setTimeout(put, 120); }).observe(bk, { attributes: true, attributeFilter: ['class'] });
    put();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
