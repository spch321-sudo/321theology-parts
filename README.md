# 321theology-parts

## 朗讀省費用：語速改由手機調整（-sp1222）
- p01–p20 的真人語音一律以正常語速（+0%）向雲端合成，同一句話不論語速只合成一次、共用本機快取；語速快慢改由手機端播放速度調整（音調不變），設定裡一改立刻套用到播放中的播放器；裝置內建語音不變。各部版本字串加 `-sp1222`。沙盒未用真實語音、未真機測試。

## 小智回答改為邊寫邊顯示（串流）（-st1205）
- p01–p20 的小智對話回答改為第一個字到就開始顯示、邊收邊長出來；Worker 不支援串流或離線時照舊一次顯示。一次性呼叫不變。各部版本字串加 `-st1205`。

把《321學神神學》三冊的單檔 App，依「部」拆成 20 個獨立 PWA（`p01`–`p20`），加一個書架入口頁。
三冊原 repo（321theology／321theology2／321theology3）原封不動，作為「全書合集版」。

## 目前進度
- 20 部全部可建置並通過靜態驗證與瀏覽器實測（第一冊 p01–p06、第二冊 p07–p12、第三冊 p13–p20）。
- 書架頁：`index.html`（`python3 bookshelf.py` 產生，資料取自各部建置結果）。
- 自我評量（測驗＋三段式作業＋分享給小家與助教）：**p01–p20 全部都有**（共 124 課，每課 4 題＋三段作業，中英各一份，逐課手寫）。

## 第六版（2026-12-30）：自動記入小家、跨部連結、合集版各部連結
- **讀完一課自動記入小家**：`xj/xjentry.js` 包住 `toggleStep`，任何一步被點亮（新增，取消不算）就寫 `localStorage.tp_lastdone`＝今天；`xj.html` 的 `didToday` 掛鉤讀這個值，小家頁打開時 xj.js 的 `autoSync` 自動送出「今天完成」（不放獎勵動畫，按鈕仍可手動）。
- **「見第X部」可點擊**：`transform.py` 產生 `<a class="xpart" href="../pNN/">第X部</a>`（已在 `<a>` 之內的提示維持純文字，避免巢狀連結）。`verify.py` 還原檢查已認得連結標記。連結在各版本課文的完整文字檢視裡（例如教師本）；預設的 8 張卡片不一定有。
- **三冊合集版「各部單獨版」卡片**：`xj/volparts.js`（工具頁，緊接「我的小家」卡）列出本冊各部與書架頁；用 `add_volparts.py` 套用（可重複執行；就地修改 xj.html，不覆蓋其他工作階段加的內容）。
- 測試：`test_auto.py`（假後端；`--app pNN` 或合集資料夾與 `--port`）。

## 我的小家（空中團契小家＋聊天室）
- 每一部（p01–p20）和三冊全書合集版都有。入口：「工具」頁最上方、「今日」頁最下方的「我的小家」卡片 → 開同資料夾的 `xj.html`。
- `xj.js` 是空中團契 App（321fellowship）「我的小家」模組的原樣複製（建立／加入小家、小家消息、聊天室、今天完成名單與獎勵、關懷名單、相片／檔案／語音／貼圖）；`xj.html` 是宿主頁（`xj/xj.tpl.html`），入口卡腳本是 `xj/xjentry.js`。
- 後端沿用 church-news（小家本身、代碼、家長密碼）與 church-chat（聊天、今天完成、關懷名單），不必另外開通。存檔用 `fl321_` 開頭的 localStorage，同網域（github.io）共用：在任何一個神學 App 或空中團契 App 加入的小家，其他 App 都已經在。
- 小家裡的「晨讀／晚禱」在神學 App 一律顯示為「學習」。語言（繁／简／EN）由入口連結帶過去。
- 與空中團契原版的差異：`xj.js` 的 `fetchHome`／`tdFetch` 在「請求進行中」改成不同步回呼（原版在請求進行中又重畫一次頁面會無限遞迴，被 try/catch 吞掉）。
- 測試：`python3 -m http.server 8766 --bind 127.0.0.1` 後執行 `python3 -I test_xj.py --app p20`（假後端；沙盒連不到 workers.dev）。三冊用 `add_xj_volumes.py` 補進各自的 repo。
- 沒有做：完成課程自動記進小家的「今天完成」（目前由家人在小家頁按「我今天完成學習了」）。

## 目錄
```
index.html        書架入口頁（bookshelf.py 產生）
pNN/              每一部的 App：index.html、sw.js、manifest.json、version.json、圖示、共用 js
build.py          建置（讀來源冊的 index.html，不修改來源）
transform.py      課文資料的兩項修正：「##」標記、跨部提示
partmap.json      131 課 → 第幾部的對照表
partnames.json    20 部的中英文名稱（上一部／下一部用）
nav.js            工具頁的部際導覽（回書架、上／下一部、本冊合集版）
assess/           自我評量：assess.js（程式）、pNN.py（題庫）
verify.py         靜態驗證
verify_browser.py 瀏覽器實測（Playwright）
data/、reports/   稽核用輸出（不需要上線）
```

## 指令
```
# 建置（--src 是來源冊資料夾；第 1–6 部用第一冊、7–12 部用第二冊、13–20 部用第三冊）
python3 build.py --src /path/to/321theology  --part 3
python3 build.py --src /path/to/321theology2 --part 9
python3 build.py --src /path/to/321theology3 --part 20

# 書架頁
python3 bookshelf.py

# 靜態驗證
python3 verify.py --src /path/to/321theology3 --part 20

# 瀏覽器實測（先在專案根目錄開伺服器）
python3 -m http.server 8765 --bind 127.0.0.1 &
python3 -I verify_browser.py --part 20
```

## 設計重點
- **課文只過濾，只做兩項修正**：APPCORE／APPLESSONS／ENC 只保留本部。
  1. 來源裡未轉換的「`<p>## 第N課｜…</p>`」改成粗體標題；
  2. 課文提到本部以外的課（「第一百一十二課」「L83」「Lesson 83」），在每個版本該課第一次出現處後加「（見第X部）」。
  verify.py 會把這兩項還原後與來源逐字比對，確保沒有其他改動。
- **殼層只替換冊名、計數、前綴**，每一筆都檢查出現次數，不符就中止。三冊的殼層差異（名稱、前綴、範圍、一些來源遺留的舊計數）集中在 `build.py` 的 `VOLS` 表。
- **名稱一律不與三冊重疊**（同一個 github.io 網域共用 Cache Storage 與 localStorage）：
  - Service Worker 快取前綴 `tparts-pNN-`（三冊清舊快取是用「開頭相同」判斷，沿用會互相誤刪）
  - localStorage／IndexedDB 名稱 `tparts-pNN`；小智前綴 `tpNN-`；共讀代碼前綴 `tpNN-`
- 每部自成一個子目錄：自己的 manifest（`id`／`scope`／`start_url`）、`sw.js`、`version.json`、圖示。
- 單部 App 的課程頁預設展開本部（原版預設只展開第 7 部）；第二冊來源的預設語言是簡體，單部版一律預設繁體。
- 第二冊的 `ENC.partmeta`／`ENC.parts` 原本是主程式裡獨立的兩行，建置時搬進 ENC 常數（與第一、三冊一致）。

## 自我評量（20 部皆有）
- 位置：每課「我的筆記」之後。測驗 4 題單選（交卷後顯示對錯與解釋，可重做）、作業三段式（我的看見／我的問題／我的行動，每段至少 20 字，英文 40 字元）、分享。
- 分享前需先交卷、完成作業並填班級名稱；報告開頭帶出班級、姓名、課次、日期、測驗分數，然後是三段作業。用手機分享功能送到小家群組與助教，沒有雲端收件匣。
- 資料只存在手機（`tparts-pNN` 內的 `assess`）。
- 新增某部題庫：參考 `assess/p20.py` 的格式寫 `assess/pNN.py`（每課 4 題＋作業引導語，中英各一份），重新 build 即可；題庫缺課會中止建置。

## 已知限制／待辦
- 跨部提示只是文字，尚無點擊跳轉；「前十九部」「第X部」這類原本就寫部別的字句不動。
- 來源資料問題（拆部版已修，三冊原檔未動）：課文開頭的「##」標記；第二冊預設簡體；第一、二冊殼層裡幾處過時的計數與英文說明（例如「二十五課」「6 Parts · 39 Lessons」）。
- 尚未做：實機安裝與分享到 LINE 的實測、同時安裝兩部的進度隔離實測、上線後確認小智（slug 已改為 `theology-parts-pNN`，Worker 端是否有名單限制無法在這裡驗證）。

## 321 App 生態系（2026-12-30）

二十部都接上了生態系：設定頁「檢查更新」下面有「更多 321 App」，從空中團契總入口進來時左下角有「⌂」回入口，小智的讀者資料與其他 321 App 共用。
`build.py` 重建某一部之後，要再跑一次 `python3 add_eco.py`（可重複執行）。共用的 `eco321.js` 放在書架這一層，各部用 `../eco321.js` 載入。
