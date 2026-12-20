# เอกสารออกแบบสถาปัตยกรรมระบบ: NarcoForecast v2

**อัปเดตล่าสุด:** 2026-12-20  
**ไดอะแกรมหลัก:** [`report/figures/overview.drawio`](../report/figures/overview.drawio) (หน้าเดียว `System Architecture` → [`report/figures/architecture-v2.png`](../report/figures/architecture-v2.png))  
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

## 4. คู่มือแผนภาพใน `report/figures/overview.drawio`

| หน้า | ชื่อแท็บ | ไฟล์ภาพส่งออก | สไตล์และการใช้งาน |
|---:|---|---|---|
| 1 | **`System Architecture`** | **`report/figures/architecture-v2.png`** | **ตัวหลักรวมภาพรวมทั้งหมดสไตล์ AWS Open-Canvas (ลดกล่องซ้อน เหลือเฉพาะกรอบระบบหลัก + `Forecast Tracks`):** รวม 4 Data Regimes + โมเดลที่เลือก/เทียบ/ตัดออก + ครบทั้ง 5 ส่วน (`0. Data Sources` → `1. Prep` → `2. Model & Alert` → `3. Eval` → `4. Local App Offline` พร้อมสายข้อมูลจริง `PDPA Filter → Weekly Agg → ... → Conformal Alert → Local Dashboard` → แพทย์ที่ปรึกษาร่วม) *(ลบหน้าเก่า 1–3 ออกหมดแล้วเมื่อ 2026-12-20)* |


---

## 5. รายละเอียดเชิงลึกแต่ละโมดูลตามสายข้อมูล (Module-by-Module IPO Specification)

> รายละเอียดด้านล่างเรียงตามทิศทางลูกศรใน [`report/figures/architecture-v2.png`](../report/figures/architecture-v2.png) ครบทั้ง **17 โมดูล** (2 Data Sources + 15 โมดูล `.py` ภายใน) โดยแบ่งตาม 2 สายไหลข้อมูลจริงคือ **(ก) สายวิจัยและทดลอง (Core Pipeline & Experiment)** และ **(ข) สายใช้งานจริงออฟไลน์ (Local Application Offline)**

### ภาพรวมการไหลของข้อมูล 2 สาย (End-to-End Data Flows)

```text
[สายที่ 1: Experiment]
Synthetic Generator ─► Weekly Agg ─► Stockout Filter ─► ADI–CV² Router ─► SHOS Features ─► Rolling Origin
                                                                                                ├──► Forecast Tracks (3 Tracks) ─► Conformal Alert ─┐
                                                                                                └──► Benchmark Models (6) ──────────────────────────┤
                                                                                                                                                    ▼
                                                                                                                                            Eval & Stat Audit

[สายที่ 2: Local App Offline]
Hospital Data (บ.ย.ส. 2) + แพทย์ที่ปรึกษาร่วม ─► PDPA Filter ──(Clean Data)──► Weekly Agg ─► ... ─► Conformal Alert
                                                     │                                                    │
                                                (App Session)                                   (Forecast + Upper 90%/95%)
                                                     ▼                                                    ▼
                                              Local Dashboard (Streamlit) ◄───────────────────────────────┘
                                                     │
                                                     ▼
                                          Chart & Tiered Alerts ─► CSV Export ─╌► Summary Feedback (แพทย์)
```

---

### ส่วนที่ 0: Data Sources (2 โมดูลต้นทาง)

#### โมดูล 0.1 `Synthetic Generator` (`src/data/synthetic_gen.py`)
- **รับ Input จาก:** ไฟล์ตั้งค่าพารามิเตอร์การจำลอง (`config/sim_config.yaml` — จำนวนรายการยา 3–13 รายการ, ความยาว 104 สัปดาห์, ช่วงค่า `ADI` และ `CV²`, อัตราเกิด Stockout, รูปแบบ Anomaly Injection, และ `random_seed`)
- **กระบวนการภายใน (Process):**
  1. สร้างอนุกรมเวลาอุปสงค์รายสัปดาห์ครอบคลุมทั้ง **4 กลุ่ม `ADI–CV²`** ด้วยการแจกแจง **Compound Poisson–Exponential** (แยกสร้างช่วงห่างการเกิดอุปสงค์กับขนาดเมื่อเกิด, `Ahmadov & Helo 2023`) โดยกำหนดช่วงค่ากลุ่ม Lumpy ให้อิงบริบท รพ.ชุมชนไทย (`Kalaya et al. 2019`: $ADI \in [1.76, 2.02], CV \in [1.30, 1.75]$)
  2. จำลองเหตุการณ์ **Stockout (ยาขาดคลัง)** โดยสุ่มสัปดาห์ที่ `balance_after = 0` และตัดทอนยอดจ่าย (`dispensed_qty`) ให้เป็นศูนย์เทียม พร้อมติดป้ายความจริง `is_true_stockout = True`
  3. ทำ **Anomaly Injection 2 รูปแบบ** (`Kim & Joe 2024`) เฉพาะในช่วง Test:
     - **Point Spike:** เบิกพุ่งผิดปกติ 1 สัปดาห์ (เช่น 2.5–4 เท่าของค่าปกติ) แทนเหตุการณ์ยาสูญหาย/รั่วไหลเฉียบพลัน
     - **Sustained Shift:** ยอดเบิกสูงผิดปกติต่อเนื่อง 3–4 สัปดาห์ แทนเหตุการณ์สั่งใช้ที่ไม่เหมาะสมต่อเนื่อง
  4. ตรวจความสมจริงของข้อมูลจำลอง (Synthetic Realism Audit แนว `Chin et al. 2026`: ตรวจสัดส่วนศูนย์, `ADI`, `CV²` จริงที่สุ่มได้)
- **ได้ Output:** `DataFrame` รายการจ่ายยาสังเคราะห์ (`date`, `drug_id`, `drug_name`, `dispensed_qty`, `returned_qty`, `balance_after`, `is_true_stockout`, `is_true_anomaly`, `anomaly_type`)
- **ส่งต่อไปที่:** โมดูล 1.1 `Weekly Agg` *(เส้น `Simulated + Anomaly`)*
- **กันพลาด / แผนสำรอง (Fallback):** ล็อก `random_seed` คงที่ทุกการทดลองเพื่อให้ทำซ้ำได้ 100% (Reproducible) และบังคับให้ `dispensed_qty >= 0` เสมอ

#### โมดูล 0.2 `Hospital Data` (`src/data/hospital_loader.py`)
- **รับ Input จาก:** ไฟล์ `CSV` หรือ `Excel (.xlsx)` ที่แพทย์ที่ปรึกษาร่วมนำเข้าในเครื่องออฟไลน์ ตามโครงสร้างบัญชีรับ–จ่ายยาเสพติดให้โทษประเภท 2 ของ อย. พ.ศ. 2568 (`บ.ย.ส. 2/ว.จ. 2–จ1`)
- **กระบวนการภายใน (Process):**
  1. อ่านไฟล์รองรับรหัสอักขระ `UTF-8`, `UTF-8-SIG`, `TIS-620/CP874` และรูปแบบวันที่ทั้ง พ.ศ. และ ค.ศ.
  2. จับคู่ชื่อคอลัมน์ (Schema Mapping) ให้เป็นชื่อมาตรฐานภายใน: `date` (วัน เดือน ปี), `drug_name` (ชื่อและความแรง), `lot_no` (เลขที่/รุ่นที่ผลิต), `received_qty` (รับ), `dispensed_qty` (จ่าย), `returned_qty` (คืนยา — ถ้ามี), `balance_after` (คงเหลือหลังรายการ), `unit` (หน่วย)
  3. ตรวจสอบคอลัมน์ระบุตัวบุคคล (`ชื่อ-สกุล`, `เลขบัตรประชาชน`, `HN`, `ผู้เบิก`, `ผู้คืน`) เพื่อส่งต่อไปคัดทิ้งทันที
- **ได้ Output:** `Raw DataFrame` (อยู่ในหน่วยความจำชั่วคราวเท่านั้น ไม่เขียนไฟล์ดิบที่มีข้อมูลส่วนบุคคลลงดิสก์) + รายงานสถานะคอลัมน์ (`has_balance_col`, `has_return_col`)
- **ส่งต่อไปที่:** โมดูล 4.1 `PDPA Filter` *(เส้น `Raw CSV`)*
- **กันพลาด / แผนสำรอง (Fallback):** ถ้าชื่อคอลัมน์ในไฟล์ รพ. ไม่ตรงเป๊ะ ให้แสดงหน้าจอ Map คอลัมน์ใน Streamlit · ถ้าไม่มีคอลัมน์ `balance_after` ให้ตั้งแฟล็ก `has_balance_col = False` เพื่อเปิดแผนสำรองชั้นที่ 1 ใน `Stockout Filter`

---

### ส่วนที่ 1: Prep Layer (5 โมดูลเตรียมข้อมูล)

#### โมดูล 1.1 `Weekly Agg` (`src/prep/weekly_agg.py`)
- **รับ Input จาก:** โมดูล 0.1 `Synthetic Generator` *(สายทดลอง)* หรือ โมดูล 4.2 `Local Dashboard` หลังผ่าน `PDPA Filter` *(สายใช้งานจริง)*
- **กระบวนการภายใน (Process):**
  1. ตัดรายการคืนยาออกหรือหักลบให้ได้ยอดใช้สุทธิ (`net_qty = max(0, dispensed_qty - returned_qty)`, ตาม `Liu et al. 2026`)
  2. รวมข้อมูลเป็นรายสัปดาห์ (`ISO Week`, จันทร์–อาทิตย์) แยกตามรายการยา (`drug_id`) พร้อมสรุปค่าคงเหลือต่ำสุด/ท้ายสัปดาห์ (`min_balance`, `end_balance`) และยอดรับเข้า (`weekly_received`)
  3. เติมแถวสัปดาห์ที่ไม่มีรายการเคลื่อนไหวให้ครบต่อเนื่องตลอดช่วงเวลา โดยเติม `weekly_qty = 0` และคัดลอกค่า `end_balance` จากสัปดาห์ก่อนหน้า (`forward-fill`) เพื่อแยกศูนย์ธรรมชาติ (`balance > 0`) ออกจากศูนย์เทียม (`balance == 0`)
- **ได้ Output:** `Weekly DataFrame` (`week_start`, `drug_id`, `weekly_qty`, `weekly_received`, `min_balance`, `end_balance`)
- **ส่งต่อไปที่:** โมดูล 1.2 `Stockout Filter`
- **กันพลาด / แผนสำรอง (Fallback):** หากพบค่าติดลบหรือค่าว่างผิดปกติให้บันทึก Log แจ้งเตือนและปัดค่าจ่ายสุทธิขั้นต่ำเป็น `0`

#### โมดูล 1.2 `Stockout Filter` (`src/prep/stockout_filter.py`)
- **รับ Input จาก:** โมดูล 1.1 `Weekly Agg`
- **กระบวนการภายใน (Process):**
  1. ระบุสัปดาห์ที่เกิดภาวะยาขาดคลัง (`is_stockout = True`) เมื่อ `weekly_qty == 0` และ (`min_balance == 0` หรือ `end_balance == 0`) หรือมีหมายเหตุ "ยาขาดชั่วคราว" ตามแบบฟอร์ม อย.
  2. ติดป้าย Mask ตัดสัปดาห์ที่ `is_stockout == True` ออกจาก **ทั้งชุดฝึก (Train)** และ **ชุดทดสอบ (Test)** ตาม `Svetunkov & Sroginis (2025)` และ `Azar (2026)` เพื่อไม่ให้ศูนย์เทียมดึงค่าพยากรณ์ต่ำลงและไม่ให้วัดผลผิดเพี้ยน
- **ได้ Output:** `Filtered Weekly DataFrame` พร้อมคอลัมน์ `is_stockout` และ `eval_mask` (`True` = ใช้คำนวณและวัดผล, `False` = ข้ามเพราะยาหมด) + สรุปจำนวนสัปดาห์ยาหมดต่อรายการยา
- **ส่งต่อไปที่:** โมดูล 1.3 `ADI–CV² Router`
- **กันพลาด / แผนสำรอง (Fallback):** **แผนสำรองชั้นที่ 1:** หาก `has_balance_col == False` (ไฟล์ รพ. ไม่มีคอลัมน์คงเหลือ) ให้ข้ามการกรองโดยตั้ง `is_stockout = False` ทุกสัปดาห์ พร้อมส่งคำเตือนแสดงบนแดชบอร์ดอย่างชัดเจน

#### โมดูล 1.3 `ADI–CV² Router` (`src/prep/adi_cv2_router.py`)
- **รับ Input จาก:** โมดูล 1.2 `Stockout Filter` *(คำนวณเฉพาะบนหน้าต่างข้อมูลฝึกเพื่อป้องกัน Data Leakage)*
- **กระบวนการภายใน (Process):**
  1. คำนวณค่าสถิติแยกตามรายการยา (ตาม `Syntetos & Boylan 2005`, `Jaikla et al. 2027`):
     - **Average Demand Interval:** $ADI = \frac{\text{จำนวนสัปดาห์ทั้งหมดที่ไม่ขาดคลัง}}{\text{จำนวนสัปดาห์ที่ } y_t > 0}$
     - **Squared Coefficient of Variation** (เฉพาะสัปดาห์ที่ $y_t > 0$): $CV^2 = \left(\frac{\sigma_{y>0}}{\mu_{y>0}}\right)^2$
  2. จำแนกเป็น 4 กลุ่มและกำหนดเส้นทางโมเดลหลัก:
     - `Smooth` ($ADI < 1.32, CV^2 < 0.49$) & `Erratic` ($ADI < 1.32, CV^2 \ge 0.49$) → **`SES`**
     - `Intermittent` ($ADI \ge 1.32, CV^2 < 0.49$) & `Lumpy` ($ADI \ge 1.32, CV^2 \ge 0.49$) → **`TSB`**
- **ได้ Output:** `Drug Metadata Table` (`drug_id`, `adi`, `cv2`, `zero_pct`, `regime`, `assigned_baseline`) แนบเข้ากับข้อมูลรายสัปดาห์
- **ส่งต่อไปที่:** โมดูล 1.4 `SHOS Features`
- **กันพลาด / แผนสำรอง (Fallback):** หากยาใดมีสัปดาห์ที่ $y_t > 0$ น้อยกว่า 2 จุด (คำนวณ $\sigma$ ไม่ได้) ให้จัดเป็น `Intermittent` และส่งเข้า `TSB` โดยอัตโนมัติพร้อมแจ้งคำเตือน "ข้อมูลน้อยมาก"

#### โมดูล 1.4 `SHOS Features` (`src/prep/shos_features.py`)
- **รับ Input จาก:** โมดูล 1.3 `ADI–CV² Router`
- **กระบวนการภายใน (Process):**
  1. สร้างคุณลักษณะ **SHOS (Smoothed Hybrid Occurrence–Size)** ตาม `Nathan et al. (2026)` โดยคำนวณแบบ Causal (ใช้ข้อมูลถึงแค่ $t-1$ เท่านั้น ห้ามรั่วจากอนาคต):
     - โอกาสเกิดอุปสงค์ปรับเรียบ: $\hat{p}_t = \beta I(y_{t-1} > 0) + (1-\beta)\hat{p}_{t-1}$
     - ขนาดอุปสงค์ปรับเรียบ (อัปเดตเฉพาะเมื่อ $y_{t-1} > 0$): $\hat{z}_t = \alpha y_{t-1} + (1-\alpha)\hat{z}_{t-1}$
     - ผลคูณคาดการณ์: $\hat{y}^{\text{shos}}_t = \hat{p}_t \cdot \hat{z}_t$
  2. สร้างคุณลักษณะเสริมด้านเวลาและ Recency (`Li et al. 2023`): `lag_1`, `lag_2`, `lag_4`, `rolling_mean_4`, `rolling_mean_8`, `weeks_since_last_demand`, `nonzero_rate_4w`, `nonzero_rate_8w`
- **ได้ Output:** `Feature Matrix` (`X_t`, `y_t`, `eval_mask`, `regime`) พร้อมใช้งานทั้งสายสถิติ, สาย GA และสาย ML
- **ส่งต่อไปที่:** โมดูล 1.5 `Rolling Origin` *(และส่งชุด Weekly + SHOS Features เข้า `Forecast Tracks` ผ่านการแบ่งเวลาของ Rolling Origin)*
- **กันพลาด / แผนสำรอง (Fallback):** ช่วงสัปดาห์แรก ๆ ที่ยังสร้าง Lag ไม่ครบ (burn-in 8 สัปดาห์) ให้ตัดออกจากการฝึกโมเดลสาย ML/GA แต่ยังเก็บไว้ให้โมดูลสถิติ (`SES/TSB`) เริ่มปรับเรียบได้

#### โมดูล 1.5 `Rolling Origin` (`src/prep/rolling_origin.py`)
- **รับ Input จาก:** โมดูล 1.4 `SHOS Features`
- **กระบวนการภายใน (Process):**
  1. แบ่งชุดข้อมูลตามลำดับเวลาแบบ **Expanding Window / Rolling-Origin Cross-Validation** สำหรับพยากรณ์ล่วงหน้า 1 สัปดาห์ ($h = 1$) ตาม `Hyndman & Athanasopoulos (2021)` และ `Sunendar et al. (2026)`
  2. กำหนดช่วงฝึกเริ่มต้น (`min_train_weeks`, เช่น 52 สัปดาห์สำหรับข้อมูล 104 สัปดาห์) → ช่วงปรับจูน/คาลิเบรต (`val_cal_weeks`, เช่น 16–20 สัปดาห์ สำหรับจูน GA และตั้งต้น Conformal) → ช่วงทดสอบ (`test_weeks`, เช่น 32–36 สัปดาห์) โดยเลื่อน origin ทีละ 1 สัปดาห์แบบไม่รั่วไหลข้อมูลอนาคต
- **ได้ Output:** ตัวสร้างคู่ `(train_fold, cal_fold, test_point)` สำหรับทุก origin $t$ พร้อมธง `eval_mask`
- **ส่งต่อไปที่:** โมดูล 2.1–2.3 `Forecast Tracks` และ โมดูล 3.1 `Benchmark Models` *(เส้น `Train / Test`)*
- **กันพลาด / แผนสำรอง (Fallback):** หากข้อมูลจริงจาก รพ. สั้นกว่า 52 สัปดาห์ (เช่น 26–36 สัปดาห์) ให้ปรับสัดส่วนอัตโนมัติเป็น `60% Train / 20% Cal / 20% Test` พร้อมแจ้งคำเตือนเรื่องความยาวอนุกรม

---

### ส่วนที่ 2: Model & Alert Layer (4 โมดูลหลัก)

#### โมดูล 2.1 `SES / TSB` — Track 1 Baseline (`src/models/ses_tsb.py`)
- **รับ Input จาก:** หน้าต่างฝึกจากโมดูล 1.5 `Rolling Origin` + ป้ายกลุ่ม `regime` จากโมดูล 1.3 `ADI–CV² Router`
- **กระบวนการภายใน (Process):**
  - ถ้าเป็น `Smooth / Erratic` ใช้ **SES**: $\hat{y}_{t+1} = \alpha y_t + (1-\alpha)\hat{y}_t$ จูน $\alpha \in [0.05, 0.95]$ ด้วย Grid Search มาตรฐาน (เลี่ยงการใช้ GA จูน $\alpha$ ภายใต้ MSE ตาม `Vallejo-Huanga & Proaño 2026`)
  - ถ้าเป็น `Intermittent / Lumpy` ใช้ **TSB** (`Teunter et al. 2011`, `Prestwich 2021`): อัปเดตความน่าจะเป็น $\hat{p}_t$ ทุกสัปดาห์และอัปเดตขนาด $\hat{z}_t$ เฉพาะเมื่อ $y_t > 0$ แล้วพยากรณ์ $\hat{y}_{t+1} = \hat{p}_t \hat{z}_t$ จูน $(\alpha, \beta)$ บนชุดฝึก
  - ข้ามการอัปเดตค่าศูนย์ในสัปดาห์ที่ `is_stockout == True`
- **ได้ Output:** ค่าพยากรณ์จุด $\hat{y}^{(1)}_{t+1}$ ของ Track 1 และค่าคลาดเคลื่อนสะสม $r_t = y_t - \hat{y}^{(1)}_t$
- **ส่งต่อไปที่:** โมดูล 2.4 `Conformal Alert` *(และส่งเข้า Pool ของ Track 2 และ Simple Avg)*
- **กันพลาด / แผนสำรอง (Fallback):** หากชุดฝึกมีค่าเป็น 0 ทั้งหมด ให้คืนค่า $\hat{y}_{t+1} = 0$ อย่างปลอดภัยโดยไม่เกิดหารด้วยศูนย์

#### โมดูล 2.2 `GA + SES/TSB` — Track 2 Hybrid (`src/models/ga_hybrid.py`)
- **รับ Input จาก:** หน้าต่างฝึก/คาลิเบรตจากโมดูล 1.5 `Rolling Origin` + ค่าพยากรณ์จากโมเดลฐานในพูล (`SES`, `TSB`, `Croston`, `IMAPA`)
- **กระบวนการภายใน (Process):** รัน **2 รูปแบบย่อย** พร้อมกันเพื่อทำ Ablation (อิงพารามิเตอร์ GA แนว `Tu 2025`, `Limsakul 2026`: pop 50–100, gen 50, tournament selection, crossover 0.8–0.9, mutation 0.05–0.1, **Multi-seed 5–10 รอบ** ตาม `Sakib 2025`):
  1. **Track 2a (`GA-SPEC Tuning`):** เข้ารหัสโครโมโซมเลขจริง $(\alpha, \beta)$ ของ SES/TSB แล้วใช้ GA ค้นหาค่าที่ทำให้ฟังก์ชันสูญเสีย **$\text{SPEC}_{0.75, 0.25}$** (`Martin et al. 2020`, ลงโทษของขาด 3:1 ซึ่งไม่เรียบและหาอนุพันธ์ไม่ได้) ต่ำที่สุดบนชุดฝึก
  2. **Track 2b (`GA Weighted Ensemble`):** เข้ารหัสโครโมโซมเป็นเวกเตอร์น้ำหนัก $\mathbf{w} = [w_1, w_2, w_3, w_4]$ ($\sum w_i = 1, w_i \ge 0$) เพื่อรวมพยากรณ์จาก `SES, TSB, Croston, IMAPA` ภายใต้เป้าหมายลด `SPEC` / `RMSSE` (`Wang 2024`, `Gnanaprasanambikai 2026`)
- **ได้ Output:** ค่าพยากรณ์จุด $\hat{y}^{(2a)}_{t+1}, \hat{y}^{(2b)}_{t+1}$, ค่าน้ำหนัก/พารามิเตอร์ที่ GA คัดได้, เวลาประมวลผล และค่า `Mean ± SD` ข้ามเมล็ดสุ่ม
- **ส่งต่อไปที่:** โมดูล 2.4 `Conformal Alert`
- **กันพลาด / แผนสำรอง (Fallback):** หากเวลาคำนวณเกินเกณฑ์หรือ GA ไม่ลู่เข้า ให้คืนค่าคำตอบที่ดีที่สุดเท่าที่พบ (Elitism) และรองรับการรัน Multi-seed บนข้อมูลจำลองผ่าน Google Colab Pro ได้

#### โมดูล 2.3 `GA Standalone` — Track 3 Feature + Reg (`src/models/ga_standalone.py`)
- **รับ Input จาก:** เมทริกซ์ฟีเจอร์ `SHOS + Lag + Recency` จากโมดูล 1.4–1.5 (`Rolling Origin`)
- **กระบวนการภายใน (Process):**
  1. เข้ารหัสโครโมโซมแบบผสม (Hybrid Chromosome ตาม `Tu et al. 2025`): ส่วนที่ 1 เป็น **บิตไบนารี** คัดเลือกฟีเจอร์ที่ใช้งานจริง + ส่วนที่ 2 เป็น **เลขจริง** แทนค่าสัมประสิทธิ์ $\theta$ ของสมการถดถอยแบบไม่ติดลบ ($\hat{y}_{t+1} = \max(0, \theta_0 + \sum b_j \theta_j x_{j,t})$)
  2. ใช้ GA หาชุดฟีเจอร์และสัมประสิทธิ์ที่ลด Custom Loss (`SPEC` / `RMSSE` + ค่าปรับ L1 กัน Overfit) รันแบบ **Multi-seed 5–10 รอบ** และทำ Ablation เทียบกับ `Linear Regression` ที่ไม่ใช้ GA
- **ได้ Output:** ค่าพยากรณ์จุด $\hat{y}^{(3)}_{t+1}$, รายชื่อฟีเจอร์ที่ GA คัดเลือก และค่า `Mean ± SD` ข้ามเมล็ดสุ่ม
- **ส่งต่อไปที่:** โมดูล 2.4 `Conformal Alert`
- **กันพลาด / แผนสำรอง (Fallback):** บังคับให้เลือกอย่างน้อย 1 ฟีเจอร์ในทุกโครโมโซม และจำกัดค่าทำนายไม่ให้ติดลบ ($\ge 0$)

#### โมดูล 2.4 `Conformal Alert` (`src/models/conformal_alert.py`)
- **รับ Input จาก:** ค่าพยากรณ์จุด $\hat{y}_{t+1}$ จากโมดูล 2.1–2.3 `Forecast Tracks` (เส้น `Forecast`) และค่าใช้จริง $y_t$ ในอดีต
- **กระบวนการภายใน (Process):**
  1. คำนวณความคลาดเคลื่อนด้านบนแบบทิศทางเดียว (One-Sided Nonconformity Score): $s_t = y_t - \hat{y}_t$ (ไม่สมมติการแจกแจงปกติ แก้จุดอ่อนหางสั้นของ Tweedie ตาม `Damato 2025`)
  2. ใช้ **One-Sided Conformal Quantile Tracking (P-Control)** ตาม `Angelopoulos et al. (2023)` (*NeurIPS*) และ `Wang et al. (2026)` สำหรับ 2 ระดับความเชื่อมั่น ($\alpha_1 = 0.10$ → ขอบบน 90%, $\alpha_2 = 0.05$ → ขอบบน 95%):
     - ค่าเริ่มต้น $q_0$ = ควอนไทล์เชิงประจักษ์ระดับ $1-\alpha$ ของ $s_t$ ในช่วง Calibration
     - ขอบบนสัปดาห์ถัดไป: $U^{(1-\alpha)}_{t+1} = \max(0, \hat{y}_{t+1} + q_t)$
     - อัปเดตออนไลน์เมื่อทราบยอดจริง: $q_{t+1} = q_t + \eta(\text{err}_t - \alpha)$ โดย $\text{err}_t = \mathbb{I}(y_t > U^{(1-\alpha)}_t)$ และตั้งก้าว $\eta = 0.1 \hat{B}_t$
  3. จำแนกระดับการแจ้งเตือน (**Tiered Alerts** เพื่อลด Alert Fatigue ตาม `Poly 2020`, `Sun 2026`):
     - `Normal`: $y_{t+1} \le U^{(90\%)}_{t+1}$
     - `Warning (สีเหลือง)`: $U^{(90\%)}_{t+1} < y_{t+1} \le U^{(95\%)}_{t+1}$
     - `Critical (สีแดง)`: $y_{t+1} > U^{(95\%)}_{t+1}$ **หรือ** เกิน $U^{(90\%)}$ ติดต่อกัน $\ge 2$ สัปดาห์
- **ได้ Output:** `Prediction & Alert Table` (`week_start`, `drug_id`, `y_actual`, `y_pred`, `upper_90`, `upper_95`, `alert_level`, `alert_reason_th`)
- **ส่งต่อไปที่:** โมดูล 3.2 `Eval & Stat Audit` *(เส้น `Evaluate`)* และ โมดูล 4.2 `Local Dashboard` *(เมื่อรันสายใช้งานจริง)*
- **กันพลาด / แผนสำรอง (Fallback):** ข้ามการอัปเดต $q_t$ ในสัปดาห์ที่ `is_stockout == True` และจำกัดอัตราการไหลขึ้นของ $q_t$ (Freeze/Clamp ชั่วคราวเมื่อติดธงแดงต่อเนื่อง) เพื่อไม่ให้ขอบบนไหลตามความผิดปกติแบบ Sustained Shift เร็วเกินไปจนหยุดเตือน

---

### ส่วนที่ 3: Eval Layer (2 โมดูลเปรียบเทียบและวัดผล)

#### โมดูล 3.1 `Benchmark Models` (`src/eval/benchmarks.py`)
- **รับ Input จาก:** หน้าต่าง `Train / Test` จากโมดูล 1.5 `Rolling Origin` (และดึงแนวทางตัวแทน `Linear Regression` จาก Regime 2 + `LightGBM-Tweedie` จาก Regime 3)
- **กระบวนการภายใน (Process):** ฝึกและพยากรณ์คู่เทียบมาตรฐานครบ **6 โมเดล** บนหน้าต่าง Rolling Origin ชุดเดียวกันเป๊ะเพื่อความยุติธรรม:
  1. `Naïve` ($\hat{y}_{t+1} = y_t$, `Liu 2026`)
  2. `Croston` (`Croston 1972`, `Kalaya 2019`)
  3. `IMAPA` (`Petropoulos & Kourentzes 2015`, `Kislinskii 2026`)
  4. `Linear Regression` (`Almaktoom & Yusuf 2025` ใช้ฟีเจอร์ `SHOS + Lag`)
  5. `LightGBM-Tweedie` ($p=1.3$, `Ke 2017`, `Liu 2026` ใช้ฟีเจอร์ `SHOS + Lag`)
  6. `Simple Avg` (ค่าเฉลี่ยเท่ากันของ `SES, TSB, Croston, IMAPA` — คู่เทียบ Ablation ตรงของ Track 2b `GA Weighted Ensemble` ตาม `Wang et al. 2024` *EJOR*)
  - พร้อมคู่เทียบขอบบนแจ้งเตือนเดิม 2 วิธี: `Forecast + 1.96σ` (Normal) และ `Historical Mean + kσ` (`Hundman 2018`)
- **ได้ Output:** ตารางผลพยากรณ์และขอบบนของคู่เทียบทั้งหมดในฟอร์แมตเดียวกับ `Forecast Tracks`
- **ส่งต่อไปที่:** โมดูล 3.2 `Eval & Stat Audit` *(เส้น `Compare + Ablation`)*
- **กันพลาด / แผนสำรอง (Fallback):** สำหรับ `LightGBM-Tweedie` เมื่อข้อมูลฝึกสั้น (< 30 สัปดาห์) ให้ลด `min_child_samples` และ `max_depth` เพื่อป้องกันไม่ให้โมเดลคืนค่าคงที่อย่างเดียว

#### โมดูล 3.2 `Eval & Stat Audit` (`src/eval/metrics_audit.py`)
- **รับ Input จาก:** โมดูล 2.4 `Conformal Alert` *(เส้น `Evaluate`)* และ โมดูล 3.1 `Benchmark Models` *(เส้น `Compare + Ablation`)* + ป้าย `eval_mask` และ `is_true_anomaly`
- **กระบวนการภายใน (Process):** คำนวณเฉพาะสัปดาห์ที่ `eval_mask == True` และรายงานผลแยกตาม **4 กลุ่ม `ADI–CV²` (Regime-Stratified)**:
  1. **ความแม่นยำพยากรณ์จุด (5 ตัว):** `MASE` (`Hyndman & Koehler 2006`), `wMAPE` (`Liu 2026`), `RMSSE` (`Makridakis 2022`), **`SPEC`** ($\alpha_1=0.75, \alpha_2=0.25$, `Martin 2020`), `Forecast Bias` (`Chin 2026`)
  2. **ความแม่นยำขอบบนแจ้งเตือน (5 ตัว):** `Empirical Coverage` (เป้าหมายเข้าใกล้ 90% และ 95%), `Pinball Loss` (`Damato 2025`), `Recall` / `Precision` บนเหตุการณ์ฉีดผิดปกติ (`Kim & Joe 2024`), `False Alarm per 52 weeks`, และ `Detection Delay` (สัปดาห์ที่จับ Sustained Shift ได้)
  3. **การทดสอบนัยสำคัญและ Ablation:** **`Paired Wilcoxon Signed-Rank Test`** พร้อมแก้ Multiple Testing ด้วย `Holm–Bonferroni` (`Azar 2026`, `Sunendar 2026`) เทียบคู่สำคัญ: `GA vs Non-GA`, `GA Ensemble vs Simple Avg`, และ `Conformal vs ±1.96σ`
- **ได้ Output:** ตารางสรุปผลเปรียบเทียบ (`eval_summary.csv`), ตารางนัยสำคัญทางสถิติ (`wilcoxon_audit.csv`), และกราฟเปรียบเทียบสำหรับลงบทที่ 4 ในภาค 2
- **ส่งต่อไปที่:** รายงานผลทดลองและแสดงตารางเทียบใน `Local Dashboard` (โหมดนักวิจัย/ตรวจผล)
- **กันพลาด / แผนสำรอง (Fallback):** หากจำนวนคู่ทดสอบน้อยเกินกว่าจะคำนวณ Wilcoxon ($n < 6$) ให้รายงานเฉพาะค่าเฉลี่ย/มัธยฐานและขนาดความต่างแทนโดยไม่ให้โปรแกรมล่ม

---

### ส่วนที่ 4: Local Application Offline (4 โมดูลใช้งานจริงในเครื่อง)

#### โมดูล 4.1 `PDPA Filter` (`src/app/pdpa_filter.py`)
- **รับ Input จาก:** โมดูล 0.2 `Hospital Data` *(เส้น `Raw CSV`)* ผ่านการอัปโหลดของ **แพทย์ที่ปรึกษาร่วม** *(เส้น `อัปโหลด / รันออฟไลน์`)*
- **กระบวนการภายใน (Process):**
  1. ตรวจจับและ **ลบทิ้งทันที (Hard Drop)** ทุกคอลัมน์ที่เข้าข่ายข้อมูลส่วนบุคคลตาม PDPA และแบบฟอร์ม `บ.ย.ส. 2` (`ชื่อ-สกุล`, `เลขบัตรประชาชน`, `HN`, `AN`, `ผู้เบิกยา`, `ผู้คืนยา`, `ลายมือชื่อ`, `ที่อยู่`) โดยจับทั้งชื่อคอลัมน์ (ไทย/อังกฤษ) และแพตเทิร์นเลข 13 หลัก
  2. คงไว้เฉพาะคอลัมน์เชิงปริมาณที่จำเป็น (`date`, `drug_name`, `lot_no`, `received_qty`, `dispensed_qty`, `returned_qty`, `balance_after`, `unit`)
- **ได้ Output:** `Clean Anonymized DataFrame` (ปราศจากข้อมูลผู้ป่วยและบุคลากร 100%) + บันทึกยืนยันจำนวนคอลัมน์ที่ถูกตัดทิ้ง
- **ส่งต่อไปที่:** โมดูล 4.2 `Local Dashboard` *(เส้น `Clean Data`)*
- **กันพลาด / แผนสำรอง (Fallback):** ใช้หลัก **Allowlist** (อนุญาตผ่านเฉพาะคอลัมน์ที่ระบุไว้) แทน Blocklist อย่างเดียว เพื่อป้องกันกรณีไฟล์ รพ. มีคอลัมน์ชื่อแปลก ๆ ที่มีข้อมูลผู้ป่วยหลุดรอดเข้าไป

#### โมดูล 4.2 `Local Dashboard` (`src/app/dashboard.py`)
- **รับ Input จาก:** โมดูล 4.1 `PDPA Filter` *(เส้น `Clean Data`)* และการโต้ตอบของแพทย์ที่ปรึกษาร่วมบนเบราว์เซอร์เครื่องท้องถิ่น (`localhost`, ออฟไลน์ 100%)
- **กระบวนการภายใน (Process):**
  1. พัฒนาด้วย **Streamlit** แบบหน้าเดียวใช้งานง่าย ไม่ต้องกรอกข้อมูลซ้ำซ้อน (`Sukhanon 2026`, `Rattanasiha 2025`)
  2. ให้แพทย์เลือกรายการยา (เช่น Morphine 10 mg inj, Fentanyl) เลือกโหมดโมเดล (ค่าเริ่มต้นคือตัวที่ชนะจากการทดลอง เช่น `SES/TSB` หรือ `GA + SES/TSB`) และกดสั่งรัน **Core Pipeline** (`Prep` → `Model` → `Conformal Alert`) ผ่านเส้นไป-กลับ `Run Core Pipeline`
- **ได้ Output:** ออบเจกต์ผลลัพธ์รายสัปดาห์ (ยอดใช้จริง, ค่าพยากรณ์, ขอบบน 90%/95%, สถานะ Stockout, ระดับการแจ้งเตือน)
- **ส่งต่อไปที่:** โมดูล 4.3 `Chart & Tiered Alerts` *(เส้น `Render`)*
- **กันพลาด / แผนสำรอง (Fallback):** ใช้ `@st.cache_data` แคชผลคำนวณในหน่วยความจำเครื่องเพื่อให้สลับดูรายการยาได้ลื่นไหล และลบแคชทันทีเมื่อปิดโปรแกรม

#### โมดูล 4.3 `Chart & Tiered Alerts` (`src/app/alerts_view.py`)
- **รับ Input จาก:** โมดูล 4.2 `Local Dashboard` *(เส้น `Render`)*
- **กระบวนการภายใน (Process):**
  1. แสดงกราฟเส้นอนุกรมเวลาแบบโต้ตอบได้: ยอดจ่ายจริงรายสัปดาห์, ค่าพยากรณ์สัปดาห์ถัดไป, แถบขอบบน 90% (เหลือง) และ 95% (แดง), และสัญลักษณ์จุดที่เกิด Stockout
  2. แสดงการ์ดแจ้งเตือนแบบมีเหตุผลภาษาไทยเข้าใจง่าย (Explainable Alert Card) เช่น *"Morphine 10 mg inj สัปดาห์ที่ 42 เบิก 14 แอมพูล (พยากรณ์ 6, ขอบบน 95% = 10 — เกินเกณฑ์ 2 สัปดาห์ติดกัน)"*
  3. มีปุ่มติดป้ายยืนยันผล 1 คลิกสำหรับแพทย์ (`ปกติตามเคสผู้ป่วย` / `ควรตรวจสอบ` / `ยาขาดคลัง`) เพื่อลด Alert Fatigue (`Poly 2020`) และเก็บข้อมูลประเมินความตรงเชิงคลินิก
- **ได้ Output:** กราฟ + ตารางแจ้งเตือน 2 ระดับ (เหลือง/แดง) พร้อมคอลัมน์ `doctor_feedback_tag`
- **ส่งต่อไปที่:** โมดูล 4.4 `CSV Export` *(เส้น `Export`)*
- **กันพลาด / แผนสำรอง (Fallback):** หากไม่มีสัปดาห์ใดเกินเกณฑ์เลย ให้แสดงป้ายสีเขียว `"ปกติ — ไม่พบปริมาณการใช้เกินช่วงคาดการณ์"` อย่างชัดเจน

#### โมดูล 4.4 `CSV Export` (`src/app/exporter.py`)
- **รับ Input จาก:** โมดูล 4.3 `Chart & Tiered Alerts` *(เส้น `Export`)*
- **กระบวนการภายใน (Process):**
  1. สร้างไฟล์ **`alert_summary.csv`**: สรุปเฉพาะสัปดาห์ที่ถูกแจ้งเตือน (เหลือง/แดง), ตัวเลขพยากรณ์, ขอบบน 90%/95%, และป้าย Feedback ที่แพทย์ติดไว้ (**ไม่มีข้อมูลดิบผู้ป่วยและไม่มี HN**)
  2. สร้างไฟล์ **`draft_rys2_monthly.csv`**: ร่างตารางสรุปยอดรายเดือน (`ยอดยกมา`, `รับ`, `จ่าย`, `คงเหลือ`, `หมายเหตุยาขาดชั่วคราว`) ตามโครงสร้างแบบฟอร์ม **อย. พ.ศ. 2568 (`ร.ย.ส. 2/ว.จ. 2–จ1`)** เพื่อช่วยลดภาระการทำรายงานส่ง อย. ภายใน 30 วัน
- **ได้ Output:** ไฟล์ `CSV` (รหัส `UTF-8-SIG` เปิดใน Excel ภาษาไทยไม่เพี้ยน) ดาวน์โหลดลงเครื่องท้องถิ่นโดยตรง
- **ส่งต่อไปที่:** **แพทย์ที่ปรึกษาร่วม** *(เส้นประ `Summary Feedback (ไร้ข้อมูลดิบ / ร่าง ร.ย.ส. 2)`)* เพื่อเก็บใช้หน้างานและส่งเฉพาะสรุปสถิติ/ข้อเสนอแนะกลับให้นักศึกษาปรับปรุงระบบในภาค 2
- **กันพลาด / แผนสำรอง (Fallback):** ตรวจซ้ำก่อนส่งออกว่าไม่มีคอลัมน์ระบุตัวบุคคลหลงเหลืออยู่ และบังคับบันทึกเป็น `UTF-8 with BOM (utf-8-sig)` ทุกครั้งเพื่อให้เปิดด้วย Microsoft Excel บน Windows ได้ทันที
