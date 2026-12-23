# LCT Lab 網站

Chieh-Ting Lin's Lab 的網站。網站放在 `docs/`，由 GitHub Pages 發布。

**日常更新不用寫程式**：雙擊「更新網站」打開更新工具，在網頁上新增、修改、刪除內容，按「發布」就會上線。圖解版的說明請打開 [使用說明.html](使用說明.html)。

---

## 日常更新（實驗室的 Mac）

1. 雙擊專案資料夾裡的 **`更新網站.command`**，瀏覽器會自動打開更新工具
2. 選類別：成員／活動／新聞／儀器／論文
3. 按「新增」或「修改」→ 填資料、放照片 → 按 **儲存**
   - 儲存後，這台電腦上的網站會自動更新（壓縮照片、產生資料檔）
4. 按右上角的 **預覽網站** 確認
5. 確認沒問題，按右上角藍色的 **發布** → 約 1–2 分鐘後所有人都看得到
6. 用完直接關掉終端機視窗

| 想做的事 | 在工具裡怎麼做 |
|---|---|
| 新成員 | 成員 → 新增成員 → 選分類、填姓名、放大頭照 |
| 升級、畢業 | 成員 → 修改 → 把「分類」改成 PhD／Past Members（照片會自動搬過去） |
| 活動照片 | 活動 → 出遊與聚會／交換學生／出訪國外／研討會 |
| 新論文 | 論文 → 新增論文（自動放在那一年的最上面） |
| 新儀器 | 儀器 → 新增儀器 → 選分區、放照片、填規格 |
| 調整順序 | 清單右邊的 ▲▼ |

**放心操作**
- 刪除的照片不會真的刪掉，會搬到 `.cache/trash/`（依時間分資料夾）
- 每次儲存前，說明檔會備份到 `.cache/backups/`（保留最近 50 份）
- 「儲存」只改這台電腦；沒按「發布」之前，線上網站不會變

---

## 第一次安裝（新的 Mac）

在「終端機」App 裡依序執行：

```bash
# 1. 安裝 git（會跳出視窗，按「安裝」）
xcode-select --install

# 2. 安裝 uv（Python 管理工具）
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. 下載網站專案（放在桌面）
cd ~/Desktop
git clone https://github.com/solarcell813/LCT_Web.git
cd LCT_Web

# 4. 設定發布時的署名
git config user.name "LCT Lab"
git config user.email "實驗室的信箱"
```

5. **設定原圖資料夾**：照下面「兩台電腦都能編輯」的步驟，指向 Synology 同步的 `LCT_raw_pic`（原圖不放在 GitHub 上）
6. **登入 GitHub（讓「發布」可以上傳）**
   - 到 GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token
   - Repository access 選 `LCT_Web`；Permissions → Contents 選 **Read and write**
   - 回到終端機執行 `git push`，Username 打 GitHub 帳號、Password 貼上剛剛的 token。Mac 會記住，之後不用再輸入
7. 第一次打開 `更新網站.command`：**按右鍵 →「打開」→「打開」**（Mac 會擋下網路下載的程式，之後雙擊就可以）
   - 如果出現「沒有權限」，在終端機執行一次 `chmod +x ~/Desktop/LCT_Web/更新網站.command`

Windows 電腦用 `更新網站.bat`，安裝步驟相同（uv 改用 `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"` 安裝）。

---

## 兩台電腦都能編輯（原圖放 Synology）

Mac 和 Windows 都可以用更新工具編輯。說明檔和網站檔案透過 GitHub 同步（工具會自動處理），**原圖透過 Synology Drive 雙向同步**。

工具會自動做的事：
- 打開時先從 GitHub 下載最新版本，下載完才打開瀏覽器
- 開著的時候每分鐘檢查一次；這台電腦沒有未發布的修改時，自動下載並更新畫面
- 發布時先合併另一台電腦的修改再上傳。如果兩台改到同一筆資料，會停下來請人處理，修改不會遺失
- 發布前檢查照片：說明檔用到、但這台電腦找不到原圖的照片（Synology 還沒同步完），會先警告，不會讓照片從網站上消失
- 找不到原圖資料夾（Synology Drive 沒開、沒連上 NAS）時，不會更新任何網站照片

### 設定（每台電腦各做一次）

1. 在 NAS 上建一個共用資料夾裡的 `LCT_raw_pic`
2. 兩台都安裝 **Synology Drive Client**，新增「同步任務」：NAS 端選 `LCT_raw_pic`，電腦端選一個本機資料夾（例如 `文件/LCT_raw_pic`）
   - **只同步原圖資料夾，不要把整個 `LCT_Web` 專案放進同步**（`.git` 被兩邊同時同步可能會壞掉）
   - Mac 如果有「隨選同步（On-demand）」選項，對這個資料夾關掉，讓原圖實際存在電腦上
3. **第一台（現在有原圖的電腦）**：在專案資料夾執行（`--copy` 會把現有的 `raw_pic/` 複製到同步資料夾，再由 Synology 上傳到 NAS）：
   ```bash
   uv run lct-web raw "C:\Users\<帳號>\Documents\LCT_raw_pic" --copy
   ```
4. **另一台**：等 Synology 同步完成，執行（Mac 的路徑可以在 Finder 把資料夾拖進終端機取得）：
   ```bash
   uv run lct-web raw "~/Documents/LCT_raw_pic"
   ```
5. 確認：`uv run lct-web raw` 會顯示目前的位置和狀態

設定存在 `local_settings.json`（不進 git），每台電腦可以不同路徑。設定好之後，專案裡舊的 `raw_pic/` 可以留著當備份，或刪掉。

> 兩台都一定在實驗室網路內的話，也可以不裝 Drive Client，直接把 NAS 掛成網路磁碟（Windows「連線網路磁碟機」、Mac Finder「連接伺服器」），`raw` 指向掛載的路徑。缺點是離開實驗室網路就不能用。

### 注意
- 在另一台電腦剛新增照片後，**等 Synology 同步完成**再發布（工具會提醒）
- 盡量不要兩台同時改同一筆資料
- NAS 上的原圖建議開快照（Snapshot Replication）或 Hyper Backup；刪掉的照片在 `.cache/trash/`（只在刪除的那台電腦上）

---

## 出問題時

| 狀況 | 處理 |
|---|---|
| 右上角顯示「⚠ 找不到原圖資料夾」 | 確認 Synology Drive 有開、連上 NAS、同步完成；路徑換了就重新執行 `uv run lct-web raw "<新路徑>"` |
| 右上角顯示「⚠ 另一台電腦有新修改」 | 這台有還沒發布的修改，所以沒有自動下載；按「發布」會一起合併 |
| 發布時出現「有照片找不到原圖」 | Synology 還沒同步完，等一下再發布；確定不要那張照片才按「仍然發布」 |
| 右上角顯示「⚠ 無法同步 GitHub」 | 檢查網路；還是不行，把滑鼠移到那行字上看訊息，截圖給負責網站的人 |
| 發布失敗 | 修改都還在這台電腦上，不會遺失。把錯誤訊息截圖給負責網站的人 |
| 儲存後出現「腳本的提醒」 | 通常是舊照片沒有用到之類的提示，不影響網站；看不懂就忽略 |
| 照片上傳失敗 | 支援 jpg、png、heic（iPhone）、webp、tif；檔案損壞會被拒絕 |
| 雙擊沒反應／一閃就關 | 確認第一次安裝的 2（uv）有完成；或在終端機進入專案資料夾執行 `uv run lct-web admin` 看錯誤訊息 |
| 工具已經開著又雙擊 | 不會開第二個，直接打開原本的頁面 |

---

## 給維護的人

### 資料流程

```
raw_pic（原圖，Synology）  +  content/*.md（說明檔）
        │
        ▼  uv run lct-web optimize（更新工具儲存時會自動執行）
docs/images/（WebP）  +  docs/data/*.js
        │
        ▼  git push（更新工具的「發布」）
GitHub Pages（main 分支的 /docs）
```

### 指令

| 指令 | 用途 |
|---|---|
| `uv run lct-web admin` | 打開更新工具（`127.0.0.1:8765`，只有本機連得到） |
| `uv run lct-web optimize` | 照說明檔重新產生網站資料，結尾印出 `[提醒]` |
| `uv run lct-web optimize --force` | 全部照片重新壓縮（改了壓縮規格時用） |
| `uv run lct-web raw` | 顯示原圖資料夾位置；加路徑 = 設定，再加 `--copy` = 順便複製現有的 `raw_pic/` |

### 說明檔（`content/`）

| 檔案 | 頁面 | 照片資料夾 |
|---|---|---|
| `members.md` | Team | `raw_pic/member/<分類>/` |
| `activities.md` | Activities | `raw_pic/Outings & Gatherings/` 等四個資料夾 |
| `news.md` | News | — |
| `instruments.md` | Instruments | `raw_pic/instrument/` |
| `publications.md` | Publications | — |

每份說明檔開頭都有格式規則，也可以直接手動編輯，改完執行 `optimize`。`docs/data/*.js`、`docs/images/` 是產生的檔案，不要手改。

### 程式

- `src/lct_web/`：`common.py`（共用：解析、壓縮、清理）、各頁一個模組、`admin.py`（更新工具後端）、`admin_static/index.html`（更新工具介面）
- 格式、顏色、壓縮規格記錄在 `setting.md`
