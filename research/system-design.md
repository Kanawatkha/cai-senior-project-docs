# เอกสารออกแบบสถาปัตยกรรมระบบ: NarcoForecast v2

**อัปเดตล่าสุด:** 2026-12-20  
**ไดอะแกรมหลัก:** [`report/figures/overview.drawio`](../report/figures/overview.drawio) (หน้า 3 `สถาปัตยกรรมระบบ` → [`report/figures/architecture.png`](../report/figures/architecture.png))  
**ฐานหลักฐานวรรณกรรม:** [`research/literature-screening.md`](literature-screening.md) (126 แหล่งย่อย / เกี่ยวข้อง 69 แหล่ง) และ [`research/literature-extraction.md`](literature-extraction.md) (อ่านฉบับเต็มครบ 43/43 ไฟล์ PDF)

---

## 1. ปัญหาและเป้าหมายของระบบ (Problem → Solution)

- **บริบทปัญหาจริง:** โรงพยาบาลชุมชนในประเทศไทยมียาเสพติดให้โทษประเภท 2 (ยส.2) เพียง **3–13 รายการ** (`Lapjit & Chadbunchachai 2020`) โดย 91% ของ Morphine อยู่ใน รพ.รัฐ และใช้มากที่สุดในงานดูแลแบบประคับประคอง (Palliative Care 55.6%, `Jaroonwattana 2020`) ปริมาณการจ่ายรายสัปดาห์มีค่าน้อย ไม่สม่ำเสมอ และมีสัปดาห์ที่เป็นศูนย์จำนวนมาก
- **ปัญหา 4 ข้อที่ระบบรองรับ:**
  1. ข้อมูลการใช้ยาเป็นอุปสงค์ขาดช่วง (Intermittent / Lumpy) มีค่าศูนย์สูง *(ต้นเหตุเชิงข้อมูล)*
  2. ไม่ทราบปริมาณการใช้ล่วงหน้าสัปดาห์ถัดไป *(แก้โดยตรงด้วยการพยากรณ์รายสัปดาห์)*
  3. เคยเกิดเหตุยาขาดคลังและยาสูญหาย โดยมักทราบเมื่อยาหมดหรือตรวจนับ *(ช่วยบรรเทาให้ตรวจพบเร็วขึ้น)*
  4. ไม่มีสัญญาณเตือนเมื่อปริมาณการใช้สูงผิดปกติ เช่น มอร์ฟีนขาดคลังจากการสั่งใช้ที่ไม่เหมาะสม *(แก้โดยตรงด้วยการแจ้งเตือนเกินขอบบน Conformal 90%/95%)*
- **ชิ้นงานส่งมอบ:** **`Local Dashboard (Streamlit)`** รันออฟไลน์ 100% บนเครื่อง (ไม่ส่งข้อมูลผู้ป่วยออกนอกโรงพยาบาล) สำหรับผู้ใช้ปลายทางคือ **แพทย์ที่ปรึกษาร่วม**

---

## 2. แผนที่การเลือกวิธีจากงานวิจัย (Research Landscape: 4 Data Regimes)

จากการทบทวนและสกัดข้อมูลฉบับเต็ม 43 งานวิจัย สามารถจำแนกกลุ่มข้อมูลตั้งต้นกับตระกูลโมเดลที่เหมาะสมออกเป็น **4 บริบทข้อมูล (Data Regimes)** เพื่อยืนยันเหตุผลในการเลือกวิธีของโครงงาน (แสดงเป็นแถบด้านบนสุดใน `architecture.png` หน้า 3):

| กลุ่มบริบทข้อมูล (Data Regime) | ตระกูลโมเดลที่เหมาะตามงานวิจัย | งานวิจัยอ้างอิง | สถานะในโครงงาน |
|---|---|---|---|
| **1. Sparse / Low-Volume** *(3–13 รายการ, ศูนย์เยอะ — รพ.ชุมชน)* | **Intermittent Stat + GA + Conformal** (`SES, TSB, GA+SES/TSB, Conformal Alert`) | `Kalaya 2019`, `Prestwich 2021`, `Lapjit 2020`, `Angelopoulos 2023`, `Nathan 2026` | **Selected (เลือกเป็นแกนหลัก)** |
| **2. Seasonal / Long** *(ใช้สม่ำเสมอ, ฤดูกาลชัด, 3–10 ปี)* | **Classical Seasonal** (`SARIMAX, ETS`) | `Sunendar 2026`, `Almaktoom 2025` | ไม่เลือกเป็นแกน *(ข้อมูล ยส.2 มีศูนย์มากและสั้น; `ARIMA` แพ้หนักใน `Liu 2026` wMAPE 80.44%)* |
| **3. High-Volume / Multi-Var** *(หลายร้อย–พันยา + ตัวแปรเสริม — รพ.ใหญ่)* | **Global Tree / ML** (`LightGBM, XGBoost, CatBoost`) | `Liu 2026`, `Samniang 2026`, `Kislinskii 2026` | ไม่เลือกเป็นแกน *(ดึง **`LightGBM-Tweedie`** มาเป็นตัวเทียบใน Eval Layer)* |
| **4. High-Freq / Massive** *(รายวัน/ชม., หลายหมื่นอนุกรม)* | **Deep Learning & Foundation** (`LSTM, TFT, Chronos/TimesFM`) | `Yılmaz Sucuoğlu 2026`, `Zhang 2025`, `Chin 2026` | ไม่เลือก *(งานปี 2026 ยืนยันว่า DL/Zero-shot แพ้วิธีเบา ๆ บนข้อมูลขาดช่วงจำนวนน้อย)* |

### การจำแนกย่อย 4 รูปแบบอุปสงค์ในระบบ (`ADI–CV² Matrix`, Syntetos & Boylan 2005)
ภายในโมดูล `ADI–CV² Router` ระบบตรวจหน้าตาของยาแต่ละรายการก่อนส่งเข้าโมเดลโดยอัตโนมัติ (`Jaikla 2027`, `Liu 2026`):
- **Smooth** ($ADI < 1.32, CV^2 < 0.49$) และ **Erratic** ($ADI < 1.32, CV^2 \ge 0.49$) → ส่งเข้า **`SES`** (และกลุ่ม Track 2–3)
- **Intermittent** ($ADI \ge 1.32, CV^2 < 0.49$) และ **Lumpy** ($ADI \ge 1.32, CV^2 \ge 0.49$) → ส่งเข้า **`TSB`** (และกลุ่ม Track 2–3)

---

## 3. สถาปัตยกรรมระบบ NarcoForecast v2 (5 ส่วน · 1 บล็อก = 1 โมดูล `.py`)

| ส่วน | บล็อกในไดอะแกรม (`architecture.png`) | โมดูลโค้ด (`.py` ที่วางแผน) | หน้าที่หลักและหลักฐานงานวิจัย |
|---|---|---|---|
| **0. Data Sources** | `Synthetic Generator` | `src/data/synthetic_gen.py` | จำลองข้อมูล 104 สัปดาห์ 4 กลุ่ม ADI–CV² ด้วย Compound Poisson–Exp (`Ahmadov & Helo 2023`, ช่วงค่า `Kalaya 2019`) + จำลองสัปดาห์ยาหมด + ฉีดผิดปกติ 2 แบบ (**Point Spike** & **Sustained Shift**, `Kim & Joe 2024`) |
| | `Hospital Data` | `src/data/hospital_loader.py` | โหลด CSV/Excel โครงสร้างตรงกับแบบฟอร์ม อย. พ.ศ. 2568 (`บ.ย.ส. 2/ว.จ. 2–จ1`: `วัน เดือน ปี`, `ชื่อและความแรง`, `Lot`, `ชื่อ-สกุล/บัตรประชาชน`, `ยอดยกมา/รับ/จ่าย/คงเหลือ`) |
| **1. Prep Layer** | `Weekly Agg` | `src/prep/weekly_agg.py` | รวมยอดจ่ายรายสัปดาห์ต่อรายการยา + ตัดรายการคืนยา (`Liu 2026`) และเติมศูนย์เฉพาะสัปดาห์ที่ `คงเหลือ > 0` |
| | `Stockout Filter` | `src/prep/stockout_filter.py` | แยกศูนย์เทียมจากสัปดาห์ที่ `คงเหลือ = 0` ออกจากศูนย์ธรรมชาติ **ทั้งชุดฝึกและชุดทดสอบ** (`Svetunkov & Sroginis 2025`, `Azar 2026`) |
| | `ADI–CV² Router` | `src/prep/adi_cv2_router.py` | จำแนก 4 กลุ่ม `Smooth / Erratic → SES` และ `Intermittent / Lumpy → TSB` (`Syntetos & Boylan 2005`, `Jaikla 2027`, `Zhang 2025`) |
| | `SHOS Features` | `src/prep/shos_features.py` | สร้างฟีเจอร์ปรับเรียบโอกาสเกิด–ขนาด + Lag/Recency (`Nathan et al. 2026` *Sci. Rep.* ชนะ Two-Stage $p<0.001$; `Li et al. 2023`) |
| | `Rolling Origin` | `src/prep/rolling_origin.py` | แบ่งหน้าต่างฝึก–ทดสอบตามลำดับเวลาแบบไม่รั่วไหล (`Hyndman & Athanasopoulos 2021`, `Sunendar 2026`) |
| **2. Model Layer** | `SES / TSB` *(Track 1)* | `src/models/ses_tsb.py` | **Baseline หลัก** จูนมาตรฐาน (`Jamroenkhajonsuk 2022`, `Kalaya 2019`, `Prestwich 2021`) |
| | `GA + SES/TSB` *(Track 2)* | `src/models/ga_hybrid.py` | ใช้ GA เฉพาะโจทย์ที่ Grid Search/สูตรปิดทำไม่ได้ (`Vallejo-Huanga 2026`): จูน Custom Loss **`SPEC`** (`Martin 2020`) และหาค่าน้ำหนัก **`GA Weighted Ensemble`** (`Wang 2024`, `Gnanaprasanambikai 2026`) พร้อม Multi-seed (`Sakib 2025`) |
| | `GA Standalone` *(Track 3)* | `src/models/ga_standalone.py` | ใช้ GA คัดฟีเจอร์/Lag (จาก SHOS) + หาสัมประสิทธิ์ Regression ภายใต้ Custom Loss พร้อม Ablation & Multi-seed (`Tu 2025`, `Sakib 2025`) |
| | `Conformal Alert` | `src/models/conformal_alert.py` | **One-Sided Conformal Quantile Tracking (90% / 95% P-Control)** ($q_{t+1} = q_t + \eta(\text{err}_t - \alpha)$ ตาม `Angelopoulos 2023` NeurIPS, `Wang 2026`) แก้หางสั้นของ Tweedie (`Damato 2025`) |
| **3. Eval Layer** | `Benchmark Models` | `src/eval/benchmarks.py` | คู่เทียบ 6 ตัว: `Naïve`, `Croston`, `IMAPA`, `Linear Regression`, `LightGBM-Tweedie` (`Ke 2017`, `Liu 2026`), และ **`Simple Avg`** (คู่เทียบ Ablation ตรงของ GA Ensemble ตาม `Wang 2024` *EJOR*) |
| | `Eval & Stat Audit` | `src/eval/metrics_audit.py` | วัดผลแยกตาม 4 กลุ่ม ADI–CV²: `MASE`, `wMAPE`, `RMSSE`, **`SPEC`** ($r=0.912$ กับต้นทุนคลัง), `Bias`, `Coverage`, `Pinball Loss`, `Recall/Precision`, `False Alarm` + ทดสอบนัยสำคัญ **`Paired Wilcoxon`** (`Azar 2026`, `Sunendar 2026`) |
| **4. Local App** | `PDPA Filter` | `src/app/pdpa_filter.py` | ตัดคอลัมน์ระบุตัวบุคคล (`ชื่อ-สกุล`, `เลขบัตรประชาชน`, `HN`, `ผู้เบิก`, `ผู้คืน`) ทันทีตั้งแต่โหลดไฟล์ในเครื่อง |
| *(Offline)* | `Local Dashboard` | `src/app/dashboard.py` | อินเทอร์เฟซ **Streamlit** รันออฟไลน์ ไม่เพิ่มภาระกรอกเอกสาร (`Sukhanon 2026`, `Rattanasiha 2025`) |
| | `Chart & Tiered Alerts` | `src/app/alerts_view.py` | กราฟเปรียบเทียบยอดจริงกับพยากรณ์ + แจ้งเตือน 2 ระดับ (**สีเหลือง 90%** เฝ้าระวัง / **สีแดง 95% หรือเกินติดกัน $\ge 2$ สัปดาห์**) ลด Alert Fatigue (`Poly 2020`, `Sun 2026`) |
| | `CSV Export` | `src/app/exporter.py` | ส่งออกสรุปรายการแจ้งเตือน (ไร้ข้อมูลผู้ป่วย) + **ร่างตารางรายงานประจำเดือน `ร.ย.ส. 2/ว.จ. 2–จ1`** |

> **นโยบายทรัพยากรประมวลผล:** พัฒนาและรันหลักบนโน้ตบุ๊ก (Python 3.13 + Streamlit ออฟไลน์) · สามารถใช้ **Google Colab Pro** เสริมเฉพาะงานทดลอง **Synthetic Data & GA Multi-seed** เท่านั้น (**ห้าม**นำข้อมูลจริงของโรงพยาบาลขึ้นคลาวด์โดยเด็ดขาด)

---

## 4. คู่มือหน้าแผนภาพใน `report/figures/overview.drawio`

| หน้า | ชื่อแท็บ | ไฟล์ภาพส่งออก | สไตล์และการใช้งาน |
|---:|---|---|---|
| 1 | `ภาพรวมโครงงาน` | `report/figures/overview.png` | ขาว-ดำ ทางการ (ISO 5807, กว้าง ~600 px) สำหรับลงเล่มรายงาน Word *(รอปรับเนื้อหาให้ตรง v2 ก่อนลงเล่ม)* |
| 2 | `ปัญหาและขอบเขต` | `report/figures/plan-overview.png` | แผนภาพสรุป 7 ประเด็นช่วงวางแผนเบื้องต้น |
| 3 | `สถาปัตยกรรมระบบ` | `report/figures/architecture.png` | ฉบับ v2 เดิม (เก็บไว้เทียบ รอผู้ใช้สั่งลบเมื่อยืนยันหน้า 4) |
| 4 | **`สถาปัตยกรรมระบบ 2`** | **`report/figures/architecture-v2.png`** | **ตัวหลักรวมภาพรวมทั้งหมดสไตล์ AWS Open-Canvas (ลดกล่องซ้อน เหลือเฉพาะกรอบระบบหลัก + `Forecast Tracks`):** รวม 4 Data Regimes + โมเดลที่เลือก/เทียบ/ตัดออก + ครบทั้ง 5 ส่วน (`0. Data Sources` → `1. Prep` → `2. Model & Alert` → `3. Eval` → `4. Local App Offline` → แพทย์ที่ปรึกษาร่วม) |
