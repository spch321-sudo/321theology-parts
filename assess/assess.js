var AS_CN=['','一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四','十五','十六','十七','十八','十九','二十'];
var AS_EN=['','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve','Thirteen','Fourteen','Fifteen','Sixteen','Seventeen','Eighteen','Nineteen','Twenty'];
/* ===== 自我評量（作業＋測驗＋分享給小家與助教）=====
   資料 ASSESS 由 build.py 依部帶入（題目順序已用固定種子重排）。
   存放：S.assess = { meta:{cls,name}, lessons:{ L125:{ans:[],quiz:{score,total,date,tries},hw:{see,prob,act},hwDone,hwDate} } }
   不上雲：作業與測驗只存在這支手機；按「分享」才用手機的分享功能送到小家群組與助教。 */
const ASSESS = /*__ASSESS_DATA__*/{};
let AS_TMR = null;
function asEn(){ return lang() === 'en'; }
function asT(z, e){ return asEn() ? e : z; }
function asBank(id){ const b = ASSESS[id]; return b ? (asEn() ? b.en : b.zh) : null; }
function asRoot(){ S.assess = S.assess || {}; S.assess.meta = S.assess.meta || { cls:'', name:'' }; S.assess.lessons = S.assess.lessons || {}; return S.assess; }
function asSt(id){ const r = asRoot(); return r.lessons[id] = r.lessons[id] || { ans:[], quiz:null, hw:{ see:'', prob:'', act:'' }, hwDone:false, hwDate:'' }; }
function asLen(s){ return String(s || '').replace(/\s+/g, '').length; }
function asMin(){ return asEn() ? 40 : 20; }
function asToday(){ const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
function asFlush(){            // 把畫面上正在輸入的欄位先存進 state
  const root = $('#assess'); if (!root) return;
  const id = root.getAttribute('data-id'), st = asSt(id), m = asRoot().meta;
  const v = k => { const e = root.querySelector('[data-f="' + k + '"]'); return e ? e.value : null; };
  ['see', 'prob', 'act'].forEach(k => { const x = v(k); if (x !== null) st.hw[k] = x; });
  const c = v('cls'), n = v('name'); if (c !== null) m.cls = c; if (n !== null) m.name = n;
}
function asInput(){ clearTimeout(AS_TMR); AS_TMR = setTimeout(() => { asFlush(); save(); asCounters(); }, 350); }
function asCounters(){
  const root = $('#assess'); if (!root) return;
  const mn = asMin();
  root.querySelectorAll('[data-cnt]').forEach(el => {
    const t = root.querySelector('[data-f="' + el.getAttribute('data-cnt') + '"]'); if (!t) return;
    const n = asLen(t.value); el.textContent = n + ' / ' + mn + (n >= mn ? ' ✓' : '');
  });
}
function asPick(i, j){
  asFlush(); const id = $('#assess').getAttribute('data-id'), st = asSt(id);
  if (st.quiz) return;                      // 交卷後不可再改，要改請按「重做」
  st.ans[i] = j; save(); asRefresh();
}
function asSubmitQuiz(){
  asFlush(); const id = $('#assess').getAttribute('data-id'), st = asSt(id), b = asBank(id);
  if (b.quiz.some((_, i) => st.ans[i] === undefined || st.ans[i] === null)){ toast(asT('還有題目沒作答', 'Some questions are unanswered')); return; }
  const score = b.quiz.reduce((s, q, i) => s + (st.ans[i] === q.a ? 1 : 0), 0);
  st.quiz = { score:score, total:b.quiz.length, date:asToday(), tries:((st.quiz && st.quiz.tries) || (st.tries || 0)) + 1 };
  st.tries = st.quiz.tries; save(); asRefresh();
  toast(asT('已交卷：' + score + ' / ' + b.quiz.length, 'Submitted: ' + score + ' / ' + b.quiz.length));
}
function asRetry(){
  asFlush(); const id = $('#assess').getAttribute('data-id'), st = asSt(id);
  st.ans = []; st.quiz = null; save(); asRefresh();
}
function asSubmitHw(){
  asFlush(); const id = $('#assess').getAttribute('data-id'), st = asSt(id), mn = asMin();
  if (['see', 'prob', 'act'].some(k => asLen(st.hw[k]) < mn)){
    save(); toast(asT('每段至少 ' + mn + ' 字，已先存成草稿', 'At least ' + mn + ' characters in each part; saved as a draft')); asCounters(); return;
  }
  st.hwDone = true; st.hwDate = asToday(); save(); asRefresh(); toast(asT('作業已完成，感謝主', 'Assignment completed. Thanks be to God'));
}
function asReopenHw(){ asFlush(); const id = $('#assess').getAttribute('data-id'), st = asSt(id); st.hwDone = false; save(); asRefresh(); }
function asReport(id){
  const L = CACHE[id] ? enLesson(CACHE[id]) : null, st = asSt(id), m = asRoot().meta, b = asBank(id);
  const partNo = L ? L.part : 0;
  const head = asEn()
    ? '[321 Theology | Part ' + AS_EN[partNo] + ' ' + (ENC.parts[partNo] || '') + ' | Self-assessment]'
    : '【321學神神學｜第' + AS_CN[partNo] + '部 ' + (L ? L.partName : '') + '｜自我評量】';
  const lines = [head];
  lines.push(asEn() ? ('Class: ' + (m.cls || '-') + '   Name: ' + (m.name || '-'))
                    : ('班級：' + (m.cls || '－') + '　姓名：' + (m.name || '－')));
  lines.push(asEn() ? ('Lesson ' + L.number + ': ' + L.title + ' (' + asToday() + ')')
                    : ('第' + L.number + '課　' + L.title + '（' + asToday() + '）'));
  lines.push(asEn() ? ('Quiz: ' + st.quiz.score + ' / ' + st.quiz.total + (st.quiz.tries > 1 ? ' (attempt ' + st.quiz.tries + ')' : ''))
                    : ('測驗：' + st.quiz.score + '／' + st.quiz.total + (st.quiz.tries > 1 ? '（第 ' + st.quiz.tries + ' 次作答）' : '')));
  lines.push('');
  lines.push(asEn() ? 'Assignment' : '作業');
  lines.push((asEn() ? 'What I saw: ' : '我的看見：') + '\n' + st.hw.see.trim());
  lines.push((asEn() ? 'My question: ' : '我的問題：') + '\n' + st.hw.prob.trim());
  lines.push((asEn() ? 'My action: ' : '我的行動：') + '\n' + st.hw.act.trim());
  return lines.join('\n');
}
async function asShare(){
  asFlush(); const id = $('#assess').getAttribute('data-id'), st = asSt(id);
  if (!st.quiz || !st.hwDone){ toast(asT('請先交卷並完成作業', 'Submit the quiz and complete the assignment first')); return; }
  if (!asRoot().meta.cls.trim()){ toast(asT('請先填班級名稱', 'Please enter your class name first')); const e = $('#assess [data-f="cls"]'); if (e) e.focus(); return; }
  save();
  const text = asReport(id);
  if (navigator.share){ try { await navigator.share({ text:text }); st.sharedAt = asToday(); save(); asRefresh(); return; } catch(e){ if (e && e.name === 'AbortError') return; } }
  try { await navigator.clipboard.writeText(text); st.sharedAt = asToday(); save(); asRefresh();
        toast(asT('已複製，請貼到同班小家群組，並傳給助教', 'Copied. Paste it into your class group and send it to your assistant')); return; } catch(e){}
  prompt(asT('請複製下面的內容，貼到小家群組與助教', 'Copy this text and paste it into your group and to your assistant'), text);
}
function asInner(id){
  const b = asBank(id); if (!b) return '';
  const st = asSt(id), m = asRoot().meta, done = !!st.quiz, mn = asMin();
  let h = `<p class="eyebrow">${esc(asT('自我評量 · 作業與測驗', 'Self-assessment · assignment and quiz'))}</p>
    <p class="muted" style="margin:0 0 12px">${esc(asT('評量是一面鏡子，不是一把尺。焦點在耶穌，不在分數。資料只存在這支手機，按「分享」才會送出。', 'An assessment is a mirror, not a ruler. The focus is Jesus, not the score. Everything stays on this phone until you tap Share.'))}</p>
    <div class="btnrow" style="margin:0 0 14px;gap:8px;flex-wrap:wrap">
      <input data-f="cls" style="flex:1 1 150px;min-width:0;padding:10px;border:1px solid var(--line,#ccc);border-radius:10px;font:inherit" placeholder="${esc(asT('班級名稱', 'Class name'))}" value="${esc(m.cls)}" oninput="asInput()">
      <input data-f="name" style="flex:1 1 120px;min-width:0;padding:10px;border:1px solid var(--line,#ccc);border-radius:10px;font:inherit" placeholder="${esc(asT('姓名', 'Your name'))}" value="${esc(m.name)}" oninput="asInput()"></div>`;
  h += `<p class="eyebrow" style="margin-top:6px">${esc(asT('一、測驗', '1. Quiz'))}${done ? ' · ' + st.quiz.score + ' / ' + st.quiz.total : ''}</p>`;
  b.quiz.forEach((q, i) => {
    h += `<p style="margin:12px 0 6px;font-weight:600;line-height:1.6">${i + 1}. ${esc(q.q)}</p>`;
    q.o.forEach((o, j) => {
      const sel = st.ans[i] === j;
      let mark = '', bg = sel ? 'background:rgba(0,0,0,.06);' : '';
      if (done){ if (j === q.a){ mark = ' ✓'; bg = 'background:rgba(40,140,70,.14);'; } else if (sel){ mark = ' ✗'; bg = 'background:rgba(190,60,50,.12);'; } }
      h += `<label style="display:flex;gap:8px;align-items:flex-start;padding:9px 10px;margin:4px 0;border:1px solid var(--line,#d8d8d8);border-radius:10px;line-height:1.55;${bg}">
        <input type="radio" name="aq${i}" ${sel ? 'checked' : ''} ${done ? 'disabled' : ''} onchange="asPick(${i},${j})" style="margin-top:4px"><span>${esc(o)}${mark}</span></label>`;
    });
    if (done) h += `<p class="muted" style="margin:4px 0 0;line-height:1.7">${esc(q.e)}</p>`;
  });
  h += `<div class="btnrow" style="margin:12px 0 4px">${done
    ? `<button class="btn" onclick="asRetry()">${esc(asT('重做測驗', 'Retake the quiz'))}</button>`
    : `<button class="btn pri" onclick="asSubmitQuiz()">${esc(asT('交卷', 'Submit quiz'))}</button>`}</div>`;
  h += `<p class="eyebrow" style="margin-top:16px">${esc(asT('二、作業：看見、問題、行動', '2. Assignment: see, question, act'))}${st.hwDone ? ' · ' + esc(asT('已完成 ', 'Done ') + st.hwDate) : ''}</p>
    <p class="muted" style="margin:0 0 6px">${esc(asT('重在真實，不在漂亮。每段至少 ' + mn + ' 字。', 'Be honest rather than polished. At least ' + mn + ' characters in each part.'))}</p>`;
  [['see', asT('我的看見', 'What I saw')], ['prob', asT('我的問題', 'My question')], ['act', asT('我的行動', 'My action')]].forEach(x => {
    h += `<label style="display:block;margin:10px 0 4px;font-weight:600">${esc(x[1])} <span class="muted" data-cnt="${x[0]}" style="font-weight:400"></span></label>
      <p class="muted" style="margin:0 0 4px;line-height:1.6">${esc(b.hw[x[0]])}</p>
      <textarea data-f="${x[0]}" rows="3" style="width:100%;box-sizing:border-box" ${st.hwDone ? 'readonly' : ''} oninput="asInput()">${esc(st.hw[x[0]])}</textarea>`;
  });
  h += `<div class="btnrow" style="margin:12px 0 4px">${st.hwDone
    ? `<button class="btn" onclick="asReopenHw()">${esc(asT('修改作業', 'Edit assignment'))}</button>`
    : `<button class="btn pri" onclick="asSubmitHw()">${esc(asT('完成作業', 'Complete assignment'))}</button>`}</div>`;
  const ready = done && st.hwDone;
  h += `<p class="eyebrow" style="margin-top:16px">${esc(asT('三、分享給小家與助教', '3. Share with your group and assistant'))}${st.sharedAt ? ' · ' + esc(asT('已分享 ', 'Shared ') + st.sharedAt) : ''}</p>
    <p class="muted" style="margin:0 0 8px;line-height:1.7">${esc(asT('報告開頭會帶出班級與姓名、測驗分數與作業。按下後選 LINE 或 WhatsApp，貼到同班小家群組，並傳給助教。', 'The report starts with your class, name, quiz score and assignment. Tap, choose LINE or WhatsApp, send it to your class group, and to your assistant.'))}</p>
    <div class="btnrow" style="margin:0"><button class="btn pri" ${ready ? '' : 'style="opacity:.55"'} onclick="asShare()">${esc(asT('分享給小家與助教', 'Share with group and assistant'))}</button></div>
    ${ready ? '' : `<p class="muted" style="margin:6px 0 0">${esc(asT('需先交卷並完成作業。', 'Submit the quiz and complete the assignment first.'))}</p>`}`;
  return h;
}
function assessHTML(L){
  if (!ASSESS[L.id]) return '';
  return `<div class="card" id="assess" data-id="${L.id}">${asInner(L.id)}</div>`;
}
function asRefresh(){
  const root = $('#assess'); if (!root) return;
  const id = root.getAttribute('data-id');
  root.innerHTML = asInner(id); asPaint();
}
function asPaint(){
  asCounters();
  try { if (typeof paintLang === 'function') paintLang($('#assess')); } catch(e){}
}
