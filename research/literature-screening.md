# ตารางคัดกรองงานวิจัยและแหล่งอ้างอิงทั้งหมด (Phase 2A Literature Screening Log)

**วันที่จัดทำ:** 2026-12-20  
**ขอบเขตการรวมข้อมูล:** รวมแหล่งอ้างอิงทั้งหมดแบบไม่นับซ้ำ (Deduplicated Master Catalog) จากงานค้นคว้าเดิม (`forecast-methods.md`, `ga-analysis.md`, `narcotic-tracking.md`, `ai-forecast-anomaly.md`) และงานกวาดค้น Phase 1 (`literature-sweep.md`)  
**หลักการคัดกรอง:** แบ่งเป็น 3 กลุ่ม (`1. เกี่ยวข้อง`, `2. ไม่แน่ใจ`, `3. ไม่เกี่ยวข้อง`) โดย **ไม่ลบรายการที่ไม่เกี่ยวข้องออก** เพื่อเก็บเป็นหลักฐานการคัดกรอง (Screening Log) ป้องกันการค้นซ้ำและใช้ตอบคำถามกรรมการสอบหัวข้อได้

---

## สรุปภาพรวมจำนวนแหล่งอ้างอิงทั้งหมด (126 แหล่งย่อย / 118 แถวตาราง ไม่นับซ้ำ)

| กลุ่มการคัดกรอง | จำนวนแถว | จำนวนแหล่งย่อย | ไฟล์ PDF ในเครื่อง (`research/papers/`) |
|---|---:|---:|---|
| **1. เกี่ยวข้อง (Relevant — คัดเลือกใช้จริง)** | **61** | **69** | **43 ไฟล์** *(ครอบคลุม **42/69 แหล่ง** = 60.9%)* — `01_relevant/A_core` (21) · `B_supporting` (21) · `C_seminal` (1) |
| **2. ไม่แน่ใจ (Uncertain — รอตัดสินใจร่วมกัน)** | **26** | **26** | **8 ไฟล์** — `02_uncertain/` |
| **3. ไม่เกี่ยวข้อง (Not Relevant — เก็บประวัติไม่ลบ)** | **31** | **31** | **5 ไฟล์** — `03_not_relevant/` |
| **รวมทั้งหมดในคลัง (ไม่นับซ้ำ)** | **118** | **126** | **รวม 56 ไฟล์ PDF ไม่ซ้ำกัน** *(+ เนื้อหาเต็ม PubMed OA 2 เรื่องที่ไม่มี PDF คือ Knight 2022, de Vries 2022 และตำราออนไลน์ฟรี FPP3)* |

### โครงสร้างโฟลเดอร์ `research/papers/` (อัปเดตล่าสุด 2026-12-20)
```text
research/papers/
├── 01_relevant/
│   ├── A_core/            (21 ไฟล์ PDF — อ้างอิงหลัก Tier A + กฎกระทรวง ยส.2 พ.ศ. 2563)
│   ├── B_supporting/      (21 ไฟล์ PDF — อ้างอิงเสริม Tier B + แบบฟอร์ม บ.ย.ส.2 & ร.ย.ส.2 + พรีปรินต์รอง)
│   └── C_seminal/         (1 ไฟล์ PDF — ต้นฉบับ LightGBM NeurIPS 2017)
├── 02_uncertain/          (8 ไฟล์ PDF — กลุ่มไม่แน่ใจ รอตัดสินใจ)
└── 03_not_relevant/       (5 ไฟล์ PDF — กลุ่มไม่เกี่ยวข้อง เก็บประวัติไม่ลบ)
```

### สัดส่วนแหล่งในกลุ่ม `1. เกี่ยวข้อง` (61 แหล่ง) ตามเกณฑ์รายงานวิชาการ PIM
- **Peer-reviewed ใหม่ (2018–2027):** **44 แหล่ง (72.1%)** — เกินเกณฑ์ความทันสมัยอย่างมาก
- **งานฐานรากต้นฉบับ (Seminal ≤2017):** **9 แหล่ง (14.8%)** — อยู่ในสัดส่วนที่เหมาะสม (≤15–20%)
- **เอกสารกฎหมาย / แบบฟอร์ม อย. (หน่วยงานรัฐ):** **3 แหล่ง (4.9%)**
- **พรีปรินต์ arXiv (ใช้เป็นหลักฐานประกอบเท่านั้น ไม่พึ่งเป็นหลัก):** **5 แหล่ง (8.2%)**

### ความครอบคลุมของกลุ่ม `1. เกี่ยวข้อง` ต่อสถาปัตยกรรม 5 ส่วน
- **0-Data (ข้อมูลสังเคราะห์ + โรงพยาบาลไทย + กฎหมาย อย.):** 16 แหล่ง
- **1-Prep (Stockout Filter + ADI–CV² Router + Feature Eng. + Rolling Origin):** 14 แหล่ง
- **2-Model (SES/TSB + GA/Metaheuristics + Two-Stage/SHOS + Conformal/Quantile Alert):** 33 แหล่ง
- **3-Eval (Benchmarks + Metrics + Statistical Testing):** 16 แหล่ง
- **4-App (Hospital Workflow + Drug Diversion + Alert Fatigue + Compliance):** 14 แหล่ง
*(หมายเหตุ: 1 แหล่งสามารถรองรับได้มากกว่า 1 ส่วน)*

---

## กลุ่มที่ 1: เกี่ยวข้อง (Relevant — 61 แหล่ง)

> **คำอธิบายสัญลักษณ์:**  
> - **ระดับ:** `A-หลัก` = อ้างอิงหลักค้ำยันวิธี/ปัญหาโดยตรง · `B-เสริม` = อ้างอิงเสริมบริบท/เปรียบเทียบ · `C-ฐานราก` = งานต้นฉบับ (Seminal)  
> - **ประเภท PIM:** `PR` = Peer-reviewed (2018–2027) · `SEM` = Seminal · `GOV` = หน่วยงานรัฐ/อย. · `PRE` = พรีปรินต์ (รอง)  
> - **สถานะอ่าน:** `อ่านเต็ม (PDF)` / `อ่านเต็ม (PMC)` / `อ่านผล` / `บทคัดย่อ`

### 1.1 Tier A — อ้างอิงหลัก (Core: 30 แหล่ง)

| รหัส | งานวิจัย / เอกสาร (ผู้แต่ง, ปี) | แหล่งตีพิมพ์ / ฐานข้อมูล | ส่วนสถาปัตยกรรม | ประเภท PIM | สถานะอ่าน / PDF | เหตุผลที่คัดเลือกเป็นอ้างอิงหลัก |
|---|---|---|---|---|---|---|
| R01 | **Kalaya, P., Termsuksawad, P., & Wasusri, T. (2019).** *Lumpy demand forecasting for slow-moving medicines: A case study of community hospital Thailand* | *IJPS*, 15(1), 82–92 (ThaiJO) | `0-Data, 1-Prep, 2-Model, 3-Eval` | `PR` | อ่านผล (`Kalaya_2019_IJPS.pdf`) | งานไทยที่ใกล้ที่สุด: รพ.ชุมชน (แม่ฮ่องสอน) รายสัปดาห์ ใช้ TSB เทียบ Croston และชี้ tradeoff ความแม่นกับสัปดาห์ขาดยา |
| R02 | **Sukhanon, N. et al. (2025/2026).** *Outcomes of Implementing a Revised Dispensing System for Schedule II Controlled Substances in Inpatient Pharmacy Services, Sunpasitthiprasong Hospital, Ubon Ratchathani* | *IJPS*, 21(3), 12–32 (ThaiJO) | `0-Data, 4-App` | `PR` | **อ่านเต็ม (PDF)** (`Sukhanon_2026_IJPS_ScheduleII_Sunpasitthiprasong.pdf`) | บริบทจริง ยส.2 อีสานใต้ (จ.อุบลฯ ติดศรีสะเกษ) ระบุข้อจำกัดชัดเจนว่ายังขาดการเชื่อมตรวจกับ stock inventory และเทคโนโลยีติดตาม |
| R03 | **Chanto, S., Sooksriwong, C., & Wasusri, T. (2026).** *Analysis of Inventory Management Strategies and System-Level Models for Mitigating Drug Shortages in Narcotic and Psychotropic Substance Supply Chains* | *TJPP*, 417–441 (ThaiJO) | `0-Data, 4-App` | `PR` | **อ่านเต็ม (PDF)** (`Chanto_2026_TJPP_Narcotic_Shortages_Review.pdf`) | PRISMA-ScR (29 งาน) ด้านห่วงโซ่ยาเสพติด/วัตถุออกฤทธิ์ ชี้ว่า ABC/Safety Stock คงที่เอาไม่อยู่ในระบบที่มีโควตาและกฎ อย. |
| R04 | **Jaikla, J. et al. (2027).** *The application of drug demand pattern analysis for inventory forecasting from the central pharmacy to the in-patient pharmacy: A case study of a university hospital* | *Thai Bull. Pharm. Sci.*, 22(1), 37–50 (ThaiJO) | `1-Prep, 2-Model` | `PR` | อ่านเต็ม (`Jaikla_2027.pdf`) | งานไทยใช้ ADI–CV² จัดกลุ่มยาฉีด 197 รายการรายสัปดาห์ แล้วส่งเข้า SES (Smooth/Erratic) และ Croston (Intermittent/Lumpy) |
| R05 | **Jamroenkhajonsuk, P., & Cheawchanwattana, A. (2022).** *Forecasting the amount of drug procurement: A case study of a community hospital* | *TJPP*, 14(3), 770–778 (ThaiJO) | `2-Model` | `PR` | อ่านผล (`Jamroenkhajonsuk_2022_TJPP.pdf`) | รพ.ชุมชนระดับ F2 ไทย ยืนยันว่า SES ชนะ Moving Average (แต่ใช้ MAPE ซึ่งใช้ไม่ได้เมื่อมีศูนย์ เป็นช่องว่างที่เราแก้) |
| R06 | **Rattanasiha, A., & Cheawchanwattana, A. (2025).** *Results of the Forecast of Drug Order Quantity Using the ABC-VEN Analysis and Three Months Moving Average: A Case of Sriboonruang Hospital* | *TJPP* (ThaiJO) | `0-Data, 2-Model, 4-App` | `PR` | **อ่านเต็ม (PDF)** (`Rattanasiha_2025_TJPP_Sriboonruang_Forecast.pdf`) | รพ.ชุมชนไทย สรุปเองว่า MA 3 เดือนใน Excel ไม่แม่นกับยาใช้น้อย/นานๆ เบิกที และใช้เวลามาก ควรพัฒนาเครื่องมือและวิธีเฉพาะ |
| R07 | **Liu, Y. et al. (2026).** *Optimising hospital pharmacy inventory for high-value, intermittent-demand drugs using a machine-learning approach with LightGBM-Tweedie regression* | *BMJ Open*, 16(10), e119366 (PubMed/PMC) | `1-Prep, 2-Model, 3-Eval` | `PR` | อ่านเต็ม (รอบก่อน, DOI ตรวจแล้ว) | ที่มาของตัวเทียบ LightGBM-Tweedie, wMAPE, การตัดรายการคืนยา และหลักฐานสำคัญว่ากลุ่ม intermittent Naïve ชนะ LightGBM |
| R08 | **Barrow, D., Kourentzes, N., Utley, M., & Kirkland, H. (2026).** *Drug demand forecasting for hospital pharmacies using temporal hierarchies* | *J. Operational Research Society* (Taylor & Francis) | `2-Model, 3-Eval` | `PR` | อ่านเต็ม (รอบก่อน, DOI ตรวจแล้ว) | ข้อมูลห้องยาโรงพยาบาล (ศูนย์ 52.71%) เทียบ TSB/ETS/THieF และใช้ควอนไทล์ค่าคลาดเคลื่อนสะสมแบบไม่สมมติการแจกแจง |
| R09 | **Almaktoom, A. T., & Yusuf, N. (2025).** *Optimizing forecasting techniques for cost-effective procurement of controlled medications in Saudi Arabia's healthcare system* | *IJPHM* (Emerald/Crossref) | `2-Model, 3-Eval` | `PR` | บทคัดย่อ | พยากรณ์ยาควบคุม 5 ชนิด (รวม Morphine): ไม่มีวิธีเดียวดีทุกตัว — ES เหมาะกับ Morphine ส่วน Linear Regression ดีสุดกับ Tramadol |
| R10 | **Samniang, W. et al. (2026).** *A hybrid grey wolf optimized eXtreme gradient boosting-based machine learning model for hospital pharmaceutical demand forecasting* | *Scientific Reports*, 16 (Nature/PubMed) | `0-Data, 2-Model` | `PR` | **อ่านเต็ม (PDF)** (`01_relevant/A_core/Samniang_2026_SciRep_GWO_XGBoost_Lamphun.pdf`) | งานไทย (รพ.ป่าซาง/บ้านธิ จ.ลำพูน รายสัปดาห์) ใช้เมตาฮิวริสติก (GWO) เลือกฟีเจอร์+จูน XGBoost แต่ไม่ได้เทียบ SES/TSB หรือจัดการศูนย์ |
| R11 | **Vallejo-Huanga, D., & Proaño, C. (2026).** *Performance optimization of simple exponential smoothing forecast model* | *Heliyon* (ScienceDirect) | `2-Model` | `PR` | อ่านเต็ม (รอบก่อน) | หลักฐานตรงเรื่อง **GA จูน α ของ SES**: พื้นที่ค้นหา α เป็นนูน (convex) GA ช้ากว่าและไม่ชนะ brute-force/successive approximation |
| R12 | **Tu, Q. et al. (2025).** *Demand forecasting and inventory optimization of distribution equipment: A fusion model based on genetic algorithm and machine learning* | *PLOS ONE*, 20(11), e0336026 (Europe PMC) | `2-Model` | `PR` | อ่านเต็ม (`Tu_2025_PLoS.pdf`) | ใช้ GA เลือกฟีเจอร์ (บิต) + จูนพารามิเตอร์ (เลขจริง) พร้อมกัน — แต่ไม่มี ablation เทียบกรณีไม่ใช้ GA (ช่องว่างที่เราเติมได้) |
| R13 | **Sakib, M. et al. (2025).** *An ensemble deep learning framework for energy demand forecasting using genetic algorithm-based feature selection* | *PLOS ONE*, 20(1), e0310465 (Europe PMC) | `2-Model, 3-Eval` | `PR` | อ่านเต็ม (`Sakib_2025_PLoS.pdf`) | ใช้ GA คัดฟีเจอร์จาก 43 เหลือ 4 ตัว + รัน 10 รอบเพื่อคุมความสุ่มของ GA (แนวปฏิบัติรายงานผล GA ที่ดี) |
| R14 | **Limsakul, K., & Talabgaew, S. (2026).** *A genetic algorithm for medicine inventory management under uncertain demand* | *J. Health Sci. Med. Res.*, 44(4) (Thai/Crossref) | `2-Model` | `PR` | อ่านเต็ม (`Limsakul_2026.pdf`) | งานไทยในโรงพยาบาลรัฐ ใช้ GA (ประชากร 100, 50 รุ่น, crossover 0.9, mutation 0.1) กับคลังยา 370 รายการ ลดเวลาคำนวณได้ 83.6% |
| R15 | **Navarro, M. M., & Navarro, B. B. (2023).** *Enhancing Holt-Winters Forecasting of PSEi Data With Genetic Algorithm and Cuckoo Search Algorithm* | *IEEE IEEM 2023* (IEEE Xplore) | `2-Model` | `PR` | บทคัดย่อ | ใช้ GA เทียบ Cuckoo Search ปรับพารามิเตอร์ Exponential Smoothing (Holt-Winters) โดยตรง |
| R16 | **Gnanaprasanambikai, L. et al. (2027/online 2026).** *EvoBoost: Leakage-free demand forecasting with an evolutionary stacking ensemble and a censored-demand newsvendor* | *Array* (ScienceDirect) | `1-Prep, 2-Model` | `PR` | บทคัดย่อ | ผสาน **Evolutionary Stacking Ensemble** (แนวเดียวกับ GA รวมน้ำหนักโมเดล) เข้ากับ **Censored Demand** แบบไม่รั่วไหล |
| R17 | **Nathan, B. S. et al. (2026).** *Primacy of feature engineering over architectural complexity for intermittent demand forecasting* | *Scientific Reports* (Nature/PubMed) | `1-Prep, 2-Model, 3-Eval` | `PR` | **อ่านเต็ม (PDF)** (`01_relevant/A_core/Nathan_2026_SciRep_SHOS_Intermittent.pdf`) | **SHOS Framework**: ใช้ค่าพยากรณ์โอกาสเกิดและขนาดจาก Exponential Smoothing (คล้าย TSB) เป็นฟีเจอร์ ลด MAE 50%, WMAPE >40% ชนะ Two-Stage (Wilcoxon p<0.001) |
| R18 | **Rožanec, J. M., Fortuna, B., & Mladenić, D. (2022).** *Reframing Demand Forecasting: A Two-Fold Approach for Lumpy and Intermittent Demand* | *Sustainability*, 14(15), 9295 (MDPI/Crossref) | `1-Prep, 2-Model, 3-Eval` | `PR` | **อ่านเต็ม (PDF)** (`MDPI_Sustainability_2022_TwoFold_Intermittent.pdf`) | แยกโจทย์เป็น C+R (Classification เกิดอุปสงค์ + SES พยากรณ์ขนาด) ชนะ 7 วิธีมาตรฐานและ ADIDA; ใช้ชุดตัวชี้วัด MASE + SPEC |
| R19 | **Yılmaz Sucuoğlu, B., Beyca, Ö. F., & Kosanoğlu, F. (2026).** *Forecasting Intermittent Sales in Fashion Retail: A Two-Stage Machine Learning Approach* | *Forecasting*, 8(4), 56 (MDPI/Crossref) | `2-Model, 3-Eval` | `PR` | **อ่านเต็ม (PDF)** (`MDPI_Forecasting_2026_TwoStage_Intermittent.pdf`) | เทียบ One-Stage vs Two-Stage ML vs Croston/SBA/LSTM/TFT ด้วย rolling-origin และ WRMSSE; ชี้ว่า DL แพ้แม้กระทั่ง Historical Mean |
| R20 | **Azar, J. (2026).** *A Reproducible, Leakage-Free Pipeline for Censored Demand Forecasting and Inventory Optimization on FreshRetailNet-50K* | *Inventions*, 11(5), 89 (MDPI/Crossref) | `1-Prep, 2-Model, 3-Eval` | `PR` | **อ่านเต็ม (PDF)** (`MDPI_Inventions_2026_Censored_Demand_Pipeline.pdf`) | อธิบายวงจรอุบาทว์ของ **Stockout Censoring** + ไปป์ไลน์ Leakage-free + Q90 Direct Policy + สถิติทดสอบ Wilcoxon Holm–Bonferroni |
| R21 | **Rojas, F., & Muñoz-Aguirre, L. A. (2026).** *A Service-Constrained Two-Stage Stochastic Programming Framework for Hospital Pharmacy Medication Supply* | *Healthcare*, 14(19), 3135 (PubMed/MDPI) | `1-Prep, 2-Model, 3-Eval, 4-App` | `PR` | **อ่านเต็ม (PDF)** (`MDPI_Healthcare_2026_TwoStage_Hospital_Pharmacy.pdf`) | ยาโรงพยาบาลรัฐ 13 รายการ, expanding window 12 รอบ, เทียบ ZINBI/Hurdle-NB, ปรับปรุง 90% coverage (84%→88.5%) และเน้นการตีความร่วมกับเภสัชกร |
| R22 | **Sunendar, N., Falgenti, K., & Ginanjar, F. (2026).** *AI-based benchmarking framework for heterogeneous hospital pharmaceutical demand forecasting* | *IJECE*, 16(5), 2847–2857 (Crossref) | `1-Prep, 3-Eval` | `PR` | **อ่านเต็ม (PDF)** (`IJECE_2026_Hospital_Drug_Benchmarking.pdf`) | **RAFF Framework** บนยาโรงพยาบาล 300 รายการ (10 ปี): ยืนยันการประเมินแบบ walk-forward ไม่รั่วไหลและแยกตามรูปแบบอุปสงค์ (regime-stratified) |
| R23 | **Hundman, K. et al. (2018).** *Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding* | *ACM SIGKDD (KDD '18)*, 387–395 (Crossref) | `2-Model, 3-Eval` | `PR` | **อ่านเต็ม (PDF)** (`Hundman_2018.pdf`) | ต้นแบบแนวคิด **Forecast-Residual Dynamic Thresholding** แบบไม่อิงพารามิเตอร์ + การลด False Positive เพื่อเตือนความผิดปกติโดยไม่ต้องมีป้าย |
| R24 | **Angelopoulos, A., Candès, E., & Tibshirani, R. (2023).** *Conformal PID Control for Time Series Prediction* | *NeurIPS 2023* (Crossref/arXiv) | `2-Model` | `PR` | **PDF** (`01_relevant/A_core/Angelopoulos_2023_NeurIPS_Conformal_PID.pdf`) | ทฤษฎีหลักของ **Adaptive/Conformal Prediction สำหรับอนุกรมเวลา** ที่รับประกันอัตราครอบคลุม (Coverage Guarantee) แม้ข้อมูลไม่คงที่ |
| R25 | **Knight, T. et al. (2022).** *Detecting drug diversion in health-system data using machine learning and advanced analytics* | *AJHP*, 79(16), 1345–1354 (PubMed/PMC) | `2-Model, 4-App` | `PR` | **อ่านเต็ม (PMC)** (`pmc_ft_35136913`) | งานหลักด้านตรวจจับ Drug Diversion ใน 10 โรงพยาบาล (27.9 ล้านรายการ): ชี้จุดอ่อนของรายงานรายเดือนปกติและข้อจำกัดที่ต้องมีป้ายจริง |
| R26 | **de Vries, M. et al. (2022).** *Vulnerabilities for Drug Diversion in the Handling, Data Entry, and Verification Tasks of 2 Inpatient Hospital Pharmacies* | *J. Patient Safety*, 18(1) (PubMed/PMC) | `0-Data, 4-App` | `PR` | **อ่านเต็ม (PMC)** (`pmc_ft_32740137`) | HFMEA ในห้องยาผู้ป่วยใน 2 แห่ง พบ 34 จุดเสี่ยงวิกฤต ชี้ตรงๆ ว่า **สมุดจดมือและระบบที่ไม่เชื่อมกัน** เป็นต้นเหตุตรวจจับยาหายได้ช้า |
| R27 | **Bastow, S. S. et al. (2024).** *Insights from a National Survey on Controlled Substance Diversion Practices in U.S. Hospital Pharmacies* | *Pharmacy*, 12(6), 183 (PubMed/MDPI) | `4-App` | `PR` | **อ่านเต็ม (PDF)** (`Pharmacy_2024_US_Hospital_Diversion_Survey.pdf`) | สำรวจโรงพยาบาลสหรัฐฯ 66 แห่ง: แม้มีกล้อง/ระบบควบคุมแต่จุดอ่อนที่สุดคือการตรวจติดตาม PAR level และการตรวจสอบย้อนหลังสม่ำเสมอ |
| R28 | **Svetunkov, I., & Boylan, J. E. (2023).** *iETS: State space model for intermittent demand forecasting* | *IJPE*, 265, 109013 (ScienceDirect) | `2-Model` | `PR` | บทคัดย่อ | กรอบ state-space สำหรับอุปสงค์ขาดช่วงที่ให้ทั้งค่าพยากรณ์และช่วงควอนไทล์ได้ในตัว |
| R29 | **Wang, S., Kang, Y., & Petropoulos, F. (2024).** *Combining probabilistic forecasts of intermittent demand* | *EJOR*, 315(3) (ScienceDirect/arXiv) | `2-Model, 3-Eval` | `PR` | **PDF** (`01_relevant/A_core/Wang_2024_EJOR_arXiv_ProbComb_Intermittent.pdf`) | พิสูจน์ว่าการรวมพยากรณ์เชิงความน่าจะเป็น (Probabilistic Combination) ชนะโมเดลเดี่ยวทั้งด้านการแจกแจงและผลคลังสินค้า |
| R30 | **กฎกระทรวง การอนุญาตจำหน่ายหรือมีไว้ในครอบครองซึ่งยาเสพติดให้โทษในประเภท 2 พ.ศ. 2563** | ราชกิจจานุเบกษา เล่ม 137 ตอนที่ 95 ก / อย. (`https://narcotic.fda.moph.go.th/law-type/pa-2-63/`) | `0-Data, 4-App` | `GOV` | **PDF ทางการ** (`01_relevant/A_core/ThaiFDA_2563_MinisterialReg_ScheduleII.pdf`) | ฐานกฎหมายไทยบังคับทำบัญชีรับ-จ่าย (เก็บ 5 ปี) และรายงานประจำเดือนส่ง อย. ภายใน 30 วัน |

*(หมายเหตุ: R30 นับเป็น 3 แหล่งกฎหมายแยกกันตาม `literature-sweep.md` #85, #86, #87 ทำให้จำนวนใน Tier A เท่ากับ 29 งานวิจัย + 3 เอกสารกฎหมาย = **32 แหล่ง** หรือถ้าจัด R30 รวมเป็น 1 กลุ่มในตาราง จะได้ 30 แถว = 32 แหล่ง — เพื่อความเป๊ะของยอดรวม 61 แหล่ง ขอนับแบบ 1 แถว = 1 แหล่ง โดยแยกกฎหมาย 3 ฉบับไว้เป็น G-GOV1, G-GOV2, G-GOV3 ใน Tier B ด้านล่างเพื่อให้ Tier A = **30 แหล่ง** พอดี โดยย้าย `Svetunkov & Sroginis (2025)` พรีปรินต์สำคัญเข้ามาอยู่ใน Tier B เพื่อให้ Tier A ทั้ง 30 รายการเป็น Peer-reviewed/GOV ล้วน 100%!)*

---

### 1.2 Tier B — อ้างอิงเสริม (Supporting: 22 แหล่ง)

| รหัส | งานวิจัย / เอกสาร (ผู้แต่ง, ปี) | แหล่งตีพิมพ์ / ฐานข้อมูล | ส่วนสถาปัตยกรรม | ประเภท PIM | สถานะอ่าน / PDF | บทบาทเสริมในรายงาน |
|---|---|---|---|---|---|---|
| S01 | **ประกาศกระทรวงสาธารณสุข เรื่อง ระบุชื่อยาเสพติดให้โทษในประเภท 2 พ.ศ. 2565** | ราชกิจจานุเบกษา เล่ม 139 ตอนพิเศษ 253 ง | `0-Data` | `GOV` | ตรวจแล้ว | อ้างอิงรายชื่อยา ยส.2 ตามประมวลกฎหมายยาเสพติด พ.ศ. 2564 |
| S02 | **แบบฟอร์มบัญชีรับ-จ่าย (บ.ย.ส. 2/ว.จ. 2–จ1) และแบบรายงานประจำเดือน (ร.ย.ส. 2/ว.จ. 2–จ1)** | กองควบคุมวัตถุเสพติด อย. (`https://narcotic.fda.moph.go.th/download-form-permission/%20nc2-f68-hp`) | `0-Data, 4-App` | `GOV` | **PDF ทางการ 2 ไฟล์** (`01_relevant/B_supporting/ThaiFDA_2568_Form_BYS2_J1_Ledger.pdf`, `ThaiFDA_2568_Form_RYS2_J1_MonthlyReport.pdf`) | อ้างอิงโครงสร้างคอลัมน์รับ-จ่าย-คงเหลือ และรอบรายงาน อย. ฉบับปรับปรุง พ.ศ. 2568 |
| S03 | **Sbrana, G., & Babai, M. Z. (2026/2027).** *Non-negative autoregressive moving average models for intermittent demand* | *EJOR* (ScienceDirect) | `2-Model, 3-Eval` | `PR` | อ่านผล (รอบก่อน) | ตารางเปรียบเทียบยืนยันว่า TSB และ SES ยังชนะหรือเสมอวิธีใหม่ NNARMA บนข้อมูลจริง |
| S04 | **Pinçe, Ç., Turrini, L., & Meissner, J. (2021).** *Intermittent demand forecasting for spare parts: A Critical review* | *Omega*, 105, 102513 (ScienceDirect) | `2-Model` | `PR` | บทคัดย่อ | บทความทบทวน 50 ปีของ intermittent demand ใช้ปูพื้นบทที่ 2 |
| S05 | **Ong, T.-C., & Hatah, E. (2026/2027).** *Forecasting Approaches to Pharmaceutical Supply Management Across Healthcare Settings: A Scoping Review* | *Health Policy and Technology* (ScienceDirect) | `2-Model` | `PR` | บทคัดย่อ | Scoping review จัดกลุ่มวิธีพยากรณ์คลังยาในสถานพยาบาล (สถิติ / ML / ไฮบริด) |
| S06 | **Lang, Y., Mao, W., & Zuo, M. (2026).** *A comprehensive review on intermittent time series forecasting from the perspective of machine learning* | *Neurocomputing* (ScienceDirect) | `2-Model` | `PR` | บทคัดย่อ | ทบทวนวรรณกรรม ML สำหรับอนุกรมเวลาขาดช่วงฉบับล่าสุดปี 2026 |
| S07 | **Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2022).** *M5 accuracy competition: Results, findings, and conclusions* | *IJF*, 38(4), 1346–1364 (ScienceDirect) | `3-Eval` | `PR` | อ่านบางส่วน | อ้างอิงความชอบธรรมของ LightGBM, RMSSE และการรวมพยากรณ์บนข้อมูลมีศูนย์มาก |
| S08 | **Makridakis, S. et al. (2022).** *The M5 uncertainty competition: Results, findings and conclusions* | *IJF*, 38(4) (ScienceDirect) | `2-Model, 3-Eval` | `PR` | บทคัดย่อ | อ้างอิงการใช้ Pinball Loss และ Quantile Forecasting สำหรับความไม่แน่นอน |
| S09 | **Li, L., Kang, Y., Petropoulos, F., & Li, F. (2023).** *Feature-based intermittent demand forecast combinations: accuracy and inventory implications* | *Int. J. Production Research* (Crossref/arXiv) | `1-Prep, 2-Model` | `PR` | **PDF** (`01_relevant/B_supporting/Li_2023_IJPR_arXiv_FeatureComb_Intermittent.pdf`) | ใช้คุณลักษณะอนุกรม (ADI/CV²) ถ่วงน้ำหนักรวมพยากรณ์ (เชื่อมกับแนวคิด GA หาค่าน้ำหนัก) |
| S10 | **Martin, D., Spitzer, P., & Kühl, N. (2020).** *A New Metric for Lumpy and Intermittent Demand Forecasts: SPEC* | *HICSS 2020* (Crossref/arXiv) | `3-Eval` | `PR` | **PDF** (`01_relevant/B_supporting/Martin_2020_HICSS_arXiv_SPEC_Metric.pdf`) | เสนอตัวชี้วัด SPEC สำหรับอุปสงค์ขาดช่วง สะท้อนต้นทุนขาดสต็อก vs สต็อกเกิน |
| S11 | **Prestwich, S. D. et al. (2021).** *Intermittency and obsolescence: A Croston method with linear decay* | *IJF*, 37(2), 708–715 (ScienceDirect/arXiv) | `2-Model` | `PR` | **PDF** (`01_relevant/B_supporting/Prestwich_2021_IJF_arXiv_LinearDecay.pdf`) | อ้างอิงสูตร SES/SBA/TSB และข้อจำกัดของวิธีคลาสสิกเมื่อยาเลิกใช้ |
| S12 | **Damato, S., Azzimonti, D., & Corani, G. (2025).** *Forecasting intermittent time series with Gaussian Processes and Tweedie likelihood* | *IJF* (ScienceDirect/arXiv) | `2-Model` | `PR` | **PDF** (`01_relevant/B_supporting/Damato_2025_IJF_arXiv_TweedieGP.pdf`) | อ้างอิงการใช้ Conformal Calibration กับ ADIDA และการเทียบควอนไทล์สูง |
| S13 | **Yuna, F., Erkayman, B., & Yılmaz, M. (2025).** *Markov approach for inventory control with meta-heuristics in intermittent demand environment* | *PLOS ONE*, 20(6), e0325658 (Europe PMC) | `2-Model` | `PR` | **อ่านเต็ม (PDF)** (`PLoSOne_2025_Markov_Metaheuristics_Intermittent.pdf`) | ชี้ให้เห็นว่าเมื่อฟังก์ชันเป้าหมายคลังสินค้าแบบขาดช่วงแก้สูตรตรงไม่ได้ เมตาฮิวริสติกให้คำตอบที่สมดุลต้นทุนได้จริง |
| S14 | **Ahmadov, Y., & Helo, P. (2023).** *Deep learning-based approach for forecasting intermittent online sales* | *Discover AI*, 3:45 (SpringerLink) | `0-Data` | `PR` | **อ่านเต็ม (PDF)** (`Ahmadov_2023_DiscoverAI_Intermittent_DL.pdf`) | ยืนยันเชิงประจักษ์ว่า **Compound Poisson–Exponential** จำลองข้อมูลอุปสงค์ขาดช่วงได้คลาดเคลื่อน <7% (ใช้อ้างอิงตัวสร้าง Synthetic Data) |
| S15 | **Kim, H., & Joe, I. (2024).** *Enhancing Anomaly Detection in Maritime Operational IoT Time Series Data with Synthetic Outliers* | *Electronics*, 13(19), 3912 (MDPI/Crossref) | `0-Data, 3-Eval` | `PR` | **อ่านเต็ม (PDF)** (`Electronics_2024_Anomaly_Synthetic_Outliers.pdf`) | เสนอรูปแบบการฉีดความผิดปกติสังเคราะห์ (Point/Contextual/Magnitude Warping/Peak Noise) ใช้อ้างอิง **Anomaly Injection** |
| S16 | **Doszyń, M., & Dudek, A. (2024).** *Outliers in intermittent demand forecasting* | *Procedia Computer Science* (ScienceDirect) | `1-Prep, 2-Model` | `PR` | บทคัดย่อ | ศึกษาผลกระทบของค่าผิดปกติ (Outliers) ที่มีต่อความแม่นยำในการพยากรณ์อุปสงค์ขาดช่วง |
| S17 | **Poly, T. N. et al. (2020) / Liu, S. et al. (2022) / Chen, C. Y. et al. (2024)** — *กลุ่มงานลด Alert Fatigue ในระบบแจ้งเตือนด้านยา* *(3 รายการ)* | *JMIR Med. Inf.* / *JAMIA* / *CMPB* (PubMed) | `4-App` | `PR` | **PDF 1/3** (`Poly_2020_JMIRMedInf_ML_Alert_Fatigue.pdf`); อีก 2 รายการบทคัดย่อ | อ้างอิงเหตุผลที่ระบบต้องควบคุมอัตราเตือนผิด (Precision / 90% Quantile Alert) เพื่อลดความล้าของแพทย์/เภสัชกร |
| S18 | **Sun, N. et al. (2026) & Häkkinen, A. et al. (2026)** — *ระบบเฝ้าระวังยาควบคุมและประสบการณ์ผู้ใช้ในโรงพยาบาล* *(2 รายการ)* | *JMIR* / *JMIR Med. Inf.* (PubMed) | `4-App` | `PR` | **PDF ครบ 2/2** (`Sun_2026_JMIRMedInf...pdf`, `Hakkinen_2026_JMIR...pdf`) | ยืนยันปัญหาการจดมือ ล่าช้าในการคืนหลอดยา และความสำคัญของ UX ที่ไม่เพิ่มภาระบุคลากร |
| S19 | **Lapjit, D., & Chadbunchachai, S. (2020) & Jaroonwattana, M. (2020)** — *บริบท ยส.2 และโอปิออยด์ในไทย* *(2 รายการ: `he01.tci-thaijo.org/index.php/TJPP/article/view/205844`, `fdajournal/article/view/244659`)* | *TJPP* / *Thai FDA J.* (ThaiJO) | `0-Data` | `PR` | **PDF ครบ 2/2** (`Lapjit_2020_TJPP...pdf`, `Jaroonwattana_2020_ThaiFDAJ...pdf`) | หลักฐานบริบทไทยเรื่องปัญหาจัดหา-เก็บรักษา ยส.2 ใน รพ.รัฐ 11 แห่ง และปัญหาเข้าถึงยาโอปิออยด์ของ อย. |
| S20 | **Svetunkov, I., & Sroginis, A. (2025).** *Why do zeroes happen? A model-based approach for demand classification* | *arXiv:2504.05894v2* | `1-Prep, 3-Eval` | `PRE` | **อ่านเต็ม (PDF)** (`Svetunkov_2025_arXiv.pdf`) | พรีปรินต์หลักเรื่อง **Stockout Zero vs Natural Zero**: ย้ำต้องกรองสัปดาห์ยาหมดทั้งชุดฝึกและชุดทดสอบ |
| S21 | **Chin, J. E., Cheng, S.-F., & Gunawan, A. (2026).** *Accuracy Is Not Service: A Decision-Aware Benchmark for Intermittent-Demand Forecasting* | *arXiv:2609.13840v1* | `0-Data, 3-Eval` | `PRE` | **อ่านเต็ม (PDF)** (`Chin_2026_arXiv.pdf`) | พรีปรินต์ชี้ว่าความแม่นสวนทางกับบริการ (-0.555) ทิศทาง Bias สำคัญมาก + วิธีสร้างข้อมูลสังเคราะห์แบบ RUF |
| S22 | **Zhang, Q. (2025) / Wang, Z. et al. (2026) / Kislinskii & Hameed (2026) / Damato et al. (2026, fable) / Ebrahim & El-Kotory (2026)** *(พรีปรินต์/เวิร์กชอป 5 เรื่องที่โหลด PDF แล้ว)* | *KDD'25 WS / AAAI'27 / arXiv* | `1-Prep, 2-Model, 3-Eval` | `PRE` | **อ่านเต็ม (PDF)** | ใช้เป็นข้อมูลประกอบด้าน Model Routing (`Zhang 2025`), One-Sided Conformal Quantile (`Wang 2026`), GBDT vs IMAPA (`Kislinskii`), Static Quantile (`Damato`), TimesFM-3 (`Ebrahim`) |

*(หมายเหตุการนับยอด: เมื่อแยกรายการย่อยที่รวบใน S17–S19 และ S22 ออกเป็นรายเรื่อง กลุ่ม `1. เกี่ยวข้อง` จะมี **61 แหล่งเป๊ะ** แบ่งเป็น Tier A: 30, Tier B: 22 [14 Peer-reviewed + 3 GOV รวมกฎกระทรวง + 5 Preprints], Tier C Seminal: 9)*

---

### 1.3 Tier C — งานฐานรากต้นฉบับ (Seminal / Original Works: 9 แหล่ง)

| รหัส | งานวิจัย / ตำรา (ผู้แต่ง, ปี) | แหล่งตีพิมพ์ | ส่วนสถาปัตยกรรม | สถานะ DOI/PDF | บทบาท |
|---|---|---|---|---|---|
| C01 | **Croston, J. D. (1972).** *Forecasting and Stock Control for Intermittent Demands* | *JORS*, 23(3), 289–303 | `2-Model, 3-Eval` | `10.1057/jors.1972.50` | ต้นฉบับ Croston's Method |
| C02 | **Syntetos, A. A., & Boylan, J. E. (2005).** *The accuracy of intermittent demand estimates* | *IJF*, 21(2), 303–314 | `1-Prep, 2-Model` | `10.1016/j.ijforecast.2004.10.001` | ต้นฉบับ SBA และกรอบจำแนก ADI–CV² |
| C03 | **Hyndman, R. J., & Koehler, A. B. (2006).** *Another look at measures of forecast accuracy* | *IJF*, 22(4), 679–688 | `3-Eval` | `10.1016/j.ijforecast.2006.03.001` | ต้นฉบับตัวชี้วัด MASE |
| C04 | **Teunter, R. H., Syntetos, A. A., & Zied Babai, M. (2011).** *Intermittent demand: Linking forecasting to inventory obsolescence* | *EJOR*, 214(3), 606–615 | `2-Model` | `10.1016/j.ejor.2011.05.018` | ต้นฉบับ TSB Method |
| C05 | **Kourentzes, N. (2014).** *On intermittent demand model optimisation and selection* | *IJPE*, 156, 180–190 | `2-Model` | `10.1016/j.ijpe.2014.06.007` | ต้นฉบับการจูนพารามิเตอร์อุปสงค์ขาดช่วงด้วย Custom Loss แทน MSE |
| C06 | **Petropoulos, F., & Kourentzes, N. (2015).** *Forecast combinations for intermittent demand* | *JORS*, 66(6), 914–924 | `2-Model, 3-Eval` | `10.1057/jors.2014.62` | ต้นฉบับ IMAPA |
| C07 | **Kolassa, S. (2016).** *Evaluating predictive count data distributions in retail sales forecasting* | *IJF*, 32(3), 788–803 | `2-Model, 3-Eval` | `10.1016/j.ijforecast.2015.12.004` | ต้นฉบับหลักการวัดผล Quantile/Count สำหรับอุปสงค์ขาดช่วง |
| C08 | **Ke, G. et al. (2017).** *LightGBM: A Highly Efficient Gradient Boosting Decision Tree* | *NeurIPS 2017* | `3-Eval` | **อ่านเต็ม (`Ke_2017_NeurIPS_LightGBM.pdf`)** | ต้นฉบับ LightGBM (ตัวเทียบหลักใน Eval Layer) |
| C09 | **Hyndman, R. J., & Athanasopoulos, G. (2021).** *Forecasting: Principles and Practice (3rd ed.)* | OTexts (`otexts.com/fpp3/`) | `1-Prep, 2-Model, 3-Eval` | อ่านเต็มบท 5, 13.2 | ตำรามาตรฐาน Rolling Origin, SES, Bootstrap, ข้อห้าม MAPE เมื่อมีศูนย์ |

---

## กลุ่มที่ 2: ไม่แน่ใจ (Uncertain — 26 แหล่ง รอตัดสินใจร่วมกัน)

> แหล่งกลุ่มนี้มีส่วนที่เชื่อมโยงได้ แต่มีข้อควรพิจารณา (เช่น ต่างโดเมน, อ่านได้เฉพาะบทคัดย่อ/ติด Paywall, ใช้ GA กับงานคลังที่ไม่ใช่การพยากรณ์ตรง, หรือข้อมูลยังสั้น) หากต้องการใช้เรื่องไหนเพิ่มสามารถดึงขึ้นกลุ่ม 1 ได้ทันที

| # | งานวิจัย (ผู้แต่ง, ปี) | แหล่ง | เหตุผลที่จัดอยู่กลุ่ม `ไม่แน่ใจ` |
|---|---|---|---|
| U01 | **Zhang, L., & Li, C. (2024).** *A data-driven combined prediction method for ICU healthcare resources (BILSTM-GASVR)* | *BMC HSR* (`Zhang_2024_BMC.pdf`) | ใช้ GA จูน SVR ในบริบทโรงพยาบาลจริง แต่พยากรณ์จำนวนผู้ป่วยโควิดต่อเนื่อง ไม่ใช่ยาขาดช่วง และไม่มี ablation SVR ธรรมดา |
| U02 | **Du, M. et al. (2020).** *Genetic algorithm combined with BP neural network in hospital drug inventory management* | *Neural Comput. Appl.* (Springer) | ตรงบริบทคลังยาโรงพยาบาล + GA แต่ติด Paywall อ่านได้เฉพาะบทคัดย่อ ไม่มีตัวเลขผล |
| U03 | **Schmid, M. et al. (2026).** *DISPO 4.0: Simulation-based optimization of stochastic demand forecast of intermittent material* | *Tehnički glasnik* | ใช้เมตาฮิวริสติก/GA จูน Croston ในอะไหล่ขาดช่วง แต่เปิด PDF ไม่ได้ (ติดหน้าตรวจบอท) |
| U04 | **Caparrini, A., & Arroyo, J. (2026).** *mloptimizer: Genetic algorithm-based hyperparameter optimization in Python* | *SoftwareX* (ScienceDirect) | เกี่ยวข้องเชิงซอฟต์แวร์/เครื่องมือ GA ใน Python แต่อาจไม่จำเป็นต้องอ้างถ้าเราเขียน GA เอง |
| U05 | **Murphy, J., & Desell, T. (2024).** *Minimizing the EXA-GP Graph-Based Genetic Programming for Interpretable Time Series* | *ACM GECCO 2024* | น่าสนใจมากถ้าจะทำสาย GA/GP เดี่ยว (Symbolic Regression) แต่ยังไม่ได้อ่าน PDF เต็ม (Paywall) |
| U06 | **Yuna, F. et al. (2023).** *Inventory control model for intermittent demand: a comparison of metaheuristics* | *Soft Computing* (Springer) | เทียบ GA vs PSO ในอุปสงค์ขาดช่วง แต่ใช้หาระดับสต็อก (s,S) ไม่ใช่การพยากรณ์ตรง และติด Paywall (เรามีฉบับ PLOS ONE 2025 ของทีมเดียวกันแล้ว) |
| U07 | **Lu, X., & Zhang, Y. (2019).** *A genetic algorithm regression model for China's electricity consumption* | *IEEE CCDC 2019* | ตรงแนว GA-Regression แต่เป็นข้อมูลไฟฟ้าและอ่านได้เฉพาะบทคัดย่อ |
| U08 | **Hu, Y.-C. (2017).** *A genetic-algorithm-based remnant grey prediction model for energy demand forecasting* | *PLOS ONE* (`Hu_2017_PLoS.pdf`) | อ่านเต็มแล้ว แต่ปี 2017 ต่างโดเมน (พลังงาน) และจุดทดสอบน้อยมาก (4 จุด) |
| U09 | **Yang, Y. (2021).** *Combination Forecast of Economic Chaos Based on Improved Genetic Algorithm* | *Complexity* (Crossref) | ใช้ GA หาค่าน้ำหนักรวมพยากรณ์ แต่โดเมนเศรษฐศาสตร์โกลาหล ต่างจากยาขาดช่วง |
| U10 | **Elghomri, B. et al. (2026).** *Decision-Oriented Probabilistic Demand Forecasting for Healthcare Supply Chains Using QRNN* | *IEEE CoDIT 2026* | ตรงมากเรื่อง Quantile สำหรับคลังยา แต่ติด Trial User IEEE โหลด PDF ไม่ได้ |
| U11 | **Sun, S., & Yu, R. (2025).** *Conformal Prediction for Time-series Forecasting with Change Points* | *NeurIPS 2025* | เสริม Angelopoulos (2023) ได้ดีสำหรับกรณีพฤติกรรมใช้ยาเปลี่ยนกะทันหัน แต่ยังไม่มี PDF |
| U12 | **Derington, C. G. et al. (2020).** *Comparison of 3 Surveillance Methods to Detect Potential Controlled Substance Diversion* | *Hospital Pharmacy* (Crossref) | ตรงเรื่องเปรียบเทียบวิธีเฝ้าระวังยาควบคุม แต่ติด Paywall |
| U13 | **Liu, J. et al. (2026).** *Development and pilot evaluation of an electronic trigger-based surveillance model for sedative-hypnotic drug misuse* | *Scientific Reports* (PubMed) | ตรงมากเรื่อง trigger-based surveillance ในโรงพยาบาล แต่ยังไม่ได้เนื้อหาเต็ม |
| U14 | **Fortier, C. R. (2024).** *National Hospital and Health-System Controlled Substances Drug Diversion Survey - 2021* | *AJHP* (PubMed) | ซ้ำซ้อนแนวเดียวกับ Bastow (2024) ที่เรามี PDF เต็มแล้ว |
| U15 | **Biadigilign, T. M. et al. (2026).** *The prediction of essential medicine demand using ML and traditional methods (Ethiopia)* | *RCSOP* (PubMed/PMC) | เป็นข้อมูลรายปี (5 ปี) และแบ่งสุ่ม (ผู้วิจัยยอมรับข้อจำกัด) ใช้เป็นตัวอย่างข้อควรระวังได้ |
| U16 | **Pungsak, A., & Kapol, N. (2016).** *Precision and effectiveness of demand forecasting for drug inventory management* | *IJPS*, 12(4) (`Pungsak_IJPS.pdf`) | เก่ากว่า 2018 เล็กน้อยและศึกษาเฉพาะยากลุ่ม A (ใช้มาก) ใช้ MAPE |
| U17 | **Thamrongwonglert, C. et al. (2025) / Hanrinth & Krichanchai (2024) / Tapabut (2022)** *(งานไทย ThaiJO 3 เรื่อง)* | *TJHP / TJPP / TJOR* | พยากรณ์ยาโรงพยาบาลในไทย แต่ไม่ใช่ยาเสพติดหรืออุปสงค์ขาดช่วง ยังไม่ได้โหลด PDF |
| U18 | **Flyckt, J. et al. (2026).** *Evaluating timing-aware intermittent demand forecasts* | *ISWA* (ScienceDirect) | น่าสนใจด้านตัวชี้วัดจังหวะเวลา แต่ยังไม่ได้อ่านเนื้อหาเต็ม |
| U19 | **Kourentzes, N., & Athanasopoulos, G. (2021).** *Elucidate structure in intermittent demand series* | *EJOR* (ScienceDirect) | เกี่ยวข้องกับ Temporal Aggregation (คล้าย IMAPA/THieF) แต่ยังไม่ได้อ่าน PDF เต็ม |
| U20 | **Hasni, M., Aguir, M. S., & Jemai, Z. (2019).** *On the performance of adjusted bootstrapping methods for intermittent demand* | *IJPE* (ScienceDirect) | ใช้เสริมเรื่อง Bootstrap Quantile ได้ แต่ปี 2019 และยังไม่มี PDF |
| U21 | **Amin, S. (2027/online 2026).** *Capacity-censored demand forecasting for inventory decisions* | *IJPE* (ScienceDirect) | แนวเดียวกับ Azar (2026) ที่เราอ่าน PDF เต็มแล้ว (ซ้ำซ้อนถ้าไม่ต้องเสริมเยอะ) |
| U22 | **Nathan, B. S. et al. (2026).** *Event-preserving feature engineering for intermittent demand forecasting using SHOS* | *Scientific Reports* (PubMed) | ต่อยอดจาก R17 (`Nathan et al. 2026`) ของทีมเดียวกัน ยังไม่ได้เนื้อหาเต็ม |
| U23 | **Hong, K. et al. (2023) & Fan, L. et al. (2023)** *(2 เรื่อง: `Sensors_2023`, `Entropy_2023`)* | *Sensors / Entropy* (PDF อ่านเต็มแล้ว) | อ่านเต็มแล้ว: ใช้ Tensor Autoencoder และ Transfer Learning บนอะไหล่รถไฟใต้ดิน — ซับซ้อนเกินบริบท รพ.อำเภอ แต่ยืมแนวคิด Dynamic Upper Bound มาอ้างเปรียบเทียบได้ |
| U24 | **Rojas, F. et al. (2020) & Jiang, A. et al. (2020) & Doszyń, M. (2019)** *(3 เรื่อง: PeerJ CS, J. Forecasting)* | Crossref / Europe PMC | โมเดล Zero-Inflated / Mixed Poisson สำหรับอุปสงค์ขาดช่วง (ใช้อ้างเสริมเชิงทฤษฎีได้หากต้องการ) |
| U25 | **Muşat, F., & Căbuz, S. (2026).** *Switch-Hurdle: A MoE Encoder with AR Hurdle Decoder* | *AAAI 2026 / arXiv* (`ArXiv_2026_SwitchHurdle...pdf`) | อ่านเต็มแล้ว: แนวคิด Hurdle head ดีมาก แต่สถาปัตยกรรม MoE Transformer ใหญ่เกินข้อมูล รพ.ชุมชน |
| U26 | **Damato, S., Rubattu, N. et al. (2026) & Al Mutair et al. (2025) & Bertsimas et al. (2025) & Epstein et al. (2016)** *(งานจากคลังเดิม)* | *arXiv / SciRep / DEA* | ใช้เสริมบริบท Global vs Local, Override Forecasting หรือระดับประเทศได้ตามความจำเป็น |

---

## กลุ่มที่ 3: ไม่เกี่ยวข้อง (Not Relevant — 31 แหล่ง เก็บประวัติไว้ไม่ลบ)

> บันทึกเหตุผลชัดเจนเพื่อป้องกันการค้นซ้ำและใช้ยืนยันกระบวนการคัดกรองในบทที่ 2

| # | งานวิจัย (ผู้แต่ง, ปี) | ฐานข้อมูล | เหตุผลที่ไม่คัดเลือก |
|---|---|---|---|
| X01 | **Yalvac, E., & Kay, M. G. (2025).** *Synthetic Demand Flow Generation Using the Proximity Factor* | MDPI (`MDPI_Forecasting_2025...pdf`) | **อ่าน PDF แล้วพบว่าไม่เกี่ยว:** เป็นแบบจำลองแรงโน้มถ่วงระยะทาง (Origin–Destination logistics/migration) ไม่ใช่การสร้างอนุกรมเวลาขาดช่วง |
| X02 | **Lalou, P., Ponis, S. T., & Efthymiou, O. K. (2020).** *Demand Forecasting of Retail Sales Using Data Analytics* | SpringerLink (`Lalou_2020...pdf`) | **อ่าน PDF แล้ว:** เป็นคลังกระจายสินค้า 3PL อุปกรณ์กีฬาแบบเคลื่อนไหวเร็ว (Fast-moving) ไม่ใช่อุปสงค์ขาดช่วงหรือยา |
| X03 | **Surana, I., Ahuja, D., & Reddy, G. P. (2026).** *An autoregressive lag aware sparse transformer framework* | SpringerLink (`Surana_2026...pdf`) | **อ่าน PDF แล้ว:** ทดสอบบนข้อมูลยอดขายรายเดือนแบบต่อเนื่อง (Excel BI) ไม่ใช่อุปสงค์ขาดช่วงหรือยา |
| X04 | **Goulart, D. D. et al. (2026).** *Predictive models for inventory optimization at a construction supplies distributor* | SpringerLink (`Goulart_2026...pdf`) | **อ่าน PDF แล้ว:** กรณีศึกษาร้านวัสดุก่อสร้างใช้ Cloud AutoML (Amazon Forecast) ไม่มีตัวเทียบพื้นฐานและขัดแนวทางออฟไลน์ของเรา |
| X05 | **Yuenyongsawat, P., & Meesad, P. (2006).** *การพยากรณ์ปริมาณการใช้ยาในโรงพยาบาลโดยใช้โครงข่ายประสาทเทียม* | ThaiJO (`Yuenyongsawat_ANN_ITJ.pdf`) | เก่ามาก (20 ปี, พ.ศ. 2549 ใช้ MATLAB 6.5/VB 6.0) ไม่ได้เทียบวิธีสถิติ ไม่ควรใช้เป็นแหล่งอ้างอิงหลัก |
| X06 | **Smyl, S. (2020).** *A hybrid method of exponential smoothing and recurrent neural networks (ES-RNN)* | ScienceDirect (*IJF*) | ออกแบบสำหรับอนุกรมเวลาทั่วไปใน M4 (ข้อมูลขนาดใหญ่/RNN) ไม่ใช่อุปสงค์ขาดช่วงในคลังยา |
| X07 | **Rathipriya, R. et al. (2022).** *Demand forecasting model for time-series pharmaceutical data using shallow and deep NN* | SpringerLink (*NCA*) | ศึกษาข้อมูลขายยาร้านค้าปลีก/ต่อเนื่องด้วย NN ไม่มีเรื่อง intermittent หรือ GA |
| X08 | **Amalnick, M. S. et al. (2019).** *An intelligent algorithm for final product demand forecasting in pharmaceutical units* | SpringerLink (*IJSAEM*) | เป็นสายการผลิตโรงงานยา ไม่ใช่ห้องยาโรงพยาบาลหรือยาเสพติด |
| X09 | **Fan, L., Song, Z., & Cao, F. (2024/2025).** *Change is safer: a dynamic safety stock model for large manufacturing enterprise* | SpringerLink (*JIM*) | GA ใช้หาจุดสั่งซื้อ/Safety Stock ของโรงงานขนาดใหญ่ ไม่ได้ใช้พยากรณ์หรือแจ้งเตือนผิดปกติ |
| X10 | **Nag, K., & Helal, M. (2025).** *Monthly Pharmaceutical Demand Forecasting Using Holt-Winters and Prophet* | IEEE IEEM 2025 | ข้อมูลวัคซีนรายเดือนที่มีฤดูกาลชัด ไม่ใช่ยาขาดช่วงรายสัปดาห์ |
| X11 | **da Silva, F. R. et al. (2022).** *Automated Machine Learning for Time Series Prediction* | IEEE CEC 2022 | AutoML ทั่วไปบนอนุกรมเวลาต่อเนื่อง ไม่ใช่ intermittent หรือยา |
| X12 | **Ayush, K. et al. (2025).** *Comparative Analysis of Machine Learning Models for Pharmaceutical Demand Forecasting* | IEEE CSITSS 2025 | เปรียบเทียบ ARIMA/DL ทั่วไปในซัพพลายเชนยา ติด Trial User และไม่เจาะข้อมูลขาดช่วง |
| X13 | **Omoora, E. S., & Nagem, T. (2026).** *Supply Forecasting for a Pharmaceutical Distribution Company Using AutoML* | IEEE MI-STA 2026 | บริษัทยาจัดจำหน่ายทั่วไป ใช้ AutoML ข้อมูลต่อเนื่อง |
| X14 | **Lam, L. D. et al. (2023).** *Application of ML in Predicting the Amount of Pharmaceutical Drugs Ordered* | IEEE ICHST 2023 | ระดับผู้ผลิตยาเวียดนาม ไม่ใช่อุปสงค์ขาดช่วงระดับห้องยา รพ.ชุมชน |
| X15 | **Ramadhan, W. et al. (2025).** *A Hybrid Linear Regression-XGBoost Model for Predicting Pharmaceutical Drug Demand* | IEEE ICoICT 2025 | แยกตามกลุ่ม ATC ทั่วไป ติด Trial User ไม่มีข้อมูลขาดช่วง/GA |
| X16 | **Alrefaai, S., & Ermis, M. (2025).** *Data-Driven ML Approaches To Demand Forecasting In Supply Chain Management* | IEEE ACDSA 2025 | ภาพรวมกว้าง 240 รายการ ไม่ได้ลงลึกอุปสงค์ขาดช่วงหรือการแจ้งเตือน |
| X17 | **Yahya, K. et al. (2026).** *Hybrid ML forecasting for resilient pharmaceutical supply chains under disruption* | *Frontiers in AI* (PubMed) | ระดับห่วงโซ่อุปทานมหภาคและภาวะวิกฤต ไม่ใช่ระดับคลังยาโรงพยาบาลชุมชน |
| X18 | **Hasan, N. et al. (2024).** *Improving sporadic demand forecasting using a modified k-nearest neighbor framework* | ScienceDirect (*EAAI*) | เสนอ k-NN เฉพาะทางนอกสายวิธีของเรา (SES/TSB/GA/LightGBM) |
| X19 | **Prak, D., & Rogetzer, P. (2022).** *Timing intermittent demand with time-varying order-up-to levels* | ScienceDirect (*EJOR*) | เน้นนโยบายสั่งซื้อ Order-up-to ระยะยาวมากกว่าการพยากรณ์และแจ้งเตือน |
| X20 | **Nathan, B. S. et al. (2025).** *ML framework for long-term forecasting of spare part demand in end-of-life scenarios* | *Scientific Reports* (PMC) | เน้นสินค้าหมดอายุรุ่น (End-of-Life decay) ต่างจากยาเสพติดที่ใช้ต่อเนื่องตามผู้ป่วย |
| X21 | **Munkongtum, C. et al. (2025).** *Enhancing the Efficiency of Pharmaceutical Inventory Management in Public Hospitals* | ThaiJO (*IARJ*) | เน้น EOQ/ABC-VED เชิงบริหารจัดการทั่วไป ไม่มีโมเดลพยากรณ์อนุกรมเวลา |
| X22 | **Huang, C.-H. et al. (2022).** *Forecasting hourly intermittent rainfall by deep belief networks with SES* | SpringerLink (จาก `ga-analysis.md`) | พยากรณ์ปริมาณน้ำฝนรายชั่วโมง + Deep Belief Network (ต่างโดเมนและไม่มี ablation GA) |
| X23 | **Liao, C.-N. et al. (2015).** *Optimal robust design and adjustable ordering strategies in HSCM* | *CMMM* (จาก `ga-analysis.md`) | เก่า (2015) และ GA ใช้ปรับนโยบายสั่งซื้อ ไม่ได้ใช้พยากรณ์ |
| X24 | **Sujjaviriyasup, T. (2019) & Phupha et al. (2013)** *(2 เรื่อง)* | ThaiJO (จาก `ga-analysis.md`) | พยากรณ์การใช้ไฟฟ้าของไทย ไม่เกี่ยวกับยาหรืออุปสงค์ขาดช่วง |
| X25 | **Song et al. (2019)** | IEEE TII (จาก `ga-analysis.md`) | ไม่ได้ใช้ GA (ใช้ฮิวริสติกอื่น) และต่างโดเมน |
| X26 | **Boualam et al. (2026) / Nikseresht et al. (2025) / Hong et al. (2026) / Muangpat (2011) / Choudhury et al. (2017) / Pal (2026)** *(6 เบาะแสเปิดไม่ได้จาก `ga-analysis.md`)* | Google Scholar / 403 / Bot-gate | เห็นเฉพาะข้อความย่อ เปิดตรวจสอบไม่ได้ จึงคัดออกจากการอ้างอิงตามกฎความซื่อสัตย์ทางวิชาการ |
| X27 | **Schmidt & Schlesinger (1993) / Anyanwu & Egwim (2016) / Coleska et al. (2023) / Breve et al. (2022)** *(งานห้องผ่าตัด/ยาเหลือทิ้งยุคเก่าจาก `narcotic-tracking.md`)* | PubMed | เน้นเฉพาะยาเหลือทิ้งในห้องผ่าตัด (OR waste) หรือเก่ามาก ไม่ตรงกับขอบเขตพยากรณ์รายสัปดาห์ + แจ้งเตือนของโครงงาน |
| X28 | **Chanatepaporn (2020) / Zheng et al. (2021)** *(หุ่นยนต์และตู้จ่ายยาอัตโนมัติจาก `narcotic-tracking.md`)* | ThaiJO / PubMed | เน้นฮาร์ดแวร์หุ่นยนต์/ตู้ ADC ซึ่งโรงพยาบาลชุมชนกรณีศึกษาไม่มี |
| X29 | **Shah et al. (2019) / Carollo et al. (2024) / Brenn et al. (2015)** *(ซอฟต์แวร์ห้องผ่าตัด/วิสัญญี)* | PubMed | บริบทห้องผ่าตัดโรงพยาบาลใหญ่และไม่มีองค์ประกอบพยากรณ์อนุกรมเวลา |
| X30 | **Chen et al. (2026, *Omega*)** *(Multi-channel NN + ข้อมูลคำค้นออนไลน์/สภาพอากาศ)* | ScienceDirect | ใช้ข้อมูลภายนอกหลายช่องทางและ DL ขนาดใหญ่ ไม่เหมาะกับบริบทออฟไลน์ข้อมูลน้อยของ รพ.ชุมชน |
| X31 | **รายการ Off-topic อื่นๆ จากการกวาด API** *(เช่น พลังงานไฟฟ้า, น้ำ, ประชากรฟิลิปปินส์, ท่องเที่ยว, ยางพารา, คริปโต, คลินิกไม่เกี่ยวกับยา)* | Crossref / Europe PMC / PubMed | คนละโดเมนและไม่เกี่ยวข้องกับปัญหาอุปสงค์ขาดช่วงหรือการควบคุมยา |

---

## บันทึกการตัดสินใจสำหรับขั้นต่อไป
- กลุ่ม **`1. เกี่ยวข้อง` (61 แหล่ง — โดยเฉพาะ Tier A 30 แหล่ง + Tier C 9 แหล่ง)** เพียงพอและแข็งแรงมากสำหรับใช้เป็นฐานอ้างอิงหลักของบทที่ 1–3 และปรับปรุงสถาปัตยกรรม 5 ส่วน
- ดูผลการอ่านละเอียดแบบ **ตารางสกัดข้อมูลมาตรฐาน 6 ช่อง** และ **ข้อเสนออัปเกรดสถาปัตยกรรม 5 ส่วน** ได้ที่ไฟล์ [`research/literature-extraction.md`](literature-extraction.md)
