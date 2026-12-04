# 321theology-parts

把《321學神神學》三冊的單檔 App，依「部」拆成 20 個獨立 PWA（`p01`–`p20`），加一個書架入口頁。
三冊原 repo（321theology／321theology2／321theology3）原封不動，作為「全書合集版」。

## 目前進度
- 20 部全部可建置並通過靜態驗證與瀏覽器實測（第一冊 p01–p06、第二冊 p07–p12、第三冊 p13–p20）。
- 書架頁：`index.html`（`python3 bookshelf.py` 產生，資料取自各部建置結果）。
- 自我評量（測驗＋三段式作業＋分享給小家與助教）：目前只有 **p20**；其餘 19 部沒有題庫，不顯示評量卡。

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

## 自我評量（p20 已有）
- 位置：每課「我的筆記」之後。測驗 4 題單選（交卷後顯示對錯與解釋，可重做）、作業三段式（我的看見／我的問題／我的行動，每段至少 20 字，英文 40 字元）、分享。
- 分享前需先交卷、完成作業並填班級名稱；報告開頭帶出班級、姓名、課次、日期、測驗分數，然後是三段作業。用手機分享功能送到小家群組與助教，沒有雲端收件匣。
- 資料只存在手機（`tparts-pNN` 內的 `assess`）。
- 新增某部題庫：複製 `assess/p20.py` 的格式寫 `assess/pNN.py`（每課 4 題＋作業引導語，中英各一份），重新 build 即可；題庫缺課會中止建置。

## 已知限制／待辦
- 其餘 19 部尚無自我評量題庫。
- 跨部提示只是文字，尚無點擊跳轉；「前十九部」「第X部」這類原本就寫部別的字句不動。
- 來源資料問題（拆部版已修，三冊原檔未動）：課文開頭的「##」標記；第二冊預設簡體；第一、二冊殼層裡幾處過時的計數與英文說明（例如「二十五課」「6 Parts · 39 Lessons」）。
- 尚未做：實機安裝與分享到 LINE 的實測、同時安裝兩部的進度隔離實測、上線後確認小智（slug 已改為 `theology-parts-pNN`，Worker 端是否有名單限制無法在這裡驗證）。
