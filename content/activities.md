# Activities 說明檔

**規則**
- 表格由上到下的順序 = 網站顯示順序；`#` 欄只要是數字就好
- **檔名**：不含副檔名，要和照片檔名完全相同；多張用半形逗號 `,` 分開
- **日期**：寫 `YYYY-MM`（例 `2023-02`），只知道年份就寫 `YYYY`；網站會自動顯示成 `2023/02` 或 `February 2023`
- 空白留空；標題裡要用直線請用全形 `｜`（半形 `|` 會弄壞表格）
- 改完執行 `uv run lct-web optimize`，處理結尾的 `[提醒]`

各區照片放的位置：

| 區塊 | 照片放在 |
|---|---|
| Outings | `raw_pic/Outings & Gatherings/` |
| Exchange | `raw_pic/International Student Exchange/<資料夾>/`，一位（一組）訪客一個資料夾 |
| Visits | `raw_pic/International Visits/<資料夾>/`，一次出訪一個資料夾，命名 `YYYY-MM-機構名` |
| Conferences | `raw_pic/Conferences & Symposia/` |

- Exchange／Visits：資料夾裡的照片**全部**會放進相簿，不用逐張寫；檔名以 `封面_` 開頭的那張當卡片封面（沒有就用第一張），其餘依檔名排序
- Visits 的日期留空 = 用資料夾名稱開頭的 `YYYY-MM`
- Outings 的「版型」：留空 = 一般；`tall` = 直的佔兩列；`wide` = 橫的佔兩欄

## Outings

| # | 檔名 | 標題 | 日期 | 版型 |
|---|------|------|------|------|
| 1 | 202208Freshers' camp | Freshers Camp | 2022-08 | tall |
| 2 | 202209TeachersDay | Teachers' Day | 2022-09 |  |
| 3 | 202212ChrismasDay | Christmas Day | 2022-12 |  |
| 4 | 2023Spring Banquet | Spring Banquet | 2023 |  |
| 5 | 202307farewell | Farewell Party | 2023-07 |  |
| 6 | 2023Yilan | Welcome Tour — Yilan | 2023-12 |  |
| 7 | 2024Year-edn banquet | Year-End Banquet | 2024-08 |  |
| 8 | 202411LabTourXiaoliuqiu | Lab Tour — Xiaoliuqiu | 2024-11 |  |
| 9 | 202505Graduationceremony | Graduation Ceremony | 2025-05 |  |
| 10 | 202509Teachers Day | Teachers' Day | 2025-09 | wide |
| 11 | 202511Hsinchu | Hsinchu | 2025-11 |  |
| 12 | 202512Lab Tour-Tainan | Lab Tour — Tainan | 2025-12 |  |
| 13 | 202605Graduation ceremony | Graduation Ceremony | 2026-05 |  |
| 14 | 2026TeacherDay | Teachers' Day | 2026-10 |  |

## Exchange

| # | 資料夾 | 姓名 | 來自 | 日期 | 說明 |
|---|--------|------|------|------|------|
| 1 | eva | Eva | Imperial College London | 2023-02 | Visiting researcher from Imperial College London, joining the lab for collaborative research in perovskite solar cell characterisation. |
| 2 | esra | Esra & Kevin | Imperial College London & Kyungpook National University | 2024-01 | Visiting researchers from Imperial College London and Kyungpook National University, collaborating on photophysical characterisation and large-area device fabrication. |
| 3 | son | Raúl & Son | International Exchange | 2025-07 | International visiting researchers joining the lab for collaborative projects in perovskite and large-area photovoltaic research. |
| 4 | liza | Liza | HUN-REN Centre for Energy Research |  | Visiting researcher from HUN-REN Centre for Energy Research, Budapest, Hungary. |

## Visits

| # | 資料夾 | 機構 | 城市 | 日期 |
|---|--------|------|------|------|
| 1 | 2026-08-University College London | UCL Department of Chemistry | London, UK |  |
| 2 | 2026-09-Edinburgh University | Edinburgh University | Edinburgh, UK |  |
| 3 | 2026-09-HUN-REN Centre for Energy Research | HUN-REN Centre for Energy Research | Budapest, Hungary |  |

## Conferences

| # | 檔名 | 會議名稱 | 地點 | 日期 | 標籤 | 說明 |
|---|------|----------|------|------|------|------|
| 1 | 202306LONDON | HOPV Conference — 15th Edition | London, UK | 2023-06 | Perovskite, Organic PV | 15th edition in London; covered hybrid/organic solar cells, stability, device modelling, and PV scale-up. |
| 2 | 202401TOKYO_1, 202401TOKYO_2 | IPEROP Conference | Tokyo, Japan | 2024-01 | Perovskite, Optoelectronics | Asia-Pacific forum in Tokyo on hybrid PV fabrication, LED, lasers, and nanophotonics. |
| 3 | 202406CHIBA | ICPST | Chiba, Japan | 2024-06 | Photopolymer, Lithography | Chiba conference on photopolymer materials, advanced lithography, nanotechnology, and AI-driven manufacturing. |
| 4 | 202511NHSC-14 | NHSC-14 | Hsinchu, Taiwan | 2025-11 | Perovskite, Nanomaterials | Taiwan-hosted meeting covering perovskite/organic solar cells, hydrogen production, and CO₂ photocatalysis. |
| 5 | 202601NAGOYA | IPEROP Conference | Nagoya, Japan | 2026-01 | Perovskite, Thin-film PV | Nagoya gathering on hybrid PV fabrication, quantum dot cells, and latest optoelectronic developments. |
| 6 | 202606PAVIA | NIPHO | Pavia, Italy | 2026-06 | Stability, Interface Engineering | Pavia conference focused on perovskite solar cell durability, upscaling, and lead-free device solutions. |
| 7 | 2026 ICGET-Tw | TACT 2026 | Kaohsiung, Taiwan | 2026-10 | Thin Films, Surface Engineering | Kaohsiung conference on coating and surface engineering, spanning advanced materials, micro/nanostructures, and precision processing for semiconductor, optoelectronic, and energy technologies. |
