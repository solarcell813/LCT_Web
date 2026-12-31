/* ════════════════════════════════════════════
   中英切換 — i18n.js（2026-12-18 起，所有頁面在 <head> 載入）

   - 語言：localStorage 'lct-lang'；沒選過就看瀏覽器語言（zh 開頭 → 中文，其他 → 英文）
   - 切換：右上角按鈕，存檔後重新整理頁面
   - 頁面上的固定文字：英文原文 → 查下方 DICT，找到就換成中文（比對前會合併空白）
       * 沒有子元素的元素比對文字；有子元素（<br>、<em>…）的比對 innerHTML
       * 加 data-i18n-skip 的區塊整塊不翻（例：成員卡片、論文列表）
   - 說明檔的資料（news.js 等）：有 *_zh 欄位就用中文，沒有就顯示英文 → LCT.pick(物件, '欄位')
   - 人名、職稱、論文、期刊、儀器型號與規格維持英文，不放進 DICT
   - 新增中文：在 DICT 加一行「'英文原文': '中文'」即可
════════════════════════════════════════════ */
(function () {
  var KEY = 'lct-lang';
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch (e) {}
  var lang = saved === 'zh' || saved === 'en' ? saved
    : ((navigator.language || '').toLowerCase().indexOf('zh') === 0 ? 'zh' : 'en');
  var zh = lang === 'zh';

  var root = document.documentElement;
  root.lang = zh ? 'zh-Hant' : 'en';
  root.classList.add('lang-' + lang);

  if (zh) {
    // 翻譯完成前先隱藏內容，避免英文閃一下；1.5 秒保底
    root.classList.add('i18n-pending');
    var st = document.createElement('style');
    st.textContent = 'html.i18n-pending body{visibility:hidden}';
    document.head.appendChild(st);
    setTimeout(function () { root.classList.remove('i18n-pending'); }, 1500);
    var fl = document.createElement('link');
    fl.rel = 'stylesheet';
    fl.href = 'https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@400;600&display=swap';
    document.head.appendChild(fl);
  }

  // ── 字典：英文原文 → 中文 ─────────────────────────
  var DICT = {
    // 共用：導覽列、頁尾
    'Home': '首頁',
    'Team': '研究團隊',
    'Instruments': '儀器設備',
    'Publications': '論文發表',
    'News': '最新消息',
    'Activities': '實驗室活動',
    'Contact': '聯絡我們',
    'Pages': '頁面',
    'Research': '研究領域',
    'Optoelectronic Materials and Photochemistry<br>National Chung Hsing University': '光電材料與光化學<br>國立中興大學',
    '145 Xingda Rd., South District<br>Taichung 40227, Taiwan': '40227 臺中市南區興大路 145 號',
    'Perovskite Solar Cells': '鈣鈦礦太陽能電池',
    'Organic Photovoltaics': '有機太陽能電池',
    'Large-Area Fabrication': '大面積製程',
    'Photophysical Characterisation': '光物理特性分析',
    'Advancing photovoltaic science': '推進太陽光電科學',

    // 分頁標題
    "Chieh-Ting Lin's Lab 林玠廷實驗室 — Perovskite & Organic Solar Cells, NCHU": "林玠廷實驗室 Chieh-Ting Lin's Lab — 鈣鈦礦與有機太陽能電池，國立中興大學",
    "Team — Chieh-Ting Lin's Lab": "研究團隊 — Chieh-Ting Lin's Lab",
    "Instruments — Chieh-Ting Lin's Lab": "儀器設備 — Chieh-Ting Lin's Lab",
    "Publications — Chieh-Ting Lin's Lab": "論文發表 — Chieh-Ting Lin's Lab",
    "News — Chieh-Ting Lin's Lab": "最新消息 — Chieh-Ting Lin's Lab",
    "Activities — Chieh-Ting Lin's Lab": "實驗室活動 — Chieh-Ting Lin's Lab",
    "Contact — Chieh-Ting Lin's Lab": "聯絡我們 — Chieh-Ting Lin's Lab",

    // 首頁
    'National Chung Hsing University<br>Department of Chemical Engineering': '國立中興大學<br>化學工程學系',
    'Optoelectronic Materials and Photochemistry': '光電材料與光化學',
    'We investigate next-generation photovoltaics—perovskite and organic solar cells— with a focus on stability, efficiency, and scalable device fabrication.':
      '我們研究新世代太陽光電──鈣鈦礦與有機太陽能電池，聚焦於元件的穩定性、效率，以及可放大量產的製程。',
    'Our Research': '研究成果',
    'Meet the Team': '認識成員',
    'Scroll': '向下捲動',
    'ABX₃ Perovskite Structure': 'ABX₃ 鈣鈦礦結構',
    'ABX₃ Perovskite · Unit Cell': 'ABX₃ 鈣鈦礦 · 單位晶胞',
    'A-site cation — large-radius ion (Cs⁺, MA⁺, FA⁺) filling the cavity between octahedra':
      'A 位陽離子──大半徑離子（Cs⁺、MA⁺、FA⁺），填在八面體之間的空隙',
    'B-site cation — metal ion (Pb²⁺, Sn²⁺) at the octahedron centre, sets the optical bandgap':
      'B 位陽離子──金屬離子（Pb²⁺、Sn²⁺），位於八面體中心，決定光學能隙',
    'X-site anion — halide (I⁻, Br⁻, Cl⁻) at the octahedron corners, tunes colour & band structure':
      'X 位陰離子──鹵素離子（I⁻、Br⁻、Cl⁻），位於八面體頂點，調整顏色與能帶結構',
    'What We Study': '研究主題',
    'Field of Study': '研究領域',
    '↺ Reset': '↺ 重設',
    'Core material platform — high-efficiency ABX₃ perovskite optoelectronics': '核心材料平台──高效率 ABX₃ 鈣鈦礦光電元件',
    'Organic photovoltaics — flexible, lightweight, solution-processable': '有機太陽能電池──可撓、輕量、可溶液製程',
    'Perovskite solar cells — certified efficiency beyond 26%': '鈣鈦礦太陽能電池──認證效率超過 26%',
    'High-sensitivity photodetectors for imaging and sensing applications': '高靈敏度光偵測器，應用於影像與感測',
    'Photocatalytic hydrogen generation for clean energy production': '光催化產氫，生產潔淨能源',
    'Underwater photoelectronics for optical sensing and communication': '水下光電元件，應用於光學感測與通訊',
    'Perovskite / organic tandem solar cells exceeding single-junction limits': '鈣鈦礦／有機疊層太陽能電池，突破單接面效率極限',
    'Lunar agriculture lighting — photovoltaics for space exploration': '月球農業照明──服務太空探索的太陽光電',
    'About the Lab': '關於實驗室',
    'Explore Our Work': '探索我們的工作',
    "From peer-reviewed publications to state-of-the-art instruments, from a passionate team of researchers to a vibrant lab culture— explore the different dimensions of Chieh-Ting Lin's Lab below.":
      "從同儕審查的論文到先進的儀器設備，從充滿熱忱的研究團隊到活躍的實驗室文化──在下方認識 Chieh-Ting Lin's Lab 的各個面向。",
    'Members': '成員',
    "Our findings are published in leading peer-reviewed journals, covering material science, device physics, and optoelectronics. These publications stand as a testament to our team's expertise and commitment to scientific excellence.":
      '我們的研究成果發表於各領域頂尖的同儕審查期刊，涵蓋材料科學、元件物理與光電領域，展現團隊的專業與對卓越科學的堅持。',
    'Our team is composed of passionate researchers and engineers, united by a shared drive to push the boundaries of material synthesis and device performance. We welcome talent at every stage.':
      '團隊由充滿熱忱的研究人員與工程師組成，共同致力於突破材料合成與元件效能的極限。歡迎各階段的人才加入。',
    'We regularly organise lab gatherings, engage in international student exchanges, and attend leading academic conferences worldwide—creating a vibrant platform for intellectual exchange and collaboration.':
      '我們定期舉辦實驗室聚會、參與國際學生交流，並出席世界各地的重要學術會議，打造活躍的知識交流與合作平台。',
    'Our laboratory is equipped with advanced characterisation tools and fabrication facilities tailored for perovskite research, supporting high-precision data collection and experimental validation.':
      '實驗室配備專為鈣鈦礦研究建置的先進量測儀器與製程設備，支援高精度的數據量測與實驗驗證。',
    'View Publications': '查看論文',
    'See Activities': '查看活動',
    'View Instruments': '查看儀器',
    'Selected Work': '代表著作',
    'Publication': '論文',
    'Award': '獲獎',
    'Media': '媒體',
    'Event': '活動',
    'All Publications →': '所有論文 →',

    // 研究團隊
    'Our Team': '研究團隊',
    'A multidisciplinary group of researchers united by curiosity and a drive to advance solar energy science.':
      '一群跨領域的研究者，因好奇心與推動太陽能科學的熱忱而聚在一起。',
    'Principal Investigator': '指導教授',
    'Education': '學歷',
    'Biography': '簡歷',
    'Lin received his B.Sc. from National Cheng Kung University in Taiwan, with exchange programs at Temple University (U.S.) and Osaka University (Japan). He completed his MRes and Ph.D. under Prof. Martyn McLachlan and Prof. James Durrant at Imperial College London, focusing on perovskite solar cell stability and photophysical characterisation. He subsequently worked on stable organic photocathodes as a Research Associate at ICL, before moving to GIST (Korea) to develop large-scale perovskite and organic solar cells. He is now an Assistant Professor at NCHU.':
      'Chieh-Ting Lin 教授畢業於國立成功大學，大學期間曾至美國 Temple University 與日本大阪大學交換。之後在英國倫敦帝國學院（Imperial College London）跟隨 Prof. Martyn McLachlan 與 Prof. James Durrant 完成碩士（MRes）與博士學位，研究鈣鈦礦太陽能電池的穩定性與光物理特性。畢業後留在帝國學院擔任博士後研究員，研究穩定的有機光陰極，隨後前往韓國光州科學技術院（GIST）開發大面積鈣鈦礦與有機太陽能電池。現任國立中興大學化學工程學系助理教授。',
    'Current Members': '現任成員',
    'The Team': '團隊成員',
    'All': '全部',
    'Ph.D.': '博士生',
    'Master': '碩士生',
    'Undergraduate': '大學部',
    'Alumni': '校友',
    'Past Members': '歷屆成員',

    // 論文發表
    'Scholarly Output': '學術成果',

    // 最新消息
    'Updates': '動態',

    // 實驗室活動
    'Lab Culture': '實驗室生活',
    'Science thrives in community. Beyond the lab bench, we build bonds through shared meals, cultural exchange, and international collaboration.':
      '科學在群體中茁壯。實驗桌之外，我們透過聚餐、文化交流與國際合作凝聚彼此。',
    'Outings & Gatherings': '出遊與聚會',
    'International Exchange': '國際交流',
    'Visits Abroad': '出訪國外',
    'Conferences': '研討會',
    'We believe that a strong team is built outside the lab as much as inside it. From hotpot dinners to weekend hikes, our regular outings are a chance to recharge, celebrate milestones, and strengthen the friendships that make research enjoyable.':
      '我們相信，堅強的團隊不只在實驗室裡建立，也在實驗室外。從火鍋聚餐到週末健行，定期的出遊讓大家充電、慶祝重要時刻，也加深讓研究更有樂趣的情誼。',
    'Global Connections': '全球連結',
    'International Student Exchange': '國際學生交流',
    'We actively host visiting researchers and exchange students from partner institutions worldwide. These collaborations enrich our scientific culture, broaden research perspectives, and forge lasting international networks.':
      '我們積極接待來自世界各地合作機構的訪問學者與交換學生。這些合作豐富了我們的科學文化、拓展研究視野，並建立長久的國際網絡。',
    'Join Us as a Visiting Researcher': '以訪問學者身分加入我們',
    'Interested in a short-term visit or exchange? Check out the programme for more details on international exchange opportunities.':
      '對短期訪問或交流有興趣嗎？請參考計畫網站，了解更多國際交流機會。',
    'Visit the Programme →': '前往計畫網站 →',
    'Going Abroad': '走向國際',
    'International Visits': '國際參訪',
    'Our members travel to partner institutions abroad to tour their facilities, exchange ideas with fellow researchers, and lay the groundwork for future collaboration.':
      '成員們前往國外合作機構參觀設施、與當地研究人員交流想法，為未來的合作奠定基礎。',
    'International Presence': '國際舞台',
    'Conferences & Symposia': '研討會與學術會議',
    'Our group regularly presents at leading international conferences in photovoltaics, materials science, and electrochemistry — sharing our findings and engaging with the global research community.':
      '我們定期在太陽光電、材料科學與電化學領域的重要國際會議發表成果，與全球研究社群分享與交流。',
    'View Photos →': '查看照片 →',
    '▸ View Details': '▸ 查看詳情',

    // 儀器設備
    'Lab Facilities': '實驗室設備',
    'Our laboratory is equipped with a comprehensive suite of characterisation and fabrication tools spanning optical, electrochemical, and large-area manufacturing capabilities.':
      '實驗室配備完整的量測與製程設備，涵蓋光學、電化學與大面積製程。',
    '🔍 View Details →': '🔍 查看詳情 →',
    'Instrument Commission Service': '儀器委託服務',
    'Our instruments are available for external users from academia and industry. Please complete the online booking form to request access, and our team will respond within 2–3 business days to confirm availability and scheduling.':
      '本實驗室儀器開放學術界與產業界的外部使用者申請。請填寫線上預約表單，我們會在 2–3 個工作天內回覆，確認可用時段與排程。',
    '* Priority access for NCHU affiliates. External requests subject to availability.': '* 中興大學校內使用者優先；校外申請視儀器空檔安排。',
    'Request Instrument Access →': '申請使用儀器 →',

    // 聯絡我們
    'Get In Touch': '與我們聯繫',
    'Address': '地址',
    'Department of Chemical Engineering': '化學工程學系',
    'National Chung Hsing University<br>145 Xingda Rd., South District<br>Taichung 40227, Taiwan': '國立中興大學<br>40227 臺中市南區興大路 145 號',
    'Phone': '電話',
    'Email': '電子郵件',
    'Office Hours': '會面時間',
    'By Appointment': '採預約制',
    'Please email in advance to schedule a meeting.': '請事先以電子郵件預約會面時間。'
  };

  function norm(s) { return String(s).replace(/\s+/g, ' ').trim(); }
  var D = {};
  for (var k in DICT) D[norm(k)] = DICT[k];

  function t(s) {
    if (!zh) return s;
    var v = D[norm(s)];
    return v == null ? s : v;
  }

  // 說明檔資料：有中文欄位（xxx_zh）就用中文
  function pick(o, k) {
    if (!o) return '';
    return zh && o[k + '_zh'] ? o[k + '_zh'] : (o[k] == null ? '' : o[k]);
  }

  // 日期（optimize 產生的 {ym, long, short, year, key}）：中文顯示「2023 年 2 月」
  function date(d, fmt) {
    if (!d) return '';
    if (!zh || fmt === 'ym' || fmt === 'year') return d[fmt] || '';
    var m = /^(\d{4})(?:-(\d{2}))?$/.exec(d.key || '');
    if (!m) return d[fmt] || '';
    return m[2] ? m[1] + ' 年 ' + (+m[2]) + ' 月' : m[1] + ' 年';
  }

  var SKIP = { SCRIPT: 1, STYLE: 1, SVG: 1, svg: 1, NOSCRIPT: 1, TEXTAREA: 1, IFRAME: 1 };
  function walk(el) {
    if (SKIP[el.tagName] || el.hasAttribute('data-i18n-skip')) return;
    var key = norm(el.children.length ? el.innerHTML : el.textContent);
    if (key && D.hasOwnProperty(key)) { el.innerHTML = D[key]; return; }
    for (var c = el.firstElementChild; c; c = c.nextElementSibling) walk(c);
  }

  function addToggle() {
    var nav = document.querySelector('#navbar .nav-inner');
    if (!nav || nav.querySelector('.lang-toggle')) return;
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'lang-toggle';
    b.textContent = zh ? 'EN' : '中文';
    b.setAttribute('aria-label', zh ? 'Switch to English' : '切換為中文');
    b.title = b.getAttribute('aria-label');
    b.addEventListener('click', function () {
      try { localStorage.setItem(KEY, zh ? 'en' : 'zh'); } catch (e) {}
      location.reload();
    });
    nav.appendChild(b);
  }

  function apply() {
    addToggle();
    if (zh) {
      document.title = t(document.title);
      walk(document.body);
    }
    root.classList.remove('i18n-pending');
  }

  window.LCT = { lang: lang, zh: zh, t: t, pick: pick, date: date, apply: apply };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', apply);
  else apply();
}());
