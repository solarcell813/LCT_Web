# Activities 說明檔

**規則**
- 網站依**日期由新到舊**自動排列（同日期照表格順序）；新的直接加在表格最上面；`#` 欄只要是數字就好
- **檔名**：不含副檔名，要和照片檔名完全相同；多張用半形逗號 `,` 分開
- **日期**：寫 `YYYY-MM`（例 `2023-02`），只知道年份就寫 `YYYY`；網站會自動顯示成 `2023/02` 或 `February 2023`
- 空白留空；標題裡要用直線請用全形 `｜`（半形 `|` 會弄壞表格）
- **中文版（選填）**：「中文…」欄是網站切到中文時顯示的文字；留空 = 中文版也顯示英文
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

| # | 檔名 | 標題 | 日期 | 版型 | 中文標題 |
|---|------|------|------|------|----------|
| 1 | 2026TeacherDay | Teachers' Day | 2026-10 |  | 教師節 |
| 2 | 202605Graduation ceremony | Graduation Ceremony | 2026-05 |  | 畢業典禮 |
| 3 | 202512Lab Tour-Tainan | Lab Tour — Tainan | 2025-12 |  | 實驗室旅遊 — 台南 |
| 4 | 202511Hsinchu | Hsinchu | 2025-11 |  | 新竹 |
| 5 | 202509Teachers Day | Teachers' Day | 2025-09 | wide | 教師節 |
| 6 | 202505Graduationceremony | Graduation Ceremony | 2025-05 |  | 畢業典禮 |
| 7 | 202411LabTourXiaoliuqiu | Lab Tour — Xiaoliuqiu | 2024-11 |  | 實驗室旅遊 — 小琉球 |
| 8 | 2024Year-edn banquet | Year-End Banquet | 2024-08 |  | 年終聚餐 |
| 9 | 2023Yilan | Welcome Tour — Yilan | 2023-12 |  | 迎新旅遊 — 宜蘭 |
| 10 | 202307farewell | Farewell Party | 2023-07 |  | 歡送會 |
| 11 | 2023Spring Banquet | Spring Banquet | 2023 |  | 春酒 |
| 12 | 202212ChrismasDay | Christmas Day | 2022-12 |  | 聖誕節 |
| 13 | 202209TeachersDay | Teachers' Day | 2022-09 |  | 教師節 |
| 14 | 202208Freshers' camp | Freshers Camp | 2022-08 |  | 迎新營 |

## Exchange

| # | 資料夾 | 姓名 | 來自 | 日期 | 說明 | 中文說明 |
|---|--------|------|------|------|------|----------|
| 1 | liza | Liza | HUN-REN Centre for Energy Research |  | Visiting researcher from HUN-REN Centre for Energy Research, Budapest, Hungary. | 來自匈牙利布達佩斯 HUN-REN Centre for Energy Research 的訪問學者。 |
| 2 | son | Raúl & Son | International Exchange | 2025-07 | International visiting researchers joining the lab for collaborative projects in perovskite and large-area photovoltaic research. | 國際訪問學者，與實驗室合作進行鈣鈦礦與大面積太陽光電研究。 |
| 3 | esra | Esra & Kevin | Imperial College London & Kyungpook National University | 2024-01 | Visiting researchers from Imperial College London and Kyungpook National University, collaborating on photophysical characterisation and large-area device fabrication. | 來自倫敦帝國學院與慶北大學的訪問學者，合作進行光物理特性分析與大面積元件製程。 |
| 4 | eva | Eva | Imperial College London | 2023-02 | Visiting researcher from Imperial College London, joining the lab for collaborative research in perovskite solar cell characterisation. | 來自倫敦帝國學院的訪問學者，與實驗室合作進行鈣鈦礦太陽能電池特性分析研究。 |

## Visits

| # | 資料夾 | 機構 | 城市 | 日期 |
|---|--------|------|------|------|
| 1 | 2026-09-Edinburgh University | Edinburgh University | Edinburgh, UK |  |
| 2 | 2026-09-HUN-REN Centre for Energy Research | HUN-REN Centre for Energy Research | Budapest, Hungary |  |
| 3 | 2026-08-University College London | UCL Department of Chemistry | London, UK |  |

## Conferences

| # | 檔名 | 會議名稱 | 地點 | 日期 | 標籤 | 說明 | 中文說明 |
|---|------|----------|------|------|------|------|----------|
| 1 | S__50692145 | 2026 TwIChE | Taichung, Taiwan | 2026-12 |  | The 2026 TwIChE Annual Meeting, marking the 73rd anniversary of the Taiwan Institute of Chemical Engineers, was held December 5–6 at Feng Chia University, Taichung. Themed around smart, cross-disciplinary innovation and sustainability, it brought together academic, research, and industry experts through plenary lectures, paper presentations, technical forums, exhibitions, and recruitment activities. | 2026 臺灣化學工程學會年會暨學會成立 73 週年，於 12 月 5–6 日在台中逢甲大學舉行。以智慧、跨領域創新與永續為主軸，透過大會演講、論文發表、技術論壇、展覽與徵才活動，匯聚學界、研究機構與產業專家。 |
| 2 | 2026 ICGET-Tw | TACT 2026 | Kaohsiung, Taiwan | 2026-10 | Thin Films, Surface Engineering | Kaohsiung conference on coating and surface engineering, spanning advanced materials, micro/nanostructures, and precision processing for semiconductor, optoelectronic, and energy technologies. | 於高雄舉行的鍍膜與表面工程研討會，主題涵蓋先進材料、微奈米結構與精密製程，應用於半導體、光電與能源技術。 |
| 3 | 202606PAVIA | NIPHO | Pavia, Italy | 2026-06 | Stability, Interface Engineering | Pavia conference focused on perovskite solar cell durability, upscaling, and lead-free device solutions. | 於義大利帕維亞舉行，聚焦鈣鈦礦太陽能電池的耐久性、放大製程與無鉛元件。 |
| 4 | 202601NAGOYA | IPEROP Conference | Nagoya, Japan | 2026-01 | Perovskite, Thin-film PV | Nagoya gathering on hybrid PV fabrication, quantum dot cells, and latest optoelectronic developments. | 於名古屋舉行，主題包含混合型太陽能電池製程、量子點電池與最新光電發展。 |
| 5 | 202511NHSC-14 | NHSC-14 | Hsinchu, Taiwan | 2025-11 | Perovskite, Nanomaterials | Taiwan-hosted meeting covering perovskite/organic solar cells, hydrogen production, and CO₂ photocatalysis. | 於台灣舉辦，主題涵蓋鈣鈦礦／有機太陽能電池、產氫與 CO₂ 光催化。 |
| 6 | 202406CHIBA | ICPST | Chiba, Japan | 2024-06 | Photopolymer, Lithography | Chiba conference on photopolymer materials, advanced lithography, nanotechnology, and AI-driven manufacturing. | 於千葉舉行，主題為光聚合物材料、先進微影、奈米技術與 AI 驅動的製造。 |
| 7 | 202401TOKYO_1, 202401TOKYO_2 | IPEROP Conference | Tokyo, Japan | 2024-01 | Perovskite, Optoelectronics | Asia-Pacific forum in Tokyo on hybrid PV fabrication, LED, lasers, and nanophotonics. | 於東京舉行的亞太論壇，主題包含混合型太陽能電池製程、LED、雷射與奈米光子學。 |
| 8 | 202306LONDON | HOPV Conference — 15th Edition | London, UK | 2023-06 | Perovskite, Organic PV | 15th edition in London; covered hybrid/organic solar cells, stability, device modelling, and PV scale-up. | 第 15 屆，於倫敦舉行；主題涵蓋混合型／有機太陽能電池、穩定性、元件模擬與太陽光電放大量產。 |
