# ดัชนีการกวาดหางานวิจัยระยะที่ 1 (Phase 1 Wide Literature Sweep)

**วันที่จัดทำ:** 2026-12-20 *(บันทึกดิบการกวาดค้น Phase 1 — ใช้ [`literature-screening.md`](literature-screening.md) เป็นคลังอ้างอิงรวมศูนย์ฉบับล่าสุด และ [`literature-extraction.md`](literature-extraction.md) สำหรับผลอ่านฉบับเต็ม)*  
**ระดับการอ่านในระยะนี้:** คัดกรองเฉพาะ **ชื่อเรื่อง + บทคัดย่อ (Title + Abstract Only)** เพื่อเก็บบทสรุปย่อของทั้ง 87 แหล่งไว้ประกอบ (ต่อมาใน Phase 2A–2B ดาวน์โหลดเพิ่มจนครบ **56 ไฟล์ PDF ไม่ซ้ำกัน** และอ่านเนื้อหาเต็มครบ **43/43 ไฟล์ใน `01_relevant/`** แล้ว)  
**ขอบเขตฐานข้อมูลที่ค้นหา:** ThaiJO, ScienceDirect, SpringerLink/Nature Portfolio, IEEE Xplore, PubMed, Europe PMC, Crossref API, arXiv และเอกสารกฎหมาย อย./ราชกิจจานุเบกษา  
**สรุปยอดรวม (หลังตัดรายการซ้ำกับไฟล์เดิมในคลัง):**
- **แหล่งใหม่ที่คัดกรองได้:** **87 รายการ** (บทความวารสาร/ประชุมวิชาการ Peer-reviewed 81 รายการ + พรีปรินต์ arXiv 3 รายการ + กฎหมาย/แบบฟอร์ม อย. 3 รายการ)
- **ปิดช่องว่างข้อมูลอ้างอิงเดิม (`PROJECT_STATUS.md`):** ตรวจสอบ DOI/แหล่งตีพิมพ์ครบ **9 รายการเดิม** (+ เพิ่มงานฐานราก 2 รายการ: Kolassa 2016, Kourentzes 2014)
- **ไฟล์ PDF ใน `research/papers/`:** รวม **39 ไฟล์** (ของเดิม 17 ไฟล์คงไว้ครบ + **ดาวน์โหลดใหม่ 22 ไฟล์** ตรวจสอบหัวไฟล์ `%PDF-` และตัดไฟล์ซ้ำด้วย SHA-256 แล้ว)
- **หมายเหตุลิขสิทธิ์และเงื่อนไขการใช้งาน API:** การสืบค้นใช้ข้อมูลจาก [PubMed/NCBI](https://pubmed.ncbi.nlm.nih.gov/disclaimer/) ([Policies](https://www.ncbi.nlm.nih.gov/home/about/policies/)), [Europe PMC](https://europepmc.org/) และ [arXiv API](https://info.arxiv.org/help/api/index.html) โปรดตรวจสอบสัญญาอนุญาตของแต่ละบทความก่อนนำไปเผยแพร่ซ้ำ

---

## ส่วนที่ A: ปิดช่องว่างแหล่งอ้างอิงเดิม (Reference Gaps Closed)

| # | แหล่งอ้างอิง | แหล่งตีพิมพ์และ DOI / URL ที่ตรวจสอบแล้ว | สถานะ PDF | หมายเหตุ |
|---|---|---|---|---|
| G1 | Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., & Liu, T.-Y. (2017). *LightGBM: A Highly Efficient Gradient Boosting Decision Tree* | *Advances in Neural Information Processing Systems (NeurIPS 2017)* — https://proceedings.neurips.cc/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html | `research/papers/Ke_2017_NeurIPS_LightGBM.pdf` (ดาวน์โหลดใหม่) | ปิดช่องว่างต้นฉบับ LightGBM |
| G2 | Petropoulos, F., & Kourentzes, N. (2015). *Forecast combinations for intermittent demand* | *Journal of the Operational Research Society*, 66(6), 914–924 — https://doi.org/10.1057/jors.2014.62 | ลิงก์/DOI เท่านั้น | ปิดช่องว่างต้นฉบับ IMAPA |
| G3 | Hundman, K., Constantinou, V., Laporte, C., Colwell, I., & Soderstrom, T. (2018). *Detecting Spacecraft Anomalies Using LSTMs and Nonparametric Dynamic Thresholding* | *Proc. 24th ACM SIGKDD (KDD '18)*, pp. 387–395 — https://doi.org/10.1145/3219819.3219845 | `research/papers/Hundman_2018.pdf` (มีอยู่เดิม) | อัปเกรดจาก arXiv เป็นฉบับตีพิมพ์ ACM KDD 2018 |
| G4 | Croston, J. D. (1972). *Forecasting and Stock Control for Intermittent Demands* | *Journal of the Operational Research Society*, 23(3), 289–303 — https://doi.org/10.1057/jors.1972.50 | ลิงก์/DOI เท่านั้น | งานฐานราก (Seminal) |
| G5 | Syntetos, A. A., & Boylan, J. E. (2005). *The accuracy of intermittent demand estimates* | *International Journal of Forecasting*, 21(2), 303–314 — https://doi.org/10.1016/j.ijforecast.2004.10.001 | ลิงก์/DOI เท่านั้น | งานฐานราก SBA + ADI–CV² |
| G6 | Hyndman, R. J., & Koehler, A. B. (2006). *Another look at measures of forecast accuracy* | *International Journal of Forecasting*, 22(4), 679–688 — https://doi.org/10.1016/j.ijforecast.2006.03.001 | ลิงก์/DOI เท่านั้น | งานฐานราก MASE |
| G7 | Teunter, R. H., Syntetos, A. A., & Zied Babai, M. (2011). *Intermittent demand: Linking forecasting to inventory obsolescence* | *European Journal of Operational Research*, 214(3), 606–615 — https://doi.org/10.1016/j.ejor.2011.05.018 | ลิงก์/DOI เท่านั้น | งานฐานราก TSB |
| G8 | อนุพงษ์ พึ่งศักดิ์ และ ณัฏฐิญา ค้าผล (2559/2016). *ความถูกต้องและประสิทธิผลของการพยากรณ์อุปสงค์สำหรับการบริหารคลังยา* | *วารสารเภสัชศาสตร์อีสาน (IJPS)*, 12(4), 43–53 | `research/papers/Pungsak_IJPS.pdf` (มีอยู่เดิม) | ยืนยันเลขหน้าและฉบับจากหน้าแรก PDF |
| G9 | พนิดา ยืนยงสวัสดิ์ และ พยุง มีสัจ (2549/2006). *การพยากรณ์ปริมาณการใช้ยาในโรงพยาบาลโดยใช้โครงข่ายประสาทเทียม* | *วารสารเทคโนโลยีสารสนเทศ (ITJ)*, 2(3), 19–27 | `research/papers/Yuenyongsawat_ANN_ITJ.pdf` (มีอยู่เดิม) | ยืนยันปีที่ 2 ฉบับที่ 3 จากหน้าแรก PDF |
| G10 | Kolassa, S. (2016). *Evaluating predictive count data distributions in retail sales forecasting* | *International Journal of Forecasting*, 32(3), 788–803 — https://doi.org/10.1016/j.ijforecast.2015.12.004 | ลิงก์/DOI เท่านั้น | งานฐานรากการวัดผลแบบ Quantile/Count สำหรับอุปสงค์ขาดช่วง |
| G11 | Kourentzes, N. (2014). *On intermittent demand model optimisation and selection* | *International Journal of Production Economics*, 156, 180–190 — https://doi.org/10.1016/j.ijpe.2014.06.007 | ลิงก์/DOI เท่านั้น | งานฐานรากการปรับพารามิเตอร์อุปสงค์ขาดช่วงด้วย Custom Loss |

---

## ส่วนที่ B: รายการงานวิจัยและเอกสารที่ค้นพบใหม่ (87 รายการ แยกตามฐานข้อมูล)

> **สัญลักษณ์สถานะ:** `[PDF]` = ดาวน์โหลดเก็บใน `research/papers/` แล้ว | `[Abstract/Link]` = เก็บ DOI/URL และบทคัดย่อไว้แล้ว ยังไม่มี PDF | ทุกบทความผ่านการคัดกรองชื่อเรื่องและบทคัดย่อ (`คัดกรองชื่อ+บทคัดย่อ`) และตรวจสอบเบื้องต้นว่าไม่ถูกถอดถอน (Retracted)

### 1. ThaiJO — วารสารวิชาการไทย (9 รายการ | ดาวน์โหลด PDF ใหม่ 3 ไฟล์)

| # | ชื่อเรื่อง | ผู้แต่ง (ปี) | วารสาร | DOI / URL | สรุปย่อ (1–2 บรรทัดจากบทคัดย่อ) | สถานะ |
|---|---|---|---|---|---|---|
| 1 | Analysis of Inventory Management Strategies and System-Level Models for Mitigating Drug Shortages in Narcotic and Psychotropic Substance Supply Chains: A Scoping Review with Health Policy Implications | Chanto, S., Sooksriwong, C., & Wasusri, T. (2026) | *Thai Journal of Pharmacy Practice (TJPP)*, 417–441 | https://he01.tci-thaijo.org/index.php/TJPP/article/view/285366 | ทบทวนวรรณกรรมแบบ PRISMA-ScR (29 งานวิจัย) ด้านการบริหารคลังยาเสพติดและวัตถุออกฤทธิ์เพื่อลดภาวะยาขาดแคลน พร้อมข้อเสนอเชิงนโยบาย | `[PDF]` `Chanto_2026_TJPP_Narcotic_Shortages_Review.pdf` |
| 2 | Outcomes of Implementing a Revised Dispensing System for Schedule II Controlled Substances in Inpatient Pharmacy Services, Sunpasitthiprasong Hospital, Ubon Ratchathani Province | Sukhanon, N. et al. (2026) | *Isan Journal of Pharmaceutical Sciences (IJPS)* | https://doi.org/10.14456/ijps.2025.14 | ประเมินระบบจ่ายยาเสพติดให้โทษประเภท 2 ในผู้ป่วยใน รพ.สรรพสิทธิประสงค์ จ.อุบลราชธานี ครอบคลุมยอดใช้ ยาคืน และการปฏิบัติตามกฎหมาย | `[PDF]` `Sukhanon_2026_IJPS_ScheduleII_Sunpasitthiprasong.pdf` |
| 3 | Results of the Forecast of Drug Order Quantity Using the ABC-VEN Analysis and Three Months Moving Average: A Case of Sriboonruang Hospital | Rattanasiha, A., & Cheawchanwattana, A. (2025) | *Thai Journal of Pharmacy Practice (TJPP)* | https://he01.tci-thaijo.org/index.php/TJPP/article/view/270216 | พยากรณ์ยอดสั่งซื้อยา 355 รายการในโรงพยาบาลชุมชนด้วย ABC-VEN และค่าเฉลี่ยเคลื่อนที่ 3 เดือน ลดวันคงคลังและอัตราขาดยาได้ชัดเจน | `[PDF]` `Rattanasiha_2025_TJPP_Sriboonruang_Forecast.pdf` |
| 4 | Reduction of Drug Inventory Value Using Theory of Normal Probability Distribution for Demand Forecasting | Thamrongwonglert, C., & Manomayitthikan, T. (2025) | *Thai Journal of Hospital Pharmacy* | ค้นผ่าน `tci-thaijo.org` | ประยุกต์การแจกแจงปกติร่วมกับ ABC และจุดสั่งซื้อเพื่อพยากรณ์การใช้ยาและลดมูลค่าคงคลังในโรงพยาบาลเทียบกับค่าเฉลี่ยเคลื่อนที่ | `[Abstract/Link]` |
| 5 | Enhancing the Efficiency of Pharmaceutical Inventory Management in Public Hospitals | Munkongtum, C. et al. (2025) | *Interdisciplinary Academic and Research Journal* | ค้นผ่าน `tci-thaijo.org` | ผสานเมทริกซ์ ABC-VED, EOQ และ Safety Stock เพื่อรับมือความผันผวนของอุปสงค์ยาในโรงพยาบาลรัฐ | `[Abstract/Link]` |
| 6 | Developing Effective Pharmacy Inventory Management for Pattaya City Hospital | Hanrinth, R., & Krichanchai, S. (2024) | *Thai Journal of Pharmacy Practice (TJPP)* | ค้นผ่าน `tci-thaijo.org` | จำลองนโยบายคลังยาแบบทบทวนต่อเนื่องในกลุ่มยาใช้สูงและกลุ่มยาที่มักขาดสต็อกของโรงพยาบาลเมืองพัทยา | `[Abstract/Link]` |
| 7 | Inventory Models from Medicine Demand Forecasting with Dummy Variables and Interaction Terms of Multiple Regression | Tapabut, T. (2022) | *Thai Journal of Operations Research (TJOR)* | ค้นผ่าน `tci-thaijo.org` | พยากรณ์อุปสงค์ยาโรงพยาบาลด้วยการถดถอยพหุคูณร่วมกับตัวแปรหุ่นและพจน์ปฏิสัมพันธ์เพื่อกำหนดนโยบายสั่งซื้อ | `[Abstract/Link]` |
| 8 | Pharmacists’ Opinions on the Selection, Procurement, Storage, and Distribution of Narcotic Drugs in Schedule II at Public Hospitals in a Province | Lapjit, D., & Chadbunchachai, S. (2020) | *Thai Journal of Pharmacy Practice (TJPP)* | ค้นผ่าน `tci-thaijo.org` | สำรวจความคิดเห็นเภสัชกรในโรงพยาบาลรัฐ 11 แห่ง เกี่ยวกับการคัดเลือก จัดหา เก็บรักษา และกระจายยาเสพติดให้โทษประเภท 2 | `[Abstract/Link]` |
| 9 | Situation and Problems of Opioids Accessibility: Case Study of Thai Food and Drug Administration | Jaroonwattana, M. (2020) | *Thai Food and Drug Journal* | ค้นผ่าน `tci-thaijo.org` | วิเคราะห์ข้อมูลปริมาณการจัดหายากลุ่มโอปิออยด์ของ อย. ไทยตลอด 7 ปี (2012–2018) และปัญหาคอขวดด้านการเข้าถึงและคลังยา | `[Abstract/Link]` |

---

### 2. ScienceDirect — วารสาร Elsevier (18 รายการ | ตีพิมพ์ Peer-reviewed)

| # | ชื่อเรื่อง | ผู้แต่ง (ปี) | วารสาร | DOI / URL | สรุปย่อ (1–2 บรรทัดจากบทคัดย่อ) | สถานะ |
|---|---|---|---|---|---|---|
| 10 | A comprehensive review on intermittent time series forecasting from the perspective of machine learning | Lang, Y., Mao, W., & Zuo, M. (2026) | *Neurocomputing* | https://doi.org/10.1016/j.neucom.2026.134783 | ทบทวนวรรณกรรมเชิงลึกด้านการพยากรณ์อนุกรมเวลาแบบขาดช่วงด้วย ML ผ่านกรอบ 4 ชั้น พร้อมตัวชี้วัดเชิงธุรกิจ | `[Abstract/Link]` |
| 11 | Forecasting Approaches to Pharmaceutical Supply Management Across Healthcare Settings: A Scoping Review | Ong, T.-C., & Hatah, E. (2027/online 2026) | *Health Policy and Technology* | https://doi.org/10.1016/j.hlpt.2026.101323 | Scoping review จัดหมวดวิธีพยากรณ์คลังยาในสถานพยาบาลเป็นกลุ่มสถิติ ML/AI และไฮบริด เพื่อลดภาวะขาดยา | `[Abstract/Link]` |
| 12 | Combining probabilistic forecasts of intermittent demand | Wang, S., Kang, Y., & Petropoulos, F. (2024) | *European Journal of Operational Research* | https://doi.org/10.1016/j.ejor.2024.01.032 | รวมพยากรณ์เชิงความน่าจะเป็น (Probabilistic Forecast Combination) สำหรับอุปสงค์ขาดช่วง ให้ผลดีกว่าโมเดลเดี่ยวทั้งด้านการแจกแจงและคลังสินค้า | `[Abstract/Link]` |
| 13 | iETS: State space model for intermittent demand forecasting | Svetunkov, I., & Boylan, J. E. (2023) | *Int. J. Production Economics* | https://doi.org/10.1016/j.ijpe.2023.109013 | นำเสนอกรอบ State-Space Exponential Smoothing สำหรับอุปสงค์ขาดช่วง (iETS) ที่ให้ทั้งค่าพยากรณ์จุดและช่วงควอนไทล์ | `[Abstract/Link]` |
| 14 | Intermittent demand forecasting for spare parts: A Critical review | Pinçe, Ç., Turrini, L., & Meissner, J. (2021) | *Omega* | https://doi.org/10.1016/j.omega.2021.102513 | บทความทบทวนวิพากษ์ 50 ปีของงานวิจัยพยากรณ์อุปสงค์ขาดช่วง ครอบคลุมวิธีพาราเมตริก นอนพาราเมตริก และ ML | `[Abstract/Link]` |
| 15 | Evaluating timing-aware intermittent demand forecasts | Flyckt, J., Westphal, F., & Lavesson, N. (2026) | *Intelligent Systems with Applications* | https://www.sciencedirect.com/science/article/pii/S2667305326001298 | ประเมินโมเดลและตัวชี้วัดความคลาดเคลื่อนที่คำนึงถึงจังหวะเวลาการเกิดอุปสงค์ขาดช่วง | `[Abstract/Link]` |
| 16 | Non-negative autoregressive moving average models for intermittent demand: Forecast accuracy and inventory implications | Sbrana, G., & Babai, M. Z. (2027/online 2026) | *European Journal of Operational Research* | https://doi.org/10.1016/j.ejor.2026.06.009 | เสนอโมเดล ARMA ไม่ติดลบสำหรับอุปสงค์ขาดช่วง พร้อมประเมินผลกระทบต่อความแม่นยำและระดับคลัง | `[Abstract/Link]` |
| 17 | Elucidate structure in intermittent demand series | Kourentzes, N., & Athanasopoulos, G. (2021) | *European Journal of Operational Research* | https://www.sciencedirect.com/science/article/pii/S0377221720304926 | ศึกษาการรวมข้อมูลตามช่วงเวลา (Temporal Aggregation) เพื่อดึงโครงสร้างแนวโน้มและฤดูกาลจากข้อมูลขาดช่วง | `[Abstract/Link]` |
| 18 | Improving sporadic demand forecasting using a modified k-nearest neighbor framework | Hasan, N., Ahmed, N., & Ali, S. M. (2024) | *Engineering Applications of AI* | https://www.sciencedirect.com/science/article/pii/S0952197623018171 | นำเสนอกรอบ k-NN ปรับปรุงสำหรับพยากรณ์อุปสงค์แบบเกิดประปราย (Sporadic/Intermittent Demand) | `[Abstract/Link]` |
| 19 | Timing intermittent demand with time-varying order-up-to levels | Prak, D., & Rogetzer, P. (2022) | *European Journal of Operational Research* | https://www.sciencedirect.com/science/article/pii/S0377221722002272 | เชื่อมโยงการพยากรณ์จังหวะเวลาของอุปสงค์ขาดช่วงเข้ากับระดับสั่งเติมที่แปรตามเวลา | `[Abstract/Link]` |
| 20 | On the performance of adjusted bootstrapping methods for intermittent demand forecasting | Hasni, M., Aguir, M. S., & Jemai, Z. (2019) | *Int. J. Production Economics* | https://www.sciencedirect.com/science/article/pii/S0925527319301288 | เปรียบเทียบวิธี Bootstrap แบบปรับปรุงสำหรับการประมาณการแจกแจง/ควอนไทล์ของอุปสงค์ขาดช่วง | `[Abstract/Link]` |
| 21 | EvoBoost: Leakage-free demand forecasting with an evolutionary stacking ensemble and a censored-demand newsvendor for cold-chain inventory recommendation | Gnanaprasanambikai, L. et al. (2027/online 2026) | *Array* | https://doi.org/10.1016/j.array.2026.101457 | เสนอ Evolutionary Stacking Ensemble แบบไม่รั่วไหลข้อมูล (Leakage-free) ร่วมกับการจัดการอุปสงค์ถูกตัดทอนจากของขาด (Censored Demand) | `[Abstract/Link]` |
| 22 | mloptimizer: Genetic algorithm-based hyperparameter optimization for machine learning models in python | Caparrini, A., & Arroyo, J. (2026) | *SoftwareX* | https://doi.org/10.1016/j.softx.2026.102567 | ไลบรารีและกรอบงาน Python สำหรับปรับจูนไฮเปอร์พารามิเตอร์โมเดล ML ด้วย Genetic Algorithm | `[Abstract/Link]` |
| 23 | Outliers in intermittent demand forecasting | Doszyń, M., & Dudek, A. (2024) | *Procedia Computer Science* | https://doi.org/10.1016/j.procs.2024.09.250 | วิเคราะห์ผลกระทบของค่าผิดปกติ (Outliers) ที่มีต่อความแม่นยำในการพยากรณ์อุปสงค์ขาดช่วง | `[Abstract/Link]` |
| 24 | Capacity-censored demand forecasting for inventory decisions | Amin, S. (2027/online 2026) | *Int. J. Production Economics* | https://doi.org/10.1016/j.ijpe.2026.110311 | ศึกษาการพยากรณ์อุปสงค์ที่ถูกตัดทอนจากข้อจำกัดกำลังคลัง/สต็อกหมด (Censored Demand) เพื่อการตัดสินใจสั่งซื้อ | `[Abstract/Link]` |
| 25 | A hybrid method of exponential smoothing and recurrent neural networks for time series forecasting | Smyl, S. (2020) | *Int. Journal of Forecasting* | https://doi.org/10.1016/j.ijforecast.2019.03.017 | แนวคิดผสาน Exponential Smoothing กับโครงข่ายประสาท (ผู้ชนะ M4) แสดงพลังของการผสานโมเดลสถิติกับพารามิเตอร์ปรับจูน | `[Abstract/Link]` |
| 26 | M5 accuracy competition: Results, findings, and conclusions | Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2022) | *Int. Journal of Forecasting* | https://doi.org/10.1016/j.ijforecast.2021.11.013 | สรุปผลการแข่งขัน M5 (ข้อมูลมีศูนย์มาก/ขาดช่วง) และข้อค้นพบด้าน LightGBM, RMSSE และ Forecast Combination | `[Abstract/Link]` |
| 27 | The M5 uncertainty competition: Results, findings and conclusions | Makridakis, S. et al. (2022) | *Int. Journal of Forecasting* | https://doi.org/10.1016/j.ijforecast.2021.10.009 | สรุปผลการแข่งขันพยากรณ์ความไม่แน่นอน M5 พร้อมการใช้ Pinball Loss / Quantile Prediction ในอนุกรมขาดช่วง | `[Abstract/Link]` |

---

### 3. SpringerLink & Nature Portfolio (13 รายการ | ดาวน์โหลด PDF ใหม่ 4 ไฟล์)

| # | ชื่อเรื่อง | ผู้แต่ง (ปี) | วารสาร | DOI / URL | สรุปย่อ (1–2 บรรทัดจากบทคัดย่อ) | สถานะ |
|---|---|---|---|---|---|---|
| 28 | Inventory control model for intermittent demand: a comparison of metaheuristics | Yuna, F., Erkayman, B., & Yılmaz, M. (2023) | *Soft Computing* | https://doi.org/10.1007/s00500-023-07871-0 | เปรียบเทียบอัลกอริทึมเมตาฮิวริสติก (รวมถึงกลุ่มวิวัฒนาการ/GA) ในการพยากรณ์และควบคุมคลังสินค้าสำหรับอุปสงค์ขาดช่วง | `[Abstract/Link]` |
| 29 | Demand forecasting model for time-series pharmaceutical data using shallow and deep neural network model | Rathipriya, R., Rahman, A. A. A., & Yoganandan, G. (2022) | *Neural Computing and Applications* | https://doi.org/10.1007/s00521-022-07889-9 | เปรียบเทียบโครงข่ายประสาทตื้นและลึกบนข้อมูลอนุกรมเวลาของผลิตภัณฑ์ยา 8 กลุ่มที่มีรูปแบบแนวโน้มและฤดูกาลต่างกัน | `[Abstract/Link]` |
| 30 | An intelligent algorithm for final product demand forecasting in pharmaceutical units | Amalnick, M. S., Habibifar, N., & Bastan, M. (2019) | *Int. J. System Assurance Eng. & Mgmt.* | https://doi.org/10.1007/s13198-019-00879-6 | เสนออัลกอริทึม 5 ขั้นตอนผสานการจัดกลุ่มกับโครงข่ายประสาทเพื่อพยากรณ์อุปสงค์ยาในหน่วยผลิต/กระจายยา | `[Abstract/Link]` |
| 31 | Deep learning-based approach for forecasting intermittent online sales | Ahmadov, Y., & Helo, P. (2023) | *Discover Artificial Intelligence* | https://doi.org/10.1007/s44163-023-00085-1 | พัฒนากรอบ Deep Learning สำหรับพยากรณ์ยอดขายแบบขาดช่วงหลายรายการ (Multi-SKU) และทดสอบบนข้อมูลจริง 17 อนุกรม | `[PDF]` `Ahmadov_2023_DiscoverAI_Intermittent_DL.pdf` |
| 32 | Change is safer: a dynamic safety stock model for inventory management of large manufacturing enterprise based on intermittent time series forecasting | Fan, L., Song, Z., & Cao, F. (2024) | *Journal of Intelligent Manufacturing* | https://doi.org/10.1007/s10845-024-02442-y | ออกแบบโมเดล Safety Stock แบบพลวัตที่ขับเคลื่อนด้วยพยากรณ์อนุกรมเวลาขาดช่วงเพื่อลดการสั่งฉุกเฉินและต้นทุนเก็บสต็อก | `[Abstract/Link]` |
| 33 | Predictive models for inventory optimization: a machine learning application for demand forecasting at a construction supplies distributor | Goulart, D. D. et al. (2026) | *Future Business Journal* | https://doi.org/10.1186/s43093-026-00807-8 | ประเมินโมเดล ML/AutoML บนข้อมูลอุปสงค์ขาดช่วงและมีฤดูกาล โดยใช้ชุดตัวชี้วัด RMSE, MAPE, MASE และ WAPE | `[PDF]` `Goulart_2026_FBJ_Inventory_ML.pdf` |
| 34 | Demand Forecasting of Retail Sales Using Data Analytics and Statistical Programming | Lalou, P., Ponis, S. T., & Efthymiou, O. K. (2020) | *Management & Marketing* | https://doi.org/10.2478/mmcks-2020-0012 | เปรียบเทียบวิธีพยากรณ์ทางสถิติและอัลกอริทึมข้อมูลบนอนุกรมเวลาหลาย SKU เพื่อการวางแผนคลังสินค้า | `[PDF]` `Lalou_2020_MMCKS_Retail_Forecast.pdf` |
| 35 | An autoregressive lag aware sparse transformer framework for demand forecasting | Surana, I., Ahuja, D., & Reddy, G. P. (2026) | *Discover Artificial Intelligence* | https://doi.org/10.1007/s44163-026-01204-4 | เสนอสถาปัตยกรรม Sparse Transformer แบบรับรู้ Lag สำหรับอนุกรมเวลาอุปสงค์ที่ไม่คงที่ | `[PDF]` `Surana_2026_DiscoverAI_SparseTransformer.pdf` |
| 36 | Primacy of feature engineering over architectural complexity for intermittent demand forecasting | Nathan, B. S. et al. (2026) | *Scientific Reports* | https://doi.org/10.1038/s41598-026-35197-y | ชี้ให้เห็นว่าการออกแบบคุณลักษณะ (Feature Engineering) มีผลเหนือกว่าความซับซ้อนของสถาปัตยกรรมโมเดลในข้อมูลขาดช่วง | `[Abstract/Link]` |
| 37 | Event-preserving feature engineering for intermittent demand forecasting using SHOS | Nathan, B. S. et al. (2026) | *Scientific Reports* | https://doi.org/10.1038/s41598-026-57129-6 | นำเสนอวิธีออกแบบคุณลักษณะที่รักษาเหตุการณ์การเกิดอุปสงค์ (Event-preserving) สำหรับอนุกรมที่มีศูนย์มาก | `[Abstract/Link]` |
| 38 | A hybrid grey wolf optimized eXtreme gradient boosting-based machine learning model for hospital pharmaceutical demand forecasting | Samniang, W. et al. (2026) | *Scientific Reports* | https://doi.org/10.1038/s41598-026-48590-4 | ใช้เมตาฮิวริสติก Grey Wolf Optimizer (GWO) ปรับจูน XGBoost สำหรับพยากรณ์อุปสงค์ยาในโรงพยาบาล | `[Abstract/Link]` |
| 39 | A machine learning framework for long-term forecasting of spare part demand in end-of-life product scenarios | Nathan, B. S. et al. (2025) | *Scientific Reports* | https://doi.org/10.1038/s41598-025-31171-2 | เสนอกรอบ ML ผสานฟังก์ชันเสื่อมถอย (Decay Function) สำหรับพยากรณ์อุปสงค์อะไหล่แบบขาดช่วงระยะยาว | `[Abstract/Link]` |
| 40 | Development and pilot evaluation of an electronic trigger-based surveillance model for sedative-hypnotic drug misuse in a tertiary hospital | Liu, J. et al. (2026) | *Scientific Reports* | https://doi.org/10.1038/s41598-026-63516-w | พัฒนาและประเมินระบบเฝ้าระวังแบบ Trigger อิเล็กทรอนิกส์เพื่อตรวจจับการใช้ยานอนหลับ/วัตถุออกฤทธิ์ผิดวัตถุประสงค์ในโรงพยาบาล | `[Abstract/Link]` |

---

### 4. IEEE Xplore — ประชุมวิชาการและวารสาร IEEE (9 รายการ | ตีพิมพ์ Peer-reviewed)

| # | ชื่อเรื่อง | ผู้แต่ง (ปี) | งานประชุม/วารสาร | DOI / URL | สรุปย่อ (1–2 บรรทัดจากบทคัดย่อ) | สถานะ |
|---|---|---|---|---|---|---|
| 41 | Decision-Oriented Probabilistic Demand Forecasting for Healthcare Supply Chains Using Quantile Regression Neural Networks | Elghomri, B. et al. (2026) | *IEEE CoDIT 2026* | https://doi.org/10.1109/CoDIT70676.2026.11630862 | ใช้ Quantile Regression Neural Network พยากรณ์เชิงความน่าจะเป็นสำหรับห่วงโซ่อุปทานยาภายใต้ความเสี่ยงของขาดและยาเหลือทิ้งที่ไม่สมมาตร | `[Abstract/Link]` |
| 42 | Monthly Pharmaceutical Demand Forecasting Using Statistical Holt Winters Model and Machine Learning-based Prophet Model | Nag, K., & Helal, M. (2025) | *IEEE IEEM 2025* | https://doi.org/10.1109/IEEM63636.2025.11357790 | เปรียบเทียบ Holt-Winters กับ Prophet บนข้อมูลอุปสงค์วัคซีนรายเดือน 3 ปี พร้อมวิเคราะห์ความไวต่อค่าผิดปกติ | `[Abstract/Link]` |
| 43 | Enhancing Holt-Winters Forecasting of PSEi Data With Genetic Algorithm and Cuckoo Search Algorithm: A Comparative Analysis | Navarro, M. M., & Navarro, B. B. (2023) | *IEEE IEEM 2023* | https://doi.org/10.1109/IEEM58616.2023.10406728 | ใช้ Genetic Algorithm และ Cuckoo Search ปรับหาพารามิเตอร์ปรับเรียบของ Exponential Smoothing (Holt-Winters) โดยตรง | `[Abstract/Link]` |
| 44 | Automated Machine Learning for Time Series Prediction | da Silva, F. R. et al. (2022) | *IEEE CEC 2022* | https://doi.org/10.1109/CEC55065.2022.9870305 | ใช้แนวทาง Evolutionary AutoML รวมโมเดลพยากรณ์อนุกรมเวลาอัตโนมัติโดยไม่ต้องปรับจูนด้วยมือ | `[Abstract/Link]` |
| 45 | Comparative Analysis of Machine Learning Models for Pharmaceutical Demand Forecasting | Ayush, K., Bahadurdesai, V. N., & Varma, N. R. (2025) | *IEEE CSITSS 2025* | https://ieeexplore.ieee.org/document/11294064/ | เปรียบเทียบ ARIMA/SARIMAX กับโมเดล ML/DL ในการพยากรณ์อุปสงค์ยาหลายช่วงเวลา | `[Abstract/Link]` |
| 46 | Supply Forecasting for a Pharmaceutical Distribution Company Using AutoML Techniques on Historical Sales Data | Omoora, E. S., & Nagem, T. (2026) | *IEEE MI-STA 2026* | https://ieeexplore.ieee.org/document/11511212/ | ประยุกต์ AutoML เพื่อคัดเลือกโมเดลและปรับไฮเปอร์พารามิเตอร์สำหรับพยากรณ์การกระจายยา | `[Abstract/Link]` |
| 47 | Application of Machine Learning in Predicting the Amount of Pharmaceutical Drugs Ordered for the Manufacturer | Lam, L. D. et al. (2023) | *IEEE ICHST 2023* | https://ieeexplore.ieee.org/document/10565367/ | ใช้ ML พยากรณ์ปริมาณการสั่งซื้อยาจำเป็นในห่วงโซ่อุปทานสาธารณสุขประเทศเวียดนาม | `[Abstract/Link]` |
| 48 | A Hybrid Linear Regression-XGBoost Model for Predicting Pharmaceutical Drug Demand | Ramadhan, W. et al. (2025) | *IEEE ICoICT 2025* | https://ieeexplore.ieee.org/document/11192880/ | พัฒนาโมเดลไฮบริด Linear Regression–XGBoost แยกตามรหัส ATC สำหรับอุปสงค์ยาที่ผันผวน | `[Abstract/Link]` |
| 49 | Data-Driven Machine Learning Approaches To Demand Forecasting In Supply Chain Management | Alrefaai, S., & Ermis, M. (2025) | *IEEE ACDSA 2025* | https://ieeexplore.ieee.org/document/11166032/ | ผสานค่าเฉลี่ยเคลื่อนที่ทางสถิติกับ ML บนผลิตภัณฑ์ยากว่า 240 รายการใน 6 กลุ่มยา | `[Abstract/Link]` |

---

### 5. PubMed & Europe PMC — การแพทย์ เภสัชกรรมโรงพยาบาล การตรวจจับการรั่วไหลยาควบคุม และ Alert Fatigue (14 รายการ | ดาวน์โหลด PDF ใหม่ 3 ไฟล์)

| # | ชื่อเรื่อง | ผู้แต่ง (ปี) | วารสาร | DOI / PubMed URL | สรุปย่อ (1–2 บรรทัดจากบทคัดย่อ) | สถานะ |
|---|---|---|---|---|---|---|
| 50 | Optimising hospital pharmacy inventory for high-value, intermittent-demand drugs using a machine-learning approach with LightGBM-Tweedie regression: a single-centre, retrospective study | Liu, Y. et al. (2026) | *BMJ Open* | https://doi.org/10.1136/bmjopen-2026-119366 / https://pubmed.ncbi.nlm.nih.gov/42901563/ | ใช้ LightGBM-Tweedie พยากรณ์และบริหารคลังยามูลค่าสูงที่มีอุปสงค์ขาดช่วงในโรงพยาบาล (ตรงโจทย์มาก) | `[Abstract/Link]` |
| 51 | The prediction of essential medicine demand using machine learning and traditional methods on EPSS Gondar hub 2018-2022 data | Biadigilign, T. M. et al. (2026) | *Exploratory Research in Clinical and Social Pharmacy* | https://doi.org/10.1016/j.rcsop.2026.100801 / https://pubmed.ncbi.nlm.nih.gov/42181022/ | เปรียบเทียบวิธีพยากรณ์แบบดั้งเดิมกับ ML บนข้อมูลการใช้ยาจำเป็น 5 ปีของคลังยาภูมิภาค | `[Abstract/Link]` |
| 52 | Detecting drug diversion in health-system data using machine learning and advanced analytics | Knight, T. et al. (2022) | *AJHP* | https://doi.org/10.1093/ajhp/zxac035 / https://pubmed.ncbi.nlm.nih.gov/35136913/ | พัฒนาและทดสอบวิธีตรวจจับการรั่วไหลยาควบคุม (Drug Diversion) ในระบบโรงพยาบาลด้วย ML และ Analytics | `[Abstract/Link]` |
| 53 | Insights from a National Survey on Controlled Substance Diversion Practices in U.S. Hospital Pharmacies: Opportunities for Enhanced Surveillance and Compliance | Bastow, S. S. et al. (2024) | *Pharmacy* | https://doi.org/10.3390/pharmacy12060183 / https://pubmed.ncbi.nlm.nih.gov/39728848/ | สำรวจแนวปฏิบัติการเฝ้าระวังการรั่วไหลยาควบคุมในโรงพยาบาลสหรัฐฯ ชี้จุดเสี่ยงและช่องว่างระบบเฝ้าระวัง | `[PDF]` `Pharmacy_2024_US_Hospital_Diversion_Survey.pdf` |
| 54 | Comparison of 3 Surveillance Methods to Detect Potential Controlled Substance Diversion in an Academic Medical Center | Derington, C. G. et al. (2020) | *Hospital Pharmacy* | https://doi.org/10.1177/0018578719844170 | เปรียบเทียบวิธีเฝ้าระวัง 3 แบบในการตรวจจับการเบิกจ่ายยาควบคุมผิดปกติในหอผู้ป่วยในของโรงพยาบาล | `[Abstract/Link]` |
| 55 | Vulnerabilities for Drug Diversion in the Handling, Data Entry, and Verification Tasks of 2 Inpatient Hospital Pharmacies: Clinical Observations and Healthcare Failure Mode and Effect Analysis | de Vries, M. et al. (2022) | *Journal of Patient Safety* | https://doi.org/10.1097/pts.0000000000000744 / https://pubmed.ncbi.nlm.nih.gov/32740137/ | วิเคราะห์ช่องโหว่การรั่วไหลยาควบคุมในขั้นตอนบันทึกข้อมูลและตรวจนับของห้องยาผู้ป่วยใน 2 แห่งด้วย HFMEA | `[Abstract/Link]` |
| 56 | National Hospital and Health-System Controlled Substances Drug Diversion Prevention & Surveillance Program Assessment Survey - 2021 | Fortier, C. R. (2024) | *AJHP* | https://doi.org/10.1093/ajhp/zxad222 / https://pubmed.ncbi.nlm.nih.gov/37756623/ | รายงานผลสำรวจระดับชาติของหัวหน้าเภสัชกรด้านโปรแกรมป้องกันและเฝ้าระวังยาควบคุมในโรงพยาบาล | `[Abstract/Link]` |
| 57 | User Experiences of Electronic Controlled Substance Surveillance Among Health Care Professionals in a Large Academic Hospital: Cross-Sectional Survey | Häkkinen, A. et al. (2026) | *Journal of Medical Internet Research (JMIR)* | https://doi.org/10.2196/94815 / https://pubmed.ncbi.nlm.nih.gov/42647071/ | สำรวจประสบการณ์ผู้ใช้บุคลากรทางการแพทย์ต่อระบบเฝ้าระวังยาควบคุมอิเล็กทรอนิกส์ในโรงพยาบาลขนาดใหญ่ | `[Abstract/Link]` |
| 58 | A Quantifiable 3D Closed-Loop Framework for Controlled Substance Safety in a HIMSS Electronic Medical Record Adoption Model (EMRAM) Stage 7 Hospital: Pre-Post Quality Improvement Study | Sun, N. et al. (2026) | *JMIR Medical Informatics* | https://doi.org/10.2196/98247 / https://pubmed.ncbi.nlm.nih.gov/42789927/ | นำเสนอกรอบควบคุมยาเสพติดแบบวงจรปิดเพื่อลดความคลาดเคลื่อนของการจดบันทึกมือและเพิ่มความโปร่งใสในการตรวจสอบย้อนกลับ | `[Abstract/Link]` |
| 59 | Machine Learning Approach to Reduce Alert Fatigue Using a Disease Medication-Related Clinical Decision Support System: Model Development and Validation | Poly, T. N. et al. (2020) | *JMIR Medical Informatics* | https://doi.org/10.2196/19489 / https://pubmed.ncbi.nlm.nih.gov/33211018/ | ใช้ ML ลดปัญหาความเหนื่อยล้าจากการแจ้งเตือน (Alert Fatigue) ในระบบช่วยตัดสินใจด้านยาของโรงพยาบาล | `[Abstract/Link]` |
| 60 | The potential for leveraging machine learning to filter medication alerts | Liu, S. et al. (2022) | *JAMIA* | https://doi.org/10.1093/jamia/ocab292 / https://pubmed.ncbi.nlm.nih.gov/34990507/ | ประเมินการใช้ ML กรองการแจ้งเตือนด้านยาที่มักถูกเพิกเฉยเพื่อเพิ่มความแม่นยำและความน่าเชื่อถือของการเตือน | `[Abstract/Link]` |
| 61 | Ability of machine-learning based clinical decision support system to reduce alert fatigue, wrong-drug errors, and alert users about look alike, sound alike medication | Chen, C. Y. et al. (2024) | *Computer Methods and Programs in Biomedicine* | https://doi.org/10.1016/j.cmpb.2023.107869 / https://pubmed.ncbi.nlm.nih.gov/37924770/ | พิสูจน์ประสิทธิภาพระบบแจ้งเตือนด้านยาด้วย ML ในการลด Alert Fatigue และความผิดพลาดด้านยา | `[Abstract/Link]` |
| 62 | A Service-Constrained Two-Stage Stochastic Programming Framework for Hospital Pharmacy Medication Supply Under Demand Uncertainty: Heterogeneous Demand, Conditional GARMA Scenarios, and Longitudinal Validation | Rojas, F., & Muñoz-Aguirre, L. A. (2026) | *Healthcare* | https://doi.org/10.3390/healthcare14193135 / https://pubmed.ncbi.nlm.nih.gov/42881573/ | ออกแบบกรอบ 2 ขั้นตอนสำหรับคลังยาโรงพยาบาลภายใต้อุปสงค์ต่างรูปแบบและความไม่แน่นอน พร้อมการตรวจสอบเชิงยาว | `[PDF]` `MDPI_Healthcare_2026_TwoStage_Hospital_Pharmacy.pdf` |
| 63 | Markov approach for inventory control with meta-heuristics in intermittent demand environment | Yuna, F., Erkayman, B., & Yılmaz, M. (2025) | *PLOS ONE* | https://doi.org/10.1371/journal.pone.0325658 / https://pubmed.ncbi.nlm.nih.gov/40493682/ | ผสานแบบจำลองมาร์คอฟกับเมตาฮิวริสติก (รวม GA) สำหรับควบคุมคลังสินค้าในสภาพแวดล้อมอุปสงค์ขาดช่วง | `[PDF]` `PLoSOne_2025_Markov_Metaheuristics_Intermittent.pdf` |

---

### 6. Crossref & Open-Access Journals / Top ML Conferences — MDPI, Wiley, Taylor & Francis, ACM, NeurIPS, HICSS, IAES, Frontiers, PeerJ (18 รายการ | ดาวน์โหลด PDF ใหม่ 8 ไฟล์)

| # | ชื่อเรื่อง | ผู้แต่ง (ปี) | วารสาร / งานประชุม | DOI | สรุปย่อ (1–2 บรรทัดจากบทคัดย่อ) | สถานะ |
|---|---|---|---|---|---|---|
| 64 | Reframing Demand Forecasting: A Two-Fold Approach for Lumpy and Intermittent Demand | Rožanec, J. M., Fortuna, B., & Mladenić, D. (2022) | *Sustainability* | https://doi.org/10.3390/su14159295 | แยกโจทย์อุปสงค์ขาดช่วงเป็น 2 ส่วน (การเกิดอุปสงค์ + ปริมาณเมื่อเกิด) ด้วย ML ให้ผลเด่นชัดในข้อมูล Lumpy/Intermittent | `[PDF]` `MDPI_Sustainability_2022_TwoFold_Intermittent.pdf` |
| 65 | Forecasting Intermittent Sales in Fashion Retail: A Two-Stage Machine Learning Approach | Yılmaz Sucuoğlu, B., Beyca, Ö. F., & Kosanoğlu, F. (2026) | *Forecasting* | https://doi.org/10.3390/forecast8040056 | เปรียบเทียบกรอบ ML แบบ 1 ขั้นตอนกับ 2 ขั้นตอน (Two-stage/Hurdle) เทียบเกณฑ์สถิติมาตรฐานบนข้อมูลขาดช่วง | `[PDF]` `MDPI_Forecasting_2026_TwoStage_Intermittent.pdf` |
| 66 | Synthetic Demand Flow Generation Using the Proximity Factor | Yalvac, E., & Kay, M. G. (2025) | *Forecasting* | https://doi.org/10.3390/forecast7010014 | เสนอวิธีสร้างข้อมูลอุปสงค์สังเคราะห์ (Synthetic Demand Generation) สำหรับทดสอบระบบคลังและเครือข่ายโลจิสติกส์ | `[PDF]` `MDPI_Forecasting_2025_Synthetic_Demand_Flow.pdf` |
| 67 | A Reproducible, Leakage-Free Pipeline for Censored Demand Forecasting and Inventory Optimization on FreshRetailNet-50K | Azar, J. (2026) | *Inventions* | https://doi.org/10.3390/inventions11050089 | ออกแบบไปป์ไลน์แบบทำซ้ำได้และไม่รั่วไหลข้อมูลสำหรับการพยากรณ์อุปสงค์ที่ถูกตัดทอนจากภาวะสต็อกหมด (Stockout Censoring) | `[PDF]` `MDPI_Inventions_2026_Censored_Demand_Pipeline.pdf` |
| 68 | Robust Interval Prediction of Intermittent Demand for Spare Parts Based on Tensor Optimization | Hong, K. et al. (2023) | *Sensors* | https://doi.org/10.3390/s23167182 | สร้างช่วงพยากรณ์ (Interval Prediction) ที่ทนทานต่อความผันผวนสำหรับอุปสงค์ขาดช่วง | `[PDF]` `Sensors_2023_Interval_Prediction_Intermittent.pdf` |
| 69 | Spare Parts Demand Forecasting Method Based on Intermittent Feature Adaptation | Fan, L. et al. (2023) | *Entropy* | https://doi.org/10.3390/e25050764 | แก้ปัญหาข้อมูลอนุกรมเดียวมีจุดที่ไม่เป็นศูนย์น้อยเกินไปด้วยการปรับคุณลักษณะข้ามอนุกรมขาดช่วง | `[PDF]` `Entropy_2023_Intermittent_Feature_Adaptation.pdf` |
| 70 | Enhancing Anomaly Detection in Maritime Operational IoT Time Series Data with Synthetic Outliers | Kim, H., & Joe, I. (2024) | *Electronics* | https://doi.org/10.3390/electronics13193912 | ศึกษาวิธีการฉีดค่าผิดปกติสังเคราะห์ (Synthetic Outliers/Anomaly Injection) เพื่อประเมินและยกระดับโมเดลตรวจจับความผิดปกติ | `[PDF]` `Electronics_2024_Anomaly_Synthetic_Outliers.pdf` |
| 71 | AI-based benchmarking framework for heterogeneous hospital pharmaceutical demand forecasting | Sunendar, N., Falgenti, K., & Gunawan, F. (2026) | *IJECE*, 16(5), 2847–2857 | https://doi.org/10.11591/ijece.v16i5.pp2847-2857 | เสนอกรอบเปรียบเทียบแบบรับรู้รูปแบบ (Regime-aware Benchmarking) สำหรับข้อมูลการใช้ยาโรงพยาบาลที่มีทั้งแบบฤดูกาล ผันผวน และขาดช่วง | `[PDF]` `IJECE_2026_Hospital_Drug_Benchmarking.pdf` |
| 72 | Feature-based intermittent demand forecast combinations: accuracy and inventory implications | Li, L., Kang, Y., Petropoulos, F., & Li, F. (2023) | *Int. J. Production Research* | https://doi.org/10.1080/00207543.2022.2153941 | ใช้คุณลักษณะอนุกรมเวลา (เช่น ADI, CV²) กำหนดน้ำหนักรวมพยากรณ์สำหรับอุปสงค์ขาดช่วง พร้อมวัดผลคลังสินค้า | `[Abstract/Link]` |
| 73 | A New Metric for Lumpy and Intermittent Demand Forecasts: Stock-keeping-oriented Prediction Error Costs | Martin, D., Spitzer, P., & Kühl, N. (2020) | *HICSS 2020* | https://doi.org/10.24251/hicss.2020.121 | เสนอตัวชี้วัด SPEC ที่ออกแบบเฉพาะสำหรับอุปสงค์ขาดช่วงและไม่สม่ำเสมอ สะท้อนต้นทุนของขาดและสต็อกเกิน | `[Abstract/Link]` |
| 74 | Minimizing the EXA-GP Graph-Based Genetic Programming Algorithm for Interpretable Time Series Forecasting | Murphy, J., & Desell, T. (2024) | *ACM GECCO 2024* | https://doi.org/10.1145/3638530.3664173 | ใช้ Genetic Programming แบบกราฟ (EXA-GP) พยากรณ์อนุกรมเวลาที่ตีความสมการได้ (Interpretable) | `[Abstract/Link]` |
| 75 | Conformal PID Control for Time Series Prediction | Angelopoulos, A., Candès, E., & Tibshirani, R. (2023) | *NeurIPS 2023* | https://doi.org/10.52202/075280-1000 | เสนอ Conformal PID Control สำหรับสร้างช่วงพยากรณ์อนุกรมเวลาที่ปรับตัวออนไลน์และรับประกันอัตราครอบคลุม (Coverage Guarantee) | `[Abstract/Link]` |
| 76 | Conformal Prediction for Time-series Forecasting with Change Points | Sun, S., & Yu, R. (2025) | *NeurIPS 2025* | https://doi.org/10.52202/085713-0410 | ขยาย Conformal Prediction ให้รับมือจุดเปลี่ยนโครงสร้าง (Change Points) ในอนุกรมเวลาได้ | `[Abstract/Link]` |
| 77 | Combination Forecast of Economic Chaos Based on Improved Genetic Algorithm | Yang, Y. (2021) | *Complexity* | https://doi.org/10.1155/2021/5544133 | ใช้ Improved Genetic Algorithm หาค่าน้ำหนักที่เหมาะสมสำหรับการรวมพยากรณ์หลายโมเดล | `[Abstract/Link]` |
| 78 | Hybrid machine learning forecasting for resilient and sustainable pharmaceutical supply chains under regulatory and seasonal disruption | Yahya, K., Safaei, M., & Al Dawsari, S. (2026) | *Frontiers in Artificial Intelligence* | https://doi.org/10.3389/frai.2026.1803863 | พัฒนาโมเดล ML ไฮบริดสำหรับพยากรณ์ห่วงโซ่อุปทานยาภายใต้แรงกระแทกด้านกฎระเบียบและฤดูกาล | `[Abstract/Link]` |
| 79 | Managing slow-moving item: a zero-inflated truncated normal approach for modeling demand | Rojas, F. et al. (2020) | *PeerJ Computer Science* | https://doi.org/10.7717/peerj-cs.298 | ใช้การแจกแจง Zero-Inflated Truncated Normal จำลองอุปสงค์สินค้าเคลื่อนไหวช้าและมีค่าศูนย์มาก | `[Abstract/Link]` |
| 80 | A new approach to forecasting intermittent demand based on the mixed zero-truncated Poisson model | Jiang, A. et al. (2020) | *Journal of Forecasting* | https://doi.org/10.1002/for.2614 | แยกข้อมูลขาดช่วงเป็นส่วนศูนย์กับส่วนไม่เป็นศูนย์ และใช้ Mixed Zero-Truncated Poisson ร่วมกับปัจจัยภายนอก | `[Abstract/Link]` |
| 81 | Intermittent demand forecasting in the Enterprise: Empirical verification | Doszyń, M. (2019) | *Journal of Forecasting* | https://doi.org/10.1002/for.2575 | ตรวจสอบวิธีพยากรณ์อุปสงค์ขาดช่วงเชิงประจักษ์และชี้ข้อจำกัดเมื่อจำนวนจุดที่ไม่เป็นศูนย์มีน้อย | `[Abstract/Link]` |

---

### 7. arXiv — พรีปรินต์แนวหน้า (3 รายการ | สถานะพรีปรินต์รองเท่านั้น | ดาวน์โหลด PDF ใหม่ครบ 3 ไฟล์)

| # | ชื่อเรื่อง | ผู้แต่ง (ปี) | arXiv ID / URL | สรุปย่อ (1–2 บรรทัดจากบทคัดย่อ) | สถานะ |
|---|---|---|---|---|---|
| 82 | Intelligent Routing for Sparse Demand Forecasting: A Comparative Evaluation of Selection Strategies | Zhang, Q. (2025) | https://arxiv.org/abs/2506.14810v2 | เสนอกรอบ Model-Router เปรียบเทียบกลยุทธ์คัดเลือกโมเดลสำหรับอุปสงค์เบาบาง (เชื่อมโยงตรงกับ ADI–CV² Router) | `[PDF]` `ArXiv_2025_Intelligent_Routing_Sparse_Demand.pdf` |
| 83 | Switch-Hurdle: A MoE Encoder with AR Hurdle Decoder for Intermittent Demand Forecasting | Muşat, F., & Căbuz, S. (2026) | https://arxiv.org/abs/2602.22685v1 | สถาปัตยกรรม Hurdle Decoder แยกการเกิดอุปสงค์กับขนาดอุปสงค์สำหรับอนุกรมที่มีศูนย์ยาวต่อเนื่อง | `[PDF]` `ArXiv_2026_SwitchHurdle_Intermittent_Demand.pdf` |
| 84 | Coverage as a Constraint: Learning Dual-Ascent Calibration for Conformal Quantile Forecasting | Wang, Z. et al. (2026) | https://arxiv.org/abs/2612.07369v1 | ปรับเทียบช่วงพยากรณ์ Quantile ด้วย Conformal Prediction แบบกำหนดเงื่อนไขอัตราครอบคลุมโดยตรง | `[PDF]` `ArXiv_2026_Conformal_Quantile_Forecasting.pdf` |

---

### 8. เอกสารกฎหมายและแบบฟอร์มทางการ อย. / ราชกิจจานุเบกษา (3 รายการ | หน่วยงานรัฐ)

| # | ชื่อกฎหมาย / เอกสาร | หน่วยงาน / แหล่งประกาศ | สาระสำคัญที่เกี่ยวข้องกับโครงงาน | สถานะ |
|---|---|---|---|---|
| 85 | กฎกระทรวง การอนุญาตจำหน่ายหรือมีไว้ในครอบครองซึ่งยาเสพติดให้โทษในประเภท 2 พ.ศ. 2563 | ราชกิจจานุเบกษา เล่ม 137 ตอนที่ 95 ก (16 พ.ย. 2563) | ข้อ 17 กำหนดให้ผู้รับอนุญาต/สถานพยาบาลจัดทำบัญชีและรายงานรับ-จ่ายยาเสพติดให้โทษประเภท 2 ตามแบบที่เลขาธิการ อย. กำหนด และเก็บรักษาไม่น้อยกว่า 5 ปี | `เอกสารราชการ/กฎหมาย` (รอเก็บลิงก์ตรง `ratchakitcha.soc.go.th` ใน Phase 2) |
| 86 | ประกาศกระทรวงสาธารณสุข เรื่อง ระบุชื่อยาเสพติดให้โทษในประเภท 2 พ.ศ. 2565 | ราชกิจจานุเบกษา เล่ม 139 ตอนพิเศษ 253 ง (25 ต.ค. 2565) | ออกตามประมวลกฎหมายยาเสพติด พ.ศ. 2564 ระบุรายชื่อยาเสพติดให้โทษประเภท 2 ที่ใช้ทางการแพทย์ (เช่น Morphine, Fentanyl, Pethidine, Methadone, Oxycodone) | `เอกสารราชการ/กฎหมาย` |
| 87 | แบบฟอร์มบัญชีรับ-จ่าย (แบบ บ.ย.ส. 2 / ว.จ. 2–จ1) และแบบรายงานประจำเดือน/ประจำปี (แบบ ร.ย.ส. 2 / ว.จ. 2/เดือน) | กองควบคุมวัตถุเสพติด สำนักงานคณะกรรมการอาหารและยา (อย.) (`narcotic.fda.moph.go.th`) | กำหนดรูปแบบการลงรายการรับ-จ่าย คงเหลือ และการส่งรายงานประจำเดือนภายใน 30 วันหลังสิ้นเดือนสำหรับสถานพยาบาล | `เอกสารราชการ/กฎหมาย` |

---

## ส่วนที่ C: แผนที่เชื่อมโยงเข้าสถาปัตยกรรม 5 ส่วน (สำหรับคัดเลือกอ่านละเอียดใน Phase 2)

- **ส่วนที่ 0 Data Sources (Synthetic + Hospital + อย.):** #1, #2, #8, #9, #66, #70, #85–#87
- **ส่วนที่ 1 Prep Layer (Stockout Filter, ADI–CV² Router, Feature Eng., Rolling Origin):** #17, #23, #24, #36, #37, #67, #71, #82
- **ส่วนที่ 2 Model Layer (SES/TSB, GA+SES/TSB, GA/GP, Two-Stage/Hurdle, Conformal/Quantile Alert):**
  - *GA / Metaheuristics / GP:* #21, #22, #28, #38, #43, #44, #63, #74, #77
  - *Intermittent / Hospital Drug / Two-Stage:* #10–#14, #16, #25, #50, #51, #62, #64, #65, #69, #72, #79, #80, #83
  - *Quantile / Conformal / Diversion & Alert Fatigue:* #40, #41, #52–#61, #68, #75, #76, #84
- **ส่วนที่ 3 Eval Layer (Benchmarks & Metrics):** G1–G7, G10, G11, #15, #26, #27, #33, #73, #81
- **ส่วนที่ 4 Local App (Hospital Workflow, Compliance, Alert UX):** #2, #3, #53, #55, #57, #58, #59, #61

---

## ส่วนที่ D: รายการไฟล์ PDF ใหม่ 22 ไฟล์ที่ดาวน์โหลดเพิ่มใน `research/papers/`

*(คงไฟล์เดิมทั้ง 17 ไฟล์ไว้ครบ รวมทั้งหมด 39 ไฟล์ไม่ซ้ำกัน)*

1. `Chanto_2026_TJPP_Narcotic_Shortages_Review.pdf` (ThaiJO)
2. `Sukhanon_2026_IJPS_ScheduleII_Sunpasitthiprasong.pdf` (ThaiJO)
3. `Rattanasiha_2025_TJPP_Sriboonruang_Forecast.pdf` (ThaiJO)
4. `Ahmadov_2023_DiscoverAI_Intermittent_DL.pdf` (SpringerLink)
5. `Goulart_2026_FBJ_Inventory_ML.pdf` (SpringerLink)
6. `Lalou_2020_MMCKS_Retail_Forecast.pdf` (SpringerLink)
7. `Surana_2026_DiscoverAI_SparseTransformer.pdf` (SpringerLink)
8. `Pharmacy_2024_US_Hospital_Diversion_Survey.pdf` (PubMed / MDPI OA)
9. `MDPI_Healthcare_2026_TwoStage_Hospital_Pharmacy.pdf` (PubMed / MDPI OA)
10. `PLoSOne_2025_Markov_Metaheuristics_Intermittent.pdf` (Europe PMC / PLOS ONE OA)
11. `MDPI_Sustainability_2022_TwoFold_Intermittent.pdf` (Crossref / MDPI OA)
12. `MDPI_Forecasting_2026_TwoStage_Intermittent.pdf` (Crossref / MDPI OA)
13. `MDPI_Forecasting_2025_Synthetic_Demand_Flow.pdf` (Crossref / MDPI OA)
14. `MDPI_Inventions_2026_Censored_Demand_Pipeline.pdf` (Crossref / MDPI OA)
15. `Sensors_2023_Interval_Prediction_Intermittent.pdf` (Europe PMC / MDPI OA)
16. `Entropy_2023_Intermittent_Feature_Adaptation.pdf` (Europe PMC / MDPI OA)
17. `Electronics_2024_Anomaly_Synthetic_Outliers.pdf` (Crossref / MDPI OA)
18. `IJECE_2026_Hospital_Drug_Benchmarking.pdf` (Crossref / IJECE OA)
19. `Ke_2017_NeurIPS_LightGBM.pdf` (NeurIPS Proceedings OA)
20. `ArXiv_2025_Intelligent_Routing_Sparse_Demand.pdf` (arXiv)
21. `ArXiv_2026_SwitchHurdle_Intermittent_Demand.pdf` (arXiv)
22. `ArXiv_2026_Conformal_Quantile_Forecasting.pdf` (arXiv)
