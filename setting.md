# 網站格式設定

## 色彩（定義於各頁 `:root`）
| 變數 | 色碼 | 用途 |
|---|---|---|
| `--teal` | #294752 | 主色、標題、深色區塊背景 |
| `--rose` | #A8535C | 強調色、eyebrow 標籤、選中狀態 |
| `--tuscany` | #C9A84C | 分隔線、年份、深色區塊上的強調 |
| `--off` | #F6F4F1 | 交錯區塊背景 |
| `--light` | #EBF0F2 | placeholder 背景 |
| `--muted` | #6b8a92 | 次要文字 |
| `--border` | #d4e0e4 | 邊框 |

## 字體
- 標題：`GFS Didot`（`--font-d`）
- 內文：`Times New Roman`（`--font-b`）

## Activities 頁面區塊
| 編號 | id | 標題 | 背景 |
|---|---|---|---|
| 01 | `outings` | Outings & Gatherings | 白 |
| 02 | `exchange` | International Student Exchange | `--off` |
| 03 | `visits` | International Visits（出訪國外機構） | 白 |
| 04 | `conferences` | Conferences & Symposia | `--teal` |

- 新增區塊時，記得同步更新頂部 `.act-nav` 分頁與底部 script 的區塊 id 陣列。
- **2026-11-12 起資料驅動**：四個區塊的內容都寫在 `content/activities.md`，optimize 產生 `docs/data/activities.js`，頁面用 script 畫出卡片與彈窗（`openOuting`／`openExch`／`openConf`）。Exchange 最後的「Join Us」卡片仍寫死在 HTML。
- **排序（2026-12-10 起）**：四個區塊都依日期由新到舊自動排列（同日期照表格順序；沒填日期的放最上面；Visits 沒填日期用資料夾開頭的 YYYY-MM）。`activities.md` 的表格也維持新到舊，更新工具新增時放最上面、改日期時自動重排，這四類不顯示 ▲▼。
- Outings 卡片：說明檔的「版型」欄 `tall`（佔兩列）／`wide`（佔兩欄）；說明文字為「標題 · YYYY/MM」。`tall` 排在最後三張時旁邊會留空白，optimize 會提醒（2022-08 Freshers Camp 因此改回一般）。
- International Visits 卡片（`.visit-card`）：4:3 封面照 → 城市／國家（rose 小字）→ 參訪機構（Didot 20px）→（參訪目的，有特別寫才放）→ 底部日期（tuscany）。桌機 3 欄，手機 1 欄。點擊開啟與交換生共用的照片 modal。
- 每次出訪一個資料夾：`raw_pic/International Visits/YYYY-MM-機構名/`；交換生一位（一組）一個資料夾：`raw_pic/International Student Exchange/<名字>/`。資料夾內照片全收進相簿，檔名以 `封面_` 開頭的那張當封面，其餘依檔名排序。
- 彈窗相簿超過 6 張時以 3 欄排列。

## News 頁（2026-11-12 起資料驅動）
- 內容寫在 `content/news.md`，optimize 產生 `docs/data/news.js`，依日期由新到舊排序（同月份照表格順序）
- 標籤顏色：Publication → `.pub`（teal）、Award → `.award`（tuscany）、Media／Event → `.event`（teal-l），其他用預設 rose
- 標題、內文支援 `*斜體*`、`**粗體**`、`[文字](網址)`、`~下標~`、`^上標^`（2026-12-10 起所有說明檔通用）
- 欄寬：日期 110px／標籤 130px／標題（2026-11-12 標籤欄由 100px 加寬，避免「PUBLICATION」貼著標題）；手機版改成單欄

## Instruments 頁（2026-12-10 起資料驅動）
- 內容寫在 `content/instruments.md`（「## 分區」表 + 「## 儀器」表），optimize 產生 `docs/data/instruments.js`，頁面由 script 畫出分區與卡片
- 分區顏色：`rose`／`teal`／`tuscany`／`navy` → 卡片 `--card-accent`；彈窗徽章 = 「代號 — 簡稱」（例 `Part I — Optical`）
- 原圖放 `raw_pic/instrument/`，optimize 轉成 `docs/images/instrument/<slug>-800.webp`／`-1600.webp`
- 卡片用 800 + `srcset`（`sizes="(max-width: 768px) 100vw, 33vw"`），彈窗照片用 1600、最多 3 張，不足的格子顯示 📷 佔位
- 卡片與彈窗共用同一組標籤與型號（2026-12-10 前卡片標籤是彈窗的子集，合併後卡片標籤變完整）
- 詳細說明留空 → 卡片加 `.instr-no-modal`、不能點開

## Publications 頁（2026-12-10 起資料驅動）
- 內容寫在 `content/publications.md`，optimize 產生 `docs/data/publications.js`
- 依年份由新到舊分組（`.pub-year-block`，第一組不加 stagger，之後 stagger-1～6 循環）；同年照表格順序；編號全頁連續

## assets 資料夾（2026-12-10 已刪除 `docs/assets/`；照片改放 `raw_pic/` 同樣的分類）

## 照片壓縮規格（`uv run lct-web optimize`，2026-11-12 起）
- 原圖放 `raw_pic/`（gitignore，永遠不修改）；網站只用腳本產生的 `docs/images/`
- 格式 WebP、品質 88；縮圖演算法用 Bicubic（不要用 Lanczos，會過度銳化）；不放大
- 輸出尺寸（長邊）：成員照片 400／800（`srcset`）；其他照片預計 800／1600
- 依 EXIF 轉正；Display P3 等色彩描述檔轉成 sRGB；不保留 EXIF／GPS
- 輸出檔名轉成英數小寫（例：`Yi sheng Lin.jpg` → `images/member/phd/yi-sheng-lin-800.webp`），HTML 不用再處理 `%20`
- 改壓縮規格後要執行 `uv run lct-web optimize --force` 全部重做
- 舊規格（2026-11-06）：JPEG q88 progressive、Bicubic、成員 800／其他 1600，放在 `assets/`

## Team 頁（2026-11-12 起資料驅動）
- 成員資料寫在 `content/members.md`，optimize 產生 `docs/data/members.js`，team.html 用 script 畫出 PI 照片、成員卡片、Past Members
- 卡片樣式不變：成員 3:4、徽章 `.mem-badge.phd/ms/ug`（Ph.D. teal、M.S. rose、Undergrad tuscany）；Past Members 縮圖 52×68，沒照片顯示 👤
- 手機版 `.act-nav` 分頁可左右滑動（2026-11-01 新增）。

## 更新工具（`uv run lct-web admin`，2026-12-10 起）
- 介面：`src/lct_web/admin_static/index.html`；說明頁：根目錄 `使用說明.html`。兩者都依 `設計.md`（底色 paper／paper2、強調色只用 blue + orange、卡片圓角 20px／2px 邊框／無陰影、Noto Sans TC）
- 與網站本身（rose／teal／tuscany）的配色無關，只給內部使用
- 啟動檔：Windows `更新網站.bat`（CRLF），由 `.gitattributes` 固定換行。2026-12-23 起只在 Windows 作業，Mac 的 `更新網站.command`（LF）保留但不使用
- 只綁 127.0.0.1:8765；POST 需帶 `X-LCT: 1` 標頭（擋跨站請求）
- 類別與欄位定義在 `admin.py` 的 `TYPES`；新增頁面或欄位時要同步修改

## 兩台電腦同步（2026-12-10 起）
- 說明檔＋`docs/` 走 git；原圖走 Synology Drive 雙向同步（只同步原圖資料夾，專案本身不放進同步），位置由 `local_settings.json` 的 `raw_pic`（或環境變數 `LCT_RAW_PIC`）指定，沒設定就用專案裡的 `raw_pic/`；設定指令 `uv run lct-web raw "<路徑>" [--copy]`
- 更新工具：啟動時同步 fetch + fast-forward（下載完才開瀏覽器）；每 60 秒檢查一次，只有在沒有未發布修改時才自動下載
- 發布：optimize → 檢查缺原圖 → commit → fetch → rebase（只有 `docs/` 衝突時用 GitHub 版本再重新產生；`content/` 衝突就停止）→ optimize → 再檢查缺原圖 → push（被拒重試一次）。缺原圖時預設不上傳，使用者確認後才 `force`
- 找不到原圖資料夾（`check_raw`）時 optimize 直接停止，不會清掉網站照片；上傳照片也會被拒絕

## 首頁動畫（2026-12-18 起）
- Hero 右側改為 WebGL 鈣鈦礦晶體（three.js 0.170，jsdelivr CDN，import map），來源 `prototype/perovskite_hero.html`，只保留 Unit cell（原型的 Octahedral network 與控制面板沒有搬過來）
- 顏色：A `#6A5CE0`、B `#F5A623`、X `#2EC4B6`；可拖曳旋轉、滑過原子顯示說明、底部圖例 chip
- 高度：桌機 520px；手機 360px（≤768）、320px（≤480）
- 不支援 WebGL 時顯示文字「ABX₃ Perovskite Structure」；支援 `prefers-reduced-motion`

## 網站 icon 與搜尋引擎資料（2026-12-31 起，網址 https://lctlab.org）
- Icon：沿用 LCT DataHub 的八面體 logo（`front/front/components/ui.py` 的 `mark()`），線條 `#111111`、一面填橘 `#F26B1D`；PNG／ICO 底色 `#F8F8F8` 圓角方塊，小尺寸線條加粗
- 檔案：`docs/icon.svg`（透明底，深色模式線條變白）、`docs/favicon.ico`（16／32／48）、`docs/icon-192.png`、`docs/apple-touch-icon.png`（180，滿版無圓角）
- 導覽列左上角用同一個八面體（`.logo-mark`，內嵌 SVG，高 28px，線條用 `currentColor` 跟著導覽列變白／變深），取代原本的「C·T」文字
- 每頁 `<head>` 都有 description、canonical、icon 連結；首頁另有 WebSite 結構化資料
- canonical 用不含 `.html` 的網址（Cloudflare 會把 `/team.html` 轉到 `/team`）
- 新增頁面時要補上同樣的標籤，並加進 `docs/sitemap.xml`
- 首頁標題改成「Chieh-Ting Lin's Lab 林玠廷實驗室 — Perovskite & Organic Solar Cells, NCHU」；老師中文姓名「林玠廷」只放在標題、description 與結構化資料，改標題要同步改 `i18n.js` 的 DICT

## 中英切換（2026-12-18 起，`docs/js/i18n.js`）
- 每頁 `<head>` 載入 `js/i18n.js`；導覽列最右邊的按鈕（英文版顯示「中文」、中文版顯示「EN」），選擇存在 localStorage `lct-lang`，沒選過就依瀏覽器語言
- **頁面固定文字**：英文原文 → `i18n.js` 的 `DICT` 查中文（比對前合併空白）。改了英文原文要同步改 DICT 的 key，不然會變回英文
- 不翻譯的區塊加 `data-i18n-skip`（成員卡片、論文列表）
- **人名、職稱、論文、期刊、儀器標籤／型號／規格維持英文**
- **說明檔資料**：選填的「中文…」欄，留空 = 中文版也顯示英文
  - news：中文標題、中文內文
  - activities：Outings 中文標題；Exchange、Conferences 中文說明
  - instruments：分區 中文標題；儀器 中文名稱、中文簡介、中文詳細說明
- 中文版日期顯示「2023 年 2 月」；字體在英文字型後面接 `Noto Serif TC`（只在中文版載入）；中文不用斜體
