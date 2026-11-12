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
- Outings 卡片：說明檔的「版型」欄 `tall`（佔兩列）／`wide`（佔兩欄）；說明文字為「標題 · YYYY/MM」。
- International Visits 卡片（`.visit-card`）：4:3 封面照 → 城市／國家（rose 小字）→ 參訪機構（Didot 20px）→（參訪目的，有特別寫才放）→ 底部日期（tuscany）。桌機 3 欄，手機 1 欄。點擊開啟與交換生共用的照片 modal。
- 每次出訪一個資料夾：`raw_pic/International Visits/YYYY-MM-機構名/`；交換生一位（一組）一個資料夾：`raw_pic/International Student Exchange/<名字>/`。資料夾內照片全收進相簿，檔名以 `封面_` 開頭的那張當封面，其餘依檔名排序。
- 彈窗相簿超過 6 張時以 3 欄排列。

## News 頁（2026-11-12 起資料驅動）
- 內容寫在 `content/news.md`，optimize 產生 `docs/data/news.js`，依日期由新到舊排序（同月份照表格順序）
- 標籤顏色：Publication → `.pub`（teal）、Award → `.award`（tuscany）、Media／Event → `.event`（teal-l），其他用預設 rose
- 標題、內文支援 `*斜體*`、`**粗體**`、`[文字](網址)`
- 欄寬：日期 110px／標籤 130px／標題（2026-11-12 標籤欄由 100px 加寬，避免「PUBLICATION」貼著標題）；手機版改成單欄

## Instruments 頁（2026-11-12 起照片走 optimize）
- 版面、文字、彈窗資料（`INSTR_DATA`）仍直接寫在 `docs/instruments.html`
- 原圖放 `raw_pic/instrument/`，optimize 轉成 `docs/images/instrument/<slug>-800.webp`／`-1600.webp`
- 卡片用 800 + `srcset`（`sizes="(max-width: 768px) 100vw, 33vw"`），彈窗照片用 1600
- 新增儀器照片：放進 `raw_pic/instrument/` → 執行 optimize → 在 HTML 寫 `images/instrument/<slug>-800.webp`；optimize 會提醒「HTML 用到但沒照片」「照片沒被用到」

## assets 資料夾結構（舊，2026-11-12 起網頁已不再使用，待刪除；照片改放 `raw_pic/` 同樣的分類）
- `assets/member/`：`Principal Investigator.jpg`、`PhD/`、`Master/`、`Undergraduate/`、`Past Members/`（Team 頁徽章：Ph.D. 用 teal、M.S. 用 rose、Undergrad 用 tuscany）
- `assets/Outings & Gatherings/`、`assets/International Student Exchange/`、`assets/International Visits/`、`assets/Conferences & Symposia/`：對應 Activities 各區塊
- `assets/instrument/`：儀器照片
- HTML 中路徑的空白寫成 `%20`、`&` 寫成 `%26`、`'` 寫成 `%27`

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
- 卡片樣式不變：成員 3:4、徽章 `.mem-badge.phd/ms/ug`；Past Members 縮圖 52×68，沒照片顯示 👤
- 手機版 `.act-nav` 分頁可左右滑動（2026-11-01 新增）。
