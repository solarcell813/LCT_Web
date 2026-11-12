# 網站內容更新機制：移植規格

> 給另一個專案（Gino 的 Lab Web）的 Claude 看。
> 這份文件說明 Gino 個人網站（gino-web）的「照片／文章更新機制」，目的是把**同一套機制**移植到已經存在的 Lab Web。
> 只移植機制，不移植 gino-web 的外觀設計（色彩、字體、版面）；外觀以 Lab Web 現有的設計為準。

---

## 0. 開始之前（給接手的 Claude）

1. **先讀 Lab Web 現有的程式**：技術棧（純靜態？框架？）、頁面有哪些、資料現在怎麼寫（寫死在 HTML？JSON？）、部署方式。
2. **跟 Gino 討論對應關係**再動手：哪些頁面要改成「資料夾 + 說明檔 → 腳本產生」的方式。例如：
   - 成員照片／活動相簿 ↔ gino-web 的「攝影頁 + `photo_name.md`」
   - 新聞／活動紀錄／研究成果文章 ↔ gino-web 的「札記 + 排版工具」
3. 若 Lab Web 不是純靜態網站（例如用框架），保留**核心原則**（第 1 節），實作方式改成符合該框架的寫法。
4. 建立、修改、刪除檔案前，先跟 Gino 做最後確認（Gino 的固定規則）。

---

## 1. 核心原則

| 原則 | 說明 |
|---|---|
| 原圖與網站分離 | 原圖放 `photos_original/`（gitignore，不進版控、**永遠不修改**）；網站只用腳本產生的壓縮檔 |
| 說明檔是唯一依據 | 照片要不要上網站、順序、標題，全由一份人寫的 Markdown 決定；沒寫進說明檔的照片不上網站 |
| 一個指令更新 | `uv run <專案名> optimize`：壓縮照片、產生資料檔、清掉不用的檔案、列出問題 |
| 產生的檔案不手改 | `site/images/`、`site/data/*.js`（腳本產生的那些）每次都會被覆寫 |
| 增量處理 | 輸出檔比原圖新就跳過，所以重跑很快 |
| 自動清理 | 原圖刪掉，對應的網站圖片、資料檔也會被刪掉 |
| 不擋流程，只提醒 | 有問題不中斷，全部收集起來，在結尾印出 `[提醒]` 清單 |
| 純靜態 | 資料檔寫成 `window.X = {...};` 的 `.js`，頁面用 `<script>` 載入，直接開 HTML 檔就能預覽（不用伺服器，也沒有 `fetch` 的 CORS 問題） |
| Gino 自己就能更新 | 日常更新不需要 Claude；Claude 只負責改設計、改程式、處理看不懂的錯誤 |

---

## 2. 技術棧

- Python ≥ 3.14，用 **uv** 管理；`pyproject.toml` 設定指令入口：
  ```toml
  [project]
  dependencies = ["pillow>=13.0.0", "pymupdf>=2.0"]   # pymupdf 只有 PDF 文章需要

  [project.scripts]
  gino-web = "gino_web:main"      # Lab Web 換成自己的名稱

  [build-system]
  requires = ["uv_build>=0.12.17,<0.13.0"]
  build-backend = "uv_build"
  ```
- `main()` 依 `sys.argv[1]` 分派：`optimize`（預設）／`editor`。開頭要 `sys.stdout.reconfigure(encoding="utf-8")`（Windows 終端機才能正常顯示中文）。
- 網站：純 HTML／CSS／JS，沒有建置步驟。

### 資料夾結構

```
project/
├─ photos_original/          原圖（gitignore）
│  ├─ proj2/<類別>/          相簿照片，一個類別一個資料夾
│  └─ proj3/                 文章倉庫（同時是 Obsidian vault）
│     └─ <文章資料夾>/        一個資料夾 = 一篇文章
│        ├─ info.md          標題、日期、簡介、連結、封面（必要）
│        ├─ pic/             排版工具用的照片
│        ├─ layout.json      排版工具產生
│        └─ <資料夾名稱>-本地瀏覽用.md   optimize 產生，供本地閱讀
├─ photo_name.md             相簿說明檔（人寫）
├─ src/<pkg>/
│  ├─ __init__.py            optimize
│  ├─ editor.py              排版工具後端
│  └─ editor_static/         排版工具前端（index.html、editor.js、editor.css）
├─ site/
│  ├─ data/                  photos.js、journal.js、journal-<id>.js（產生）
│  ├─ images/                WebP（產生）
│  ├─ journal/files/         壓縮後的 PDF（產生）
│  └─ js/journal-render.js   文章區塊繪製（網站與排版工具共用）
├─ .cache/                   排版工具縮圖、layout.json 備份（gitignore）
├─ CLAUDE.md                 Claude 協作規則
└─ log.md                    工作紀錄
```

`.gitignore` 至少要有：`photos_original/`、`.cache/`、`.venv`、`__pycache__/`。

---

## 3. 流程 A：相簿照片（說明檔驅動）

### 3.1 Gino 的操作
1. 把原圖放進 `photos_original/proj2/<類別>/`
2. 在 `photo_name.md` 寫檔名、標題、副標題
3. 執行 `uv run <pkg> optimize`，處理結尾的 `[提醒]`

### 3.2 `photo_name.md` 格式

```markdown
## Stages　舞台            ← "## " 開頭 = 一個類別；第一個詞（轉小寫）= 資料夾名稱

### 封面                   ← "### 封面" = 封面表；其他 "### xxx"（橫幅、直幅）都算一般清單

| # | 檔名 | 標題 | 副標題 |
|---|------|------|--------|
| 1 | 搖滾台中 | 搖滾台中｜血肉果汁機, 2024 |  |

### 橫幅

| # | 檔名 | 標題 | 副標題 |
|---|------|------|--------|
| 1 | _ARW7057 | 舞間興聞 | 國立中興大學熱舞社迎新, 2025 |
```

解析規則：
- 只讀第一格是數字的列（表頭和分隔列會跳過）
- 檔名**不含副檔名**，要和原圖檔名（stem）完全相同
- 表格由上到下的順序就是網站上的顯示順序
- 空白留空；`/` 也當成空白
- 標題裡的直線用全形 `｜`（半形 `|` 會弄壞表格）
- 橫幅／直幅由照片實際長寬判斷，放錯表不影響顯示，分開放只是方便閱讀
- 檔案開頭寫一段「規則」給 Gino 看，解析器會忽略它（因為不在任何 `##` 底下的表格裡）

### 3.3 `optimize` 處理照片

```
對每個類別：
  依說明檔順序（封面表在前，一般清單在後）逐列：
    找不到原圖           → [提醒]「photo_name.md 的「X」找不到對應的照片檔」
    否則 convert()       → 封面輸出 800／1600／2400，一般照片輸出 800／1600
  原圖存在但說明檔沒寫   → [提醒]「X 在 photos_original 但 photo_name.md 沒有說明（不會放上網站）」
  （版面上的特殊規則，例如直幅必須是奇數張，也在這裡檢查並提醒）
  prune()：刪掉輸出資料夾中不在本次清單的 webp
寫出 site/data/photos.js
```

**`convert(path, out_dir, name, sizes)`**（Pillow）：
- 輸出 `<name>-<長邊>.webp`，WebP 品質 82，縮放用 LANCZOS，**不放大**（`scale = min(1, 長邊/max(w,h))`）
- 如果每個輸出檔的 mtime ≥ 原圖 mtime → 跳過，只回傳尺寸
- `ImageOps.exif_transpose()` 依 EXIF 轉正，再 `.convert("RGB")`
- 存檔時**不傳 exif** → 拿掉 GPS 和所有 metadata
- 回傳的尺寸要依 EXIF 方向修正（Orientation 為 5–8 時寬高互換）

**`slug(stem)`**：轉小寫，非 `[a-z0-9]` 換成 `-`；結果是空的（純中文檔名）就用 `p` + crc32 的 8 位十六進位。撞名就在後面加 `x`。

**`prune(out_dir, keep)`**：`檔名.rsplit("-", 1)[0]` 不在 keep 裡就刪除。

### 3.4 `site/data/photos.js`

```js
window.PHOTOS = {
  "proj2": {
    "stages": [
      {"name": "p1a2b3c4d", "w": 6000, "h": 4000, "title": "…", "subtitle": "…", "cover": true},
      {"name": "arw7057",   "w": 6000, "h": 4000, "title": "…", "subtitle": "…", "cover": false}
    ]
  }
};
```
前端組路徑：`images/proj2/<類別>/<name>-<尺寸>.webp`，用 `srcset` 提供 800w／1600w（封面加 2400w）。有 `w`／`h` 就能先算比例，避免版面跳動，也能判斷橫幅或直幅。

---

## 4. 流程 B：文章（Obsidian 倉庫 + 排版工具）

### 4.1 Gino 的操作
1. 在 `photos_original/proj3/` 建資料夾，放 `info.md`
2. 照片放進該資料夾的 `pic/`
3. `uv run <pkg> editor` → 瀏覽器排版 → Ctrl+S（只寫入 `layout.json`）
4. `uv run <pkg> optimize` → 打開網站確認

### 4.2 `info.md`（Obsidian 屬性）

```markdown
---
標題: 2026義大利
日期: 2026-06
簡介: 實現我的歐洲夢
連結:
封面:
---
![[Cathedral.jpg]]
```
- `標題` 空白 → 用資料夾名稱
- `日期` 用 `YYYY-MM` 或 `YYYY-MM-DD`，**依字串由新到舊排序**
- `連結` 有填 → 列表卡片直接開新分頁到該網址
- 封面優先順序：內文第一張圖（`![[檔名]]` 或 `![](路徑)`）> `封面` 欄位（照片檔名，不含副檔名）> 文章第一張照片（PDF 用第 1 頁）
  - 圖片解析：先找「相對倉庫」和「相對資料夾」的路徑，找不到再用檔名 `rglob` 搜尋（先找自己的資料夾，再找整個倉庫）
- 沒有 `info.md` → 不上網站，並 `[提醒]`
- `.` 開頭的資料夾（`.obsidian`）跳過

### 4.3 三種內容（依優先順序判斷）

| 類型 | 判斷 | 處理 |
|---|---|---|
| 排版工具 | 有 `layout.json` | `parse_layout()`，另外產生「本地瀏覽用.md」 |
| Markdown 文章 | 有 `index.md` + `img/` | 段落以空行分隔：整段都是 `![說明](img/x)` = 一排並排照片；整段都是 `- ` = 清單；`> ` = 小標；其他 = 段落 |
| PDF | 剛好一份 `.pdf` | pymupdf 把第 1 頁轉成封面 WebP；沒有「連結」時壓縮後放上網站（`rewrite_images(dpi_threshold=170, dpi_target=130, quality=72)`、清空 metadata、`garbage=4, deflate=True`） |
| 都沒有 | | `[提醒]`，不處理 |

新 Lab Web 可以只做「排版工具」這一種，另外兩種視需要再加。

### 4.4 `layout.json`（排版工具寫出、optimize 讀取）

```json
{
 "version": 1,
 "blocks": [
  {"t": "h", "l": 1, "text": "大標", "align": "center"},
  {"t": "h", "l": 2, "text": "小標"},
  {"t": "h", "l": 3, "text": "小小標"},
  {"t": "p", "text": "段落，支援 **粗體**、*斜體*、[文字](https://…)\n\n空一行 = 分段"},
  {"t": "ul", "text": "- 項目一\n- 項目二"},
  {"t": "hr"},
  {"t": "img", "frame": "row", "imgs": [{"f": "pic/a.jpg"}, {"f": "pic/b.jpg"}], "cap": "圖說"},
  {"t": "img", "frame": "big2", "flip": true, "imgs": [{"f": "pic/c.jpg", "pos": "50% 30%"}, null, {"f": "pic/d.jpg"}]},
  {"t": "img", "frame": "side", "imgs": [{"f": "pic/e.jpg"}], "text": "照片旁的文字"}
 ]
}
```

照片框（`frame`）：

| frame | 格數 | 說明 | 手機 |
|---|---|---|---|
| `full` | 1 | 滿版，比文字欄寬 | 螢幕寬 |
| `single` | 1 | 單張置中，最高 85vh | 同 |
| `row` | 不限 | 並排等高，寬度依比例（`flex: w/h*100 1 0`） | 同 |
| `big2` | 3 | 1 大＋2 小，整框 3:2，會裁切；`flip` 左右交換 | 大圖在上、小圖在下 |
| `grid` | 4 | 2×2，每格 3:2，會裁切 | 同 |
| `side` | 1 | 照片配文字各半；`flip` 交換 | 照片在上、文字在下 |

- `f` 是相對於文章資料夾的路徑；`pos` 是 CSS `object-position`，給會裁切的框設定裁切中心
- 固定格數的框用 `null` 表示空格 → `[提醒]`「有照片框還有空格」
- 照片找不到 → `[提醒]`

### 4.5 `optimize` 處理文章

```
對 proj3/ 底下每個資料夾（依名稱排序，跳過 . 開頭）：
  parse_info；沒有 info → 提醒，跳過
  id = journal_id(資料夾名稱)
       ASCII 名稱 → slug；含中文 → slug(ASCII 部分) + "-" + crc32 8 位（避免撞名）
  parse_layout → blocks：文字用 inline_html() 轉成 HTML（先跳脫 & < >，再處理連結、粗體、斜體）
  write_local_md()：寫出「<資料夾名稱>-本地瀏覽用.md」（內容不變就不寫）
  build_article()：
    每張照片 convert → site/images/proj3/<id>/<slug>-800|1600.webp
    寫出 site/data/journal-<id>.js：window.ARTICLE = {id, blocks}
    封面複製成 site/images/proj3/<id>-800|1600.webp
    prune 這篇不再使用的照片
依日期由新到舊排序 → 寫出 site/data/journal.js
清理：不再存在的文章對應的 journal-*.js、PDF、封面
```

`site/data/journal.js`：
```js
window.JOURNAL = [
  {"id": "2026-c6601fd5", "type": "article", "title": "…", "date": "2026-06", "summary": "…", "link": ""},
  {"id": "…", "type": "pdf", "title": "…", "date": "…", "summary": "…", "link": "", "pdf": "journal/files/<id>.pdf", "pages": 12, "size_mb": 3.4}
];
```

`site/data/journal-<id>.js`（區塊裡的文字已經是 HTML）：
```js
window.ARTICLE = {"id": "…", "blocks": [
  {"t": "h", "l": 2, "x": "小標", "c": 1},
  {"t": "p", "x": "段落 <strong>粗體</strong>"},
  {"t": "ul", "items": ["…"]},
  {"t": "hr"},
  {"t": "img", "frame": "row", "imgs": [{"n": "a", "w": 6000, "h": 4000, "pos": "…"}], "cap": "…"}
]};
```

### 4.6 網站端
- 列表頁：載入 `journal.js`，畫出卡片（封面 3:2、置中裁切）；有 `link` 就連外部網址，`pdf` 類型開 PDF 檢視器，否則連到 `entry.html?id=<id>`
- 文章頁 `entry.html`：讀 `?id=`，到 `JOURNAL` 找出這篇，再動態插入 `<script src="../data/journal-<id>.js">`，`onload` 之後用 `JournalRender.block(b, img)` 把每個區塊畫出來
- **`site/js/journal-render.js` 由網站和排版工具共用**：`block(b, img)` 把一個區塊轉成 HTML；`img(im, sizes)` 由呼叫端提供，回傳 `{src, srcset}`。網站回傳 WebP 路徑，排版工具回傳縮圖 API。這樣排版工具看到的畫面就是網站上的樣子

### 4.7 排版工具（`editor.py` + `editor_static/`）

後端用標準函式庫 `http.server.ThreadingHTTPServer`，綁 `127.0.0.1:8765`，啟動 0.6 秒後自動開瀏覽器，Ctrl+C 結束。

| API | 用途 |
|---|---|
| `GET /` | 編輯器 `index.html` |
| `GET /static/*` | 編輯器 JS／CSS |
| `GET /site/*` | 網站的 CSS 和 `journal-render.js`（讓草稿長得和網站一樣） |
| `GET /api/journals` | 文章清單 `{folder, title, date, kind: layout\|markdown\|pdf\|new, editable, hasInfo}`；只有 `layout` 和 `new` 可以編輯 |
| `GET /api/journal?j=<資料夾>` | `{folder, info, photos:[{f, w, h}], layout, pic}`，照片來自 `pic/`（遞迴搜尋） |
| `GET /api/thumb?j=&f=&s=s\|l` | 縮圖 360／1400px JPEG，快取在 `.cache/editor/`（key = 路徑 + mtime + size + 尺寸的 sha1），回應 `max-age=86400` |
| `POST /api/save?j=` | body `{blocks:[...]}` → 寫入 `layout.json` |

安全與穩定：
- 路徑都用 `resolve()` 檢查，必須在倉庫或資料夾內（防止 `../` 跳出去）
- 存檔前把舊版複製到 `.cache/editor-backups/<資料夾>/layout-YYYYMMDD-HHMMSS.json`，只保留最近 30 份
- 先寫 `.tmp` 再 `replace()`（原子寫入）
- `index.md`／PDF 文章拒絕存檔（避免蓋掉）
- Windows 要手動註冊 `.js`／`.css`／`.webp` 的 mimetype；同時產生縮圖時，用 lock 加上捕捉 `PermissionError` 處理

前端功能（`editor.js`，約 1000 行）：三欄（左照片庫、中草稿、右屬性面板），欄寬可以拖曳；照片拖曳新增／替換／並排／交換／拖回照片庫刪除；區塊用 ⠿ 拖曳或 Alt+↑↓ 移動，區塊之間的 + 可以插入；在段落開頭打 `## `、`- `、`---` 會自動轉換；Ctrl+S 存檔、每 30 秒自動存；Ctrl+Z／Y 復原／重做；手機預覽；縮放 40–150%；已用過的照片會打勾、變淡。欄寬和縮放存在 localStorage。

---

## 5. `[提醒]` 清單（腳本結尾統一印出）

```
[提醒]
 - stages: photo_name.md 的「X」找不到對應的照片檔
 - stages: X.jpg 在 photos_original 但 photo_name.md 沒有說明（不會放上網站）
 - stages: 直幅有 4 張（偶數），第一張無法剛好在正中間      ← 版面專屬規則，依 Lab Web 調整
 - journal: X 在 photos_original/proj3 但沒有 info.md 說明（不會放上網站）
 - journal: X/info.md 的封面圖「Y」找不到
 - journal: X/layout.json 的照片「Y」找不到
 - journal: X 有照片框還有空格（grid）
 - journal: 「X」需要 layout.json、index.md 或剛好一份 PDF，暫不處理
```
訊息用中文，說明「哪裡、什麼問題、會造成什麼後果」，讓 Gino 不用問 Claude 也看得懂。

---

## 6. Claude 協作規則（放進 Lab Web 的 CLAUDE.md，依需要調整）

**規則**
1. Gino 說要做什麼任務時，先詳細討論怎麼執行，生成、修改、刪除檔案前做最後確認
2. 更新照片時，照片規範以 `photo_name.md` 為準
3. 討論任務時，參考 `log.md` 適時提出建議
4. 設定網站照片時，先到 `photos_original` 檢查照片是否有更新
5. 文章：一個資料夾 = 一篇，必須有 `info.md`；依日期由新到舊排序
6. 新文章一律用排版工具排版；`layout.json` 由工具產生，原則上不要手動修改；「本地瀏覽用.md」不要手動編輯
7. 網站更新後一律執行 `optimize`，並處理腳本結尾的 `[提醒]`

**指令**
- `close`：本階段工作完成，把工作內容記錄到 `log.md`
- `update`：檢查 `photos_original` 是否有新照片 → 列出檔名，詢問 Gino 標題 → 寫進 `photo_name.md` → 執行 optimize（Claude 也會檢查圖片內容是否與說明相符、檢查拼字）
- `update（文章）`：檢查是否有新文章資料夾、缺少 `info.md` 的資料夾、`pic/` 裡還沒排進 `layout.json` 的照片 → 列出後跟 Gino 確認 → 執行 optimize

---

## 7. 建議的實作順序

1. 跟 Gino 確認 Lab Web 哪些頁面要套用這套機制，以及類別名稱（取代 `PROJ2_CATEGORIES`）
2. 建立 `pyproject.toml`、`photos_original/`、`.gitignore`
3. 寫 `optimize` 的相簿部分 + `photo_name.md` → 把現有頁面改成讀 `photos.js`
4. 寫 `optimize` 的文章部分 + `journal-render.js` + 列表頁／文章頁
5. 寫排版工具（後端 API → 前端）
6. 更新 README（Gino 的操作手冊）和 CLAUDE.md
7. 用真實照片完整跑一次，確認 `[提醒]` 都正確觸發

## 8. 注意：上線
`optimize` 只會更新本機的 `site/`。Lab Web 如果有部署流程（GitHub Pages、學校主機…），要把「optimize → commit/push 或上傳」寫進 README，讓 Gino 知道更新完還要做這一步。
