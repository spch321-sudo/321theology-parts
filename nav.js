/* ===== 部際導覽（工具頁）：回書架、上一部、下一部、本冊全書合集版 =====
   PARTNAV 由 build.py 依部帶入；網址一律相對於本部資料夾（../pNN/），不寫死網域。 */
const PARTNAV = /*__PARTNAV_DATA__*/{};
function navGo(href){ location.href = href; }
function navVol(){ window.open(PARTNAV.vol.url, '_blank'); }
function navRows(){
  const en = lang() === 'en', N = PARTNAV;
  const nm = x => en ? x.en : x.zh;
  const row = (ic, t, s, on) => `<button class="row" onclick="${on}"><span class="ric">${ic}</span><span><b>${esc(t)}</b><small>${esc(s)}</small></span></button>`;
  let h = row('🏠', en ? 'Bookshelf: all twenty Parts' : '回書架：二十部', en ? 'Open another Part. Each Part is a separate app' : '換一部來讀；每一部都是獨立的 App', "navGo('../')");
  if (N.prev) h += row('◀', (en ? 'Previous: Part ' + N.prev.enNum : '上一部：第' + N.prev.zhNum + '部') + ' ' + nm(N.prev), en ? 'Opens the app of the previous Part' : '開啟上一部的 App', `navGo('../p${String(N.prev.n).padStart(2, '0')}/')`);
  if (N.next) h += row('▶', (en ? 'Next: Part ' + N.next.enNum : '下一部：第' + N.next.zhNum + '部') + ' ' + nm(N.next), en ? 'Opens the app of the next Part' : '開啟下一部的 App', `navGo('../p${String(N.next.n).padStart(2, '0')}/')`);
  h += row(N.vol.ic, en ? N.vol.en : N.vol.zh, en ? 'Whole volume in one app, opens in a new window' : '整冊在同一個 App，另開視窗', 'navVol()');
  return h;
}
