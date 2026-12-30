#!/usr/bin/env python3
"""
321theology-parts / transform.py —— 拆部時對「課文資料」做的兩項最小修正（其餘一字不動）：
  1. 修掉來源裡未轉換的 Markdown 標題記號「<p>## 第N課｜…</p>」→「<p><strong>第N課｜…</strong></p>」
  2. 跨部提示：課文提到本部以外的課（「第一百一十二課」「L83」「Lesson 83」），在其後加上「（見第X部）」
     （英文 " (see Part Fifteen)"）。只改文字節點，不動標籤與 data-ref。
build.py 與 verify.py 共用本檔，確保「驗證時的預期」與「建置時的實作」是同一份。
"""
import json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
PM = json.loads((ROOT / 'partmap.json').read_text(encoding='utf-8'))
LESSON_PART = {int(k): v for k, v in PM['lesson_part'].items()}
ZH_NUM = ['', '一', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二', '十三', '十四',
          '十五', '十六', '十七', '十八', '十九', '二十']
EN_NUM = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve',
          'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty']
CN_DIG = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}

MARK_RE = re.compile(r'<p>## ((?:(?!</p>).)*)</p>')
TAG_SPLIT = re.compile(r'(<[^>]*>)')
ZH_LESSON = re.compile(r'第([一二三四五六七八九十百]+)課(?!（見第)')
ZH_L = re.compile(r'(?<![A-Za-z0-9])L(\d{1,3})(?!\d)(?!（見第)')
EN_L = re.compile(r'(?<![A-Za-z0-9])L(\d{1,3})(?!\d)(?! \(see Part)')
EN_LESSON = re.compile(r'\bLesson (\d{1,3})(?!\d)(?! \(see Part)')
OWN = ('這一部', '本部')


def zh_to_int(t):
    if '百' in t:
        h, r = t.split('百', 1)
        return (CN_DIG.get(h, 1) if h else 1) * 100 + (zh_to_int(r) if r else 0)
    if '十' in t:
        h, r = t.split('十', 1)
        return (CN_DIG.get(h, 1) if h else 1) * 10 + (CN_DIG.get(r, 0) if r else 0)
    return CN_DIG.get(t, 0)


class Ctx:
    def __init__(self, n, lo, hi):
        self.n, self.lo, self.hi = n, lo, hi
        self.hints = []   # (原文, 提示)
        self.in_a = False
        self.seen = set()  # 目前這一段 HTML 裡已經加過提示的課號（同一課只在第一次出現時加）

    def out_of_part(self, k):
        return k in LESSON_PART and not (self.lo <= k <= self.hi)


def _link(pre, label, post, n):
    return (f'{pre}<a class="xpart" href="../p{n:02d}/" style="text-decoration:underline;'
            f'text-underline-offset:2px">{label}</a>{post}')


def _text(s, lang, cx):
    zn = f'第{ZH_NUM[cx.n]}部'

    def zh_lesson(m):
        k = zh_to_int(m.group(1))
        before = s[max(0, m.start() - 14):m.start()]
        if not cx.out_of_part(k) or zn in before or any(w in before for w in OWN):
            return m.group(0)
        if k in cx.seen:
            return m.group(0)
        cx.seen.add(k)
        h = f'（見第{ZH_NUM[LESSON_PART[k]]}部）'
        cx.hints.append((m.group(0), h))
        if cx.in_a:
            return m.group(0) + h
        return m.group(0) + _link('（見', f'第{ZH_NUM[LESSON_PART[k]]}部', '）', LESSON_PART[k])

    def zh_l(m):
        k = int(m.group(1))
        if not cx.out_of_part(k):
            return m.group(0)
        if k in cx.seen:
            return m.group(0)
        cx.seen.add(k)
        h = f'（見第{ZH_NUM[LESSON_PART[k]]}部）'
        cx.hints.append((m.group(0), h))
        if cx.in_a:
            return m.group(0) + h
        return m.group(0) + _link('（見', f'第{ZH_NUM[LESSON_PART[k]]}部', '）', LESSON_PART[k])

    def en_l(m):
        k = int(m.group(1))
        if not cx.out_of_part(k):
            return m.group(0)
        if k in cx.seen:
            return m.group(0)
        cx.seen.add(k)
        h = f' (see Part {EN_NUM[LESSON_PART[k]]})'
        cx.hints.append((m.group(0), h))
        if cx.in_a:
            return m.group(0) + h
        return m.group(0) + _link(' (see ', f'Part {EN_NUM[LESSON_PART[k]]}', ')', LESSON_PART[k])

    if lang == 'zh':
        return ZH_L.sub(zh_l, ZH_LESSON.sub(zh_lesson, s))
    return EN_LESSON.sub(en_l, EN_L.sub(en_l, s))


def _html(s, lang, cx):
    s = MARK_RE.sub(r'<p><strong>\1</strong></p>', s)
    if len(s) < 12:
        return s
    cx.seen = set()
    parts = TAG_SPLIT.split(s)
    cx.in_a = False
    for i in range(len(parts)):
        if i % 2:                               # 奇數位是標籤：追蹤是否在 <a> 之內（避免巢狀連結）
            t = parts[i].lower()
            if t.startswith('<a ') or t == '<a>':
                cx.in_a = True
            elif t.startswith('</a'):
                cx.in_a = False
        elif parts[i]:                          # 偶數位是文字節點
            parts[i] = _text(parts[i], lang, cx)
    return ''.join(parts)


def walk(o, lang, cx):
    if isinstance(o, str):
        return _html(o, lang, cx)
    if isinstance(o, list):
        return [walk(x, lang, cx) for x in o]
    if isinstance(o, dict):
        return {k: walk(v, lang, cx) for k, v in o.items()}
    return o


def transform_lesson(obj, lang, n, lo, hi):
    """lang: 'zh' 或 'en'。回傳 (新物件, Ctx)。"""
    cx = Ctx(n, lo, hi)
    return walk(obj, lang, cx), cx


def part_range(index_lessons, n):
    nums = [L['number'] for L in index_lessons if L['part'] == n]
    return min(nums), max(nums)
