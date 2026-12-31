// 由 `uv run lct-web optimize` 產生，請勿手動修改
window.INSTRUMENTS = [
 {
  "id": "Part I",
  "title": "Optical &amp; Optoelectronic Analysis",
  "short": "Optical",
  "color": "rose",
  "items": [
   {
    "id": "i1",
    "name": "Solar Simulator",
    "alt": "Solar Simulator",
    "model": "AM 1.5G Standard",
    "tags": [
     "PV Performance",
     "IV Curve",
     "Light Soaking"
    ],
    "summary": "Full-spectrum AM 1.5G simulation for photovoltaic device evaluation. Extracts J<sub>sc</sub>, V<sub>oc</sub>, Fill Factor, and PCE; supports light-soaking stability tests.",
    "cover": "images/instrument/sim-1",
    "photos": [
     "images/instrument/sim-1",
     "images/instrument/sim-2"
    ],
    "detail": "Our solar simulator provides the industry-standard AM 1.5G full-spectrum illumination (100 mW/cm²) for accurate photovoltaic device characterisation. The system measures current-voltage (J-V) characteristics under controlled illumination, extracting key device parameters including short-circuit current density (J<sub>sc</sub>), open-circuit voltage (V<sub>oc</sub>), fill factor (FF), and power conversion efficiency (PCE). Light-soaking protocols enable operational stability assessment under continuous illumination, critical for perovskite solar cell research.",
    "specs": [
     {
      "label": "Spectrum",
      "value": "AM 1.5G"
     },
     {
      "label": "Irradiance",
      "value": "100 mW/cm²"
     },
     {
      "label": "Area",
      "value": "Up to 20×20 cm"
     },
     {
      "label": "Parameters",
      "value": "Jsc, Voc, FF, PCE"
     }
    ],
    "name_zh": "太陽光模擬器",
    "summary_zh": "全光譜 AM 1.5G 模擬光源，用於太陽能元件效能評估。可量測 J<sub>sc</sub>、V<sub>oc</sub>、填充因子（FF）與 PCE，並支援光照穩定性（light soaking）測試。",
    "detail_zh": "太陽光模擬器提供業界標準的 AM 1.5G 全光譜照明（100 mW/cm²），可準確量測太陽能元件特性。系統在受控的光照條件下量測電流－電壓（J-V）曲線，取得短路電流密度（J<sub>sc</sub>）、開路電壓（V<sub>oc</sub>）、填充因子（FF）與光電轉換效率（PCE）等關鍵參數。搭配 light-soaking 測試流程，可評估元件在連續照光下的操作穩定性，是鈣鈦礦太陽能電池研究不可或缺的量測。"
   },
   {
    "id": "i2",
    "name": "PD-QE System",
    "alt": "PD-QE System",
    "model": "300–1100 nm",
    "tags": [
     "EQE",
     "Dark I-V",
     "Noise Analysis"
    ],
    "summary": "Spectral response measurement from 300–1100 nm. Dark I-V extraction, flicker/Johnson/shot noise analysis, and J<sub>sc</sub> cross-verification with Solar Simulator.",
    "cover": "images/instrument/pd-1",
    "photos": [
     "images/instrument/pd-1",
     "images/instrument/pd-2",
     "images/instrument/pd-3"
    ],
    "detail": "The photodetector quantum efficiency (PD-QE) system measures the external quantum efficiency (EQE) of solar cells and photodetectors with spectral resolution from 300 to 1100 nm. Dark I-V measurements characterise device behaviour without illumination, extracting diode ideality factor, shunt resistance, and series resistance. The integrated noise analysis module resolves flicker (1/f), Johnson, and shot noise contributions—essential for high-performance photodetector characterisation. Integrated J<sub>sc</sub> from EQE is cross-verified with solar simulator data.",
    "specs": [
     {
      "label": "Wavelength",
      "value": "300–1100 nm"
     },
     {
      "label": "Measurement",
      "value": "EQE, Dark I-V"
     },
     {
      "label": "Noise Types",
      "value": "Flicker, Johnson, Shot"
     },
     {
      "label": "Output",
      "value": "Integrated Jsc"
     }
    ],
    "name_zh": "量子效率量測系統（PD-QE）",
    "summary_zh": "300–1100 nm 光譜響應量測。可量測暗電流 I-V、分析閃爍／Johnson／散粒雜訊，並與太陽光模擬器交叉驗證 J<sub>sc</sub>。",
    "detail_zh": "PD-QE 系統以 300 至 1100 nm 的光譜解析度量測太陽能電池與光偵測器的外部量子效率（EQE）。暗電流 I-V 量測可在無光照下分析元件行為，取得二極體理想因子、並聯電阻與串聯電阻。內建的雜訊分析模組可分離閃爍雜訊（1/f）、Johnson 雜訊與散粒雜訊，是高效能光偵測器特性分析的關鍵。由 EQE 積分得到的 J<sub>sc</sub> 也會與太陽光模擬器的數據交叉驗證。"
   },
   {
    "id": "i3",
    "name": "In-situ PL (300–1050 nm)",
    "alt": "In-situ PL (300–1050 nm)",
    "model": "Microsecond resolution",
    "tags": [
     "In-situ PL",
     "Peak Shift",
     "Composition Mapping"
    ],
    "summary": "Microsecond time-resolution photoluminescence with full time-dependent spectra. Maps composition variations in mixed-halide perovskite films via peak shift analysis.",
    "cover": "images/instrument/insitu-1",
    "photos": [
     "images/instrument/insitu-1",
     "images/instrument/insitu-2",
     "images/instrument/insitu-3"
    ],
    "detail": "This in-situ photoluminescence system offers microsecond-level time resolution with full spectral acquisition across 300–1050 nm. It enables real-time monitoring of photoluminescence dynamics during device operation, annealing, or degradation. Peak shift analysis maps composition gradients and halide distribution in mixed-halide perovskite films—directly correlating optoelectronic quality with film composition. Time-resolved measurements reveal charge-carrier lifetime and recombination mechanisms.",
    "specs": [
     {
      "label": "Wavelength",
      "value": "300–1050 nm"
     },
     {
      "label": "Time Resolution",
      "value": "Microsecond"
     },
     {
      "label": "Modes",
      "value": "CW, In-situ, Time-resolved"
     },
     {
      "label": "Application",
      "value": "Film composition mapping"
     }
    ],
    "name_zh": "原位螢光光譜（300–1050 nm）",
    "summary_zh": "微秒級時間解析的螢光量測，可取得完整的時間變化光譜。透過峰位移分析，描繪混合鹵素鈣鈦礦薄膜的組成變化。",
    "detail_zh": "這套原位螢光（PL）系統具微秒級時間解析度，可在 300–1050 nm 範圍取得完整光譜，即時監測元件操作、退火或劣化過程中的螢光變化。峰位移分析可描繪混合鹵素鈣鈦礦薄膜的組成梯度與鹵素分布，直接連結光電品質與薄膜組成；時間解析量測則可得到載子壽命與復合機制。"
   },
   {
    "id": "i4",
    "name": "QFLS Mapper",
    "alt": "QFLS Mapper",
    "model": "ENLITECH QFLS-Mapper",
    "tags": [
     "QFLS",
     "iVoc",
     "PL Mapping",
     "Pseudo J–V"
    ],
    "summary": "600–1100 nm in-situ PL for real-time crystallization and degradation monitoring. Large-area PL mapping for film uniformity; quasi-Fermi level splitting and pseudo J–V analysis.",
    "cover": "images/instrument/qfls-1",
    "photos": [
     "images/instrument/qfls-1",
     "images/instrument/qfls-2",
     "images/instrument/qfls-3"
    ],
    "detail": "The QFLS Mapper (ENLITECH) operates from 600–1100 nm and combines in-situ PL with quasi-Fermi level splitting (QFLS) analysis—a critical parameter linking optical properties to device efficiency. Large-area PL mapping scans cm²-scale films for spatial uniformity, identifying inhomogeneities at the sub-mm level. The iVoc and Pseudo J-V analysis predicts the theoretical efficiency limit of a device by excluding series resistance effects, using PLQY and QFLS data. Essential for diagnosing losses in perovskite and organic solar cells.",
    "specs": [
     {
      "label": "Wavelength",
      "value": "600–1100 nm"
     },
     {
      "label": "Mapping Area",
      "value": "Large-area cm² scale"
     },
     {
      "label": "Analysis",
      "value": "QFLS, iVoc, Pseudo J-V"
     },
     {
      "label": "Metrics",
      "value": "PLQY, QFLS, spatial uniformity"
     }
    ],
    "name_zh": "準費米能階分裂影像系統（QFLS Mapper）",
    "summary_zh": "600–1100 nm 原位螢光，即時監測結晶與劣化過程。大面積螢光影像檢視薄膜均勻性，並可分析準費米能階分裂（QFLS）與 pseudo J–V。",
    "detail_zh": "QFLS Mapper（ENLITECH）的量測範圍為 600–1100 nm，結合原位螢光與準費米能階分裂（QFLS）分析──QFLS 是連結光學特性與元件效率的關鍵參數。大面積螢光影像可掃描 cm² 等級的薄膜，檢視空間均勻性，找出次毫米等級的不均勻處。iVoc 與 pseudo J-V 分析利用 PLQY 與 QFLS 數據，在排除串聯電阻影響下預測元件的理論效率上限，是診斷鈣鈦礦與有機太陽能電池損失的重要工具。"
   },
   {
    "id": "i5",
    "name": "UV-Vis Spectrophotometer",
    "alt": "UV-Vis Spectrophotometer",
    "model": "180–1100 nm",
    "tags": [
     "Absorption",
     "Bandgap",
     "Tauc Plot",
     "Transmittance"
    ],
    "summary": "Transmittance, reflectance, and absorbance of solutions, thin films, and pressed powder pellets. Direct/indirect bandgap extraction via Tauc plots.",
    "cover": "images/instrument/uv-1",
    "photos": [
     "images/instrument/uv-1",
     "images/instrument/uv-2",
     "images/instrument/uv-3"
    ],
    "detail": "Our UV-Vis spectrophotometer covers 180–1100 nm and accommodates solutions, thin films, and pressed powder pellets. It measures optical transmittance, reflectance, and absorbance simultaneously, enabling complete optical characterisation of absorber and transport layers. Direct and indirect bandgaps are extracted via Tauc plots from the absorption edge. Integrating sphere attachments allow measurement of highly scattering and diffuse samples—critical for analysing nanoparticle suspensions and rough perovskite films.",
    "specs": [
     {
      "label": "Wavelength",
      "value": "180–1100 nm"
     },
     {
      "label": "Sample Forms",
      "value": "Solution, Film, Pellet"
     },
     {
      "label": "Measurements",
      "value": "T, R, A"
     },
     {
      "label": "Bandgap",
      "value": "Direct &amp; indirect via Tauc"
     }
    ],
    "name_zh": "紫外光－可見光分光光譜儀",
    "summary_zh": "量測溶液、薄膜與粉末壓錠的穿透率、反射率與吸收度，並以 Tauc plot 求得直接／間接能隙。",
    "detail_zh": "UV-Vis 分光光譜儀的量測範圍為 180–1100 nm，可量測溶液、薄膜與粉末壓錠，同時取得穿透率、反射率與吸收度，完整分析吸光層與傳輸層的光學特性；並由吸收邊緣以 Tauc plot 求得直接與間接能隙。搭配積分球可量測高散射與漫射樣品，對分析奈米粒子懸浮液與表面粗糙的鈣鈦礦薄膜十分重要。"
   },
   {
    "id": "i6",
    "name": "Kelvin Probe (APS04)",
    "alt": "Kelvin Probe (APS04)",
    "model": "KP Technology APS04",
    "tags": [
     "Work Function",
     "CPD",
     "Energy Level",
     "Heterojunction"
    ],
    "summary": "UV light source (3.4–9.0 eV). Measures work function, contact potential difference (CPD), and surface potential mapping. Studies energy-level alignment at heterojunctions.",
    "cover": "images/instrument/kp-1",
    "photos": [
     "images/instrument/kp-2",
     "images/instrument/kp-3",
     "images/instrument/kp-4"
    ],
    "detail": "The KP Technology APS04 uses UV light (3.4–9.0 eV) to measure absolute work function and contact potential difference (CPD) with sub-meV resolution. Surface potential maps reveal local variations in Fermi level alignment—critical for understanding charge extraction and recombination at interfaces. Interface alignment studies at heterojunctions (ETL/perovskite, perovskite/HTL) guide layer optimisation for high-efficiency devices. Combined with photoelectron spectroscopy, it provides a complete picture of the device energy landscape.",
    "specs": [
     {
      "label": "Light Source",
      "value": "UV 3.4–9.0 eV"
     },
     {
      "label": "Measurement",
      "value": "Work function, CPD"
     },
     {
      "label": "Model",
      "value": "KP Technology APS04"
     },
     {
      "label": "Application",
      "value": "Interface energy alignment"
     }
    ],
    "name_zh": "克爾文探針（APS04）",
    "summary_zh": "UV 光源（3.4–9.0 eV）。量測功函數、接觸電位差（CPD）與表面電位分布，研究異質接面的能階對齊。",
    "detail_zh": "KP Technology APS04 使用 UV 光源（3.4–9.0 eV），以次 meV 解析度量測絕對功函數與接觸電位差（CPD）。表面電位分布圖可呈現費米能階的局部變化，有助理解介面的電荷萃取與復合。異質接面（ETL／鈣鈦礦、鈣鈦礦／HTL）的能階對齊研究，可指引高效率元件各層的優化；搭配光電子能譜，可完整描繪元件的能階分布。"
   }
  ],
  "title_zh": "光學與光電分析"
 },
 {
  "id": "Part II",
  "title": "Electrochemical Measurements",
  "short": "Electrochemical",
  "color": "teal",
  "items": [
   {
    "id": "i7",
    "name": "Autolab Potentiostat",
    "alt": "Autolab Potentiostat",
    "model": "Modular Spectroelectrochemistry",
    "tags": [
     "CV",
     "EIS",
     "Galvanostatic",
     "Spectroelectrochemistry"
    ],
    "summary": "Cyclic voltammetry (CV) for electrochemical mechanisms and kinetics. EIS for interfacial resistance and charge-transfer efficiency. Long-term galvanostatic battery cycling.",
    "cover": "images/instrument/autolab-1",
    "photos": [
     "images/instrument/autolab-1",
     "images/instrument/autolab-2",
     "images/instrument/autolab-3"
    ],
    "detail": "The Autolab modular potentiostat/galvanostat performs a full suite of electrochemical measurements. Cyclic voltammetry (CV) investigates redox mechanisms, kinetics, and frontier orbital energies of organic semiconductors. Electrochemical impedance spectroscopy (EIS) resolves interfacial resistance, charge-transfer efficiency, and recombination time constants. Galvanostatic cycling enables long-term battery and supercapacitor stability monitoring. The spectroelectrochemistry module allows simultaneous optical and electrochemical measurements—ideal for in-situ monitoring of film colour change and doping state.",
    "specs": [
     {
      "label": "Techniques",
      "value": "CV, EIS, Galvanostatic"
     },
     {
      "label": "Module",
      "value": "Spectroelectrochemistry"
     },
     {
      "label": "Frequency Range",
      "value": "10 µHz – 1 MHz (EIS)"
     },
     {
      "label": "Application",
      "value": "HOMO/LUMO, stability"
     }
    ],
    "name_zh": "Autolab 電化學工作站",
    "summary_zh": "循環伏安法（CV）研究電化學機制與動力學；EIS 分析介面阻抗與電荷轉移效率；並可進行長時間定電流電池循環測試。",
    "detail_zh": "Autolab 模組化恆電位儀／恆電流儀可進行完整的電化學量測。循環伏安法（CV）用於研究有機半導體的氧化還原機制、動力學與前緣軌域能階；電化學阻抗頻譜（EIS）可解析介面阻抗、電荷轉移效率與復合時間常數；定電流循環可長期監測電池與超級電容的穩定性。光譜電化學模組可同時進行光學與電化學量測，適合原位監測薄膜顏色與摻雜狀態的變化。"
   },
   {
    "id": "i8",
    "name": "Fluxim Paios",
    "alt": "Fluxim Paios",
    "model": "All-in-one Characterization",
    "tags": [
     "TPV",
     "TPC",
     "CELIV",
     "EIS",
     "Mott-Schottky"
    ],
    "summary": "Transient photovoltage/current (TPV/TPC) for carrier lifetime. CELIV for mobility measurement. EIS for interfacial resistance. Mott-Schottky for built-in potential analysis.",
    "cover": "images/instrument/paios-1",
    "photos": [
     "images/instrument/paios-1",
     "images/instrument/paios-2",
     "images/instrument/paios-3"
    ],
    "detail": "The Fluxim Paios is an all-in-one optoelectronic characterisation platform combining transient and steady-state electrical measurements. Transient photovoltage (TPV) and transient photocurrent (TPC) measurements determine charge-carrier lifetime and extraction dynamics. CELIV (Charge Extraction by Linearly Increasing Voltage) quantifies charge-carrier concentration and mobility. EIS determines interfacial resistance and recombination. Mott-Schottky analysis extracts the built-in potential of perovskite solar cells—a key parameter for understanding open-circuit voltage losses.",
    "specs": [
     {
      "label": "Techniques",
      "value": "TPV, TPC, CELIV, EIS"
     },
     {
      "label": "Analysis",
      "value": "Mott-Schottky, mobility"
     },
     {
      "label": "Platform",
      "value": "Fluxim Paios"
     },
     {
      "label": "Output",
      "value": "τ, μ, Vbi, Rint"
     }
    ],
    "name_zh": "Fluxim Paios 光電特性分析平台",
    "summary_zh": "瞬態光電壓／光電流（TPV／TPC）量測載子壽命；CELIV 量測遷移率；EIS 分析介面阻抗；Mott-Schottky 分析內建電位。",
    "detail_zh": "Fluxim Paios 是整合瞬態與穩態電性量測的光電特性分析平台。瞬態光電壓（TPV）與瞬態光電流（TPC）可得到載子壽命與萃取動態；CELIV（線性增壓電荷萃取）可量化載子濃度與遷移率；EIS 用於分析介面阻抗與復合；Mott-Schottky 分析可求得鈣鈦礦太陽能電池的內建電位，是理解開路電壓損失的關鍵參數。"
   }
  ],
  "title_zh": "電化學量測"
 },
 {
  "id": "Part III",
  "title": "Large-Area Manufacturing",
  "short": "Fabrication",
  "color": "tuscany",
  "items": [
   {
    "id": "i9",
    "name": "Blade Coating",
    "alt": "Blade Coating",
    "model": "Large-Area Deposition",
    "tags": [
     "Large-Area",
     "Film Deposition",
     "&gt;100 cm²"
    ],
    "summary": "High-throughput blade coating for large-area thin-film deposition over areas exceeding 100 cm². Deposits uniform films at controlled speeds and blade gaps for scalable solar cell fabrication.",
    "cover": "images/instrument/blade-coater",
    "photos": [],
    "detail": "",
    "specs": [],
    "name_zh": "刮刀塗佈機",
    "summary_zh": "高產能刮刀塗佈，可在超過 100 cm² 的面積上沉積薄膜。以受控的速度與刮刀間隙塗佈均勻薄膜，用於可放大的太陽能電池製程。"
   },
   {
    "id": "i10",
    "name": "Vacuum Crystallization Chamber",
    "alt": "Vacuum Crystallization Chamber",
    "model": "Vacuum Environment",
    "tags": [
     "Crystallization",
     "Film Morphology",
     "Perovskite"
    ],
    "summary": "Vacuum crystallization chamber for film morphology control. Controls solvent evaporation kinetics, enabling high-quality crystallisation of perovskite absorber and charge-transport layers.",
    "cover": "images/instrument/vacuum-device",
    "photos": [],
    "detail": "",
    "specs": [],
    "name_zh": "真空結晶腔體",
    "summary_zh": "用於控制薄膜形貌的真空結晶腔體。透過控制溶劑揮發速率，讓鈣鈦礦吸光層與電荷傳輸層形成高品質結晶。"
   },
   {
    "id": "i11",
    "name": "Evaporator",
    "alt": "Evaporator",
    "model": "Thermal Evaporation System",
    "tags": [
     "Thermal Evaporation",
     "Metal Contacts",
     "Organic Layers"
    ],
    "summary": "Thermal evaporator for metal contacts (Cu, Cr, Ag, Au) and organic functional layers (C<sub>60</sub>, BCP, MoO<sub>3</sub>) for complete perovskite and organic solar cell fabrication.",
    "cover": "images/instrument/s-6955011",
    "photos": [
     "images/instrument/s-6955011"
    ],
    "detail": "Our thermal evaporator deposits metal contacts and functional layers for complete perovskite and organic solar cell fabrication. Metal sources include Cu, Cr, Ag, and Au for top electrodes and buffer layers. Organic material evaporation covers C<sub>60</sub>, BCP, and MoO<sub>3</sub> for electron and hole transport layers. The system supports multi-source co-evaporation and substrate heating for optimised film quality.",
    "specs": [
     {
      "label": "Metals",
      "value": "Cu, Cr, Ag, Au"
     },
     {
      "label": "Organics",
      "value": "C₆₀, BCP, MoO₃"
     },
     {
      "label": "Base Pressure",
      "value": "&lt;10⁻⁶ Torr"
     },
     {
      "label": "Substrate",
      "value": "Heating supported"
     }
    ],
    "name_zh": "熱蒸鍍機",
    "summary_zh": "熱蒸鍍金屬電極（Cu、Cr、Ag、Au）與有機功能層（C<sub>60</sub>、BCP、MoO<sub>3</sub>），完成鈣鈦礦與有機太陽能電池的製作。",
    "detail_zh": "熱蒸鍍機用於沉積金屬電極與功能層，完成鈣鈦礦與有機太陽能電池的製作。金屬來源包含 Cu、Cr、Ag 與 Au，用於上電極與緩衝層；有機材料蒸鍍包含 C<sub>60</sub>、BCP 與 MoO<sub>3</sub>，作為電子與電洞傳輸層。系統支援多源共蒸鍍與基板加熱，以優化薄膜品質。"
   },
   {
    "id": "i12",
    "name": "Glove Box",
    "alt": "Glove Box",
    "model": "Inert Atmosphere System",
    "tags": [
     "Inert Atmosphere",
     "N₂",
     "Device Fabrication"
    ],
    "summary": "Nitrogen-filled glove box providing an inert atmosphere for moisture- and oxygen-sensitive material processing. Essential for perovskite solar cell and organic photovoltaic fabrication.",
    "cover": "images/instrument/glove-box-1",
    "photos": [
     "images/instrument/glove-box-1",
     "images/instrument/glove-box-2",
     "images/instrument/glove-box-3"
    ],
    "detail": "Nitrogen-filled glove box providing an inert atmosphere with &lt;1 ppm O₂ and H₂O for moisture- and oxygen-sensitive material processing. Essential for perovskite solar cell and organic photovoltaic fabrication, enabling spin-coating, annealing, and encapsulation in a controlled environment. The integrated solvent management and purification system maintains inert conditions during extended fabrication runs.",
    "specs": [
     {
      "label": "Atmosphere",
      "value": "N₂ inert"
     },
     {
      "label": "O₂/H₂O",
      "value": "&lt;1 ppm each"
     },
     {
      "label": "Applications",
      "value": "Spin-coating, annealing"
     },
     {
      "label": "Feature",
      "value": "Encapsulation station"
     }
    ],
    "name_zh": "手套箱",
    "summary_zh": "充填氮氣的手套箱，提供惰性環境處理對水氣與氧氣敏感的材料，是鈣鈦礦與有機太陽能電池製程的必備設備。",
    "detail_zh": "充填氮氣的手套箱，O₂ 與 H₂O 濃度皆低於 1 ppm，提供惰性環境處理對水氣與氧氣敏感的材料。鈣鈦礦與有機太陽能電池的旋轉塗佈、退火與封裝都能在受控環境中完成；整合的溶劑管理與純化系統，可在長時間製程中維持惰性條件。"
   },
   {
    "id": "i13",
    "name": "3D Printer",
    "alt": "3D Printer",
    "model": "Rapid Prototyping",
    "tags": [
     "Rapid Prototyping",
     "Custom Parts",
     "Lab Fixtures"
    ],
    "summary": "3D printing for rapid prototyping of custom lab fixtures, device holders, and experimental setups. Enables fast iteration of custom components for experimental apparatus.",
    "cover": "images/instrument/3d-1",
    "photos": [
     "images/instrument/3d-1",
     "images/instrument/3d-2",
     "images/instrument/3d-3"
    ],
    "detail": "3D printing enables rapid prototyping of custom lab fixtures, device holders, photomasks, and experimental setups. Eliminates lead times for one-off parts and enables fast design iteration. Custom components include substrate holders, shadow masks, solution dispensers, and measurement jigs tailored to specific experimental requirements.",
    "specs": [
     {
      "label": "Technology",
      "value": "FDM / Resin"
     },
     {
      "label": "Resolution",
      "value": "Up to 50 µm"
     },
     {
      "label": "Materials",
      "value": "PLA, ABS, PETG, Resin"
     },
     {
      "label": "Build Volume",
      "value": "Custom fixtures &amp; masks"
     }
    ],
    "name_zh": "3D 列印機",
    "summary_zh": "3D 列印快速製作客製化的實驗治具、元件載台與實驗裝置，加快實驗設備零件的設計迭代。",
    "detail_zh": "3D 列印可快速製作客製化的實驗治具、元件載台、光罩與實驗裝置，省去單件零件的等待時間，加快設計迭代。客製零件包含基板載台、遮罩（shadow mask）、溶液分注器與量測治具，依實驗需求量身打造。"
   }
  ],
  "title_zh": "大面積製程"
 }
];
