# ขอบเขตโครงงานและเนื้อหาสำหรับส่งหัวข้อ

## 1. ชื่อหัวข้อโครงงาน

### 1.1 ชื่อภาษาไทย

การพยากรณ์ปริมาณการใช้ยาเสพติดให้โทษประเภท 2 ด้วยการปรับเรียบเอกซ์โพเนนเชียลและการแจ้งเตือนปริมาณการใช้ที่ผิดปกติ

### 1.2 ชื่อภาษาอังกฤษ (Title Case)

Usage Forecasting and Abnormal Usage Alerts for Category 2 Narcotic Drugs Using Exponential Smoothing

### 1.3 ชื่อย่อ

NarcoForecast

### 1.4 คำสำคัญ (3-5 คำ)

Time Series Forecasting, Exponential Smoothing, Intermittent Demand, Narcotic Drugs, Usage Alerts

### 1.5 ประเภทโครงงานในแบบฟอร์ม

AI / Machine Learning และ Data Science / Analytics

## 2. บทคัดย่อ

โครงงานนี้นำเสนอการพัฒนาโปรแกรมพยากรณ์ปริมาณการใช้ยาเสพติดให้โทษประเภท 2 ล่วงหน้า 1 สัปดาห์ พร้อมการแจ้งเตือนเมื่อปริมาณการใช้จริงสูงกว่าช่วงปกติ เนื่องจากยากลุ่มนี้ เช่น มอร์ฟีน จำเป็นต่อผู้ป่วยมะเร็งระยะสุดท้าย ต้องมีแพทย์สั่ง และควบคุมด้วยเอกสารทุกครั้ง อย่างไรก็ตาม เคยเกิดยาสูญหายโดยไม่สามารถระบุผู้ป่วยที่ใช้ และเคยเกิดมอร์ฟีนขาดคลังจากการสั่งใช้ที่ไม่เหมาะสม ประกอบกับปริมาณการใช้รายสัปดาห์ไม่สม่ำเสมอและบางสัปดาห์ไม่ปรากฏการใช้ จึงยากต่อการคาดการณ์และการสังเกตความผิดปกติ

การดำเนินงานเริ่มจากการจัดข้อมูลเป็นรายสัปดาห์ แยกสัปดาห์ที่ยาคงคลังหมดออกจากสัปดาห์ที่ไม่มีความต้องการใช้ยา และจัดกลุ่มยาตามความสม่ำเสมอของการใช้ จากนั้นจึงพยากรณ์ด้วยวิธีปรับเรียบเอกซ์โพเนนเชียลที่เหมาะสมกับแต่ละกลุ่ม และแจ้งเตือนสัปดาห์ที่เกินช่วงปกติให้เภสัชกรตรวจสอบ ทั้งนี้ โปรแกรมไม่ประเมินความเหมาะสมของการสั่งจ่ายยา พัฒนาด้วยข้อมูลจำลองเนื่องจากข้อมูลจริงเกี่ยวข้องกับผู้ป่วย แล้วให้แพทย์ที่ปรึกษาร่วมทดลองใช้กับข้อมูลจริงและให้ข้อเสนอแนะ

คาดว่าโครงงานจะได้โปรแกรมที่ให้ค่าพยากรณ์รายสัปดาห์และระบุสัปดาห์ที่ควรตรวจสอบ พร้อมผลประเมินความแม่นยำ อันเป็นข้อมูลสนับสนุนการวางแผนและเฝ้าระวังของเภสัชกรผู้ตัดสินใจ

## 3. ภาพรวม

### 3.1 ปัญหาของโครงงาน

1. ยาเสพติดให้โทษประเภท 2 ในโรงพยาบาลชุมชนใช้น้อยและไม่สม่ำเสมอ บางสัปดาห์ไม่มีการใช้เลย
2. ไม่รู้ล่วงหน้าว่าสัปดาห์หน้าจะใช้ยาเท่าไร
3. เคยเกิดยาหมดและยาหาย โดยรู้เมื่อยาหมดหรือเมื่อตรวจนับ
4. ไม่มีสัญญาณเตือนเมื่อปริมาณการใช้ผิดปกติ เช่น เคยมี morphine หมดเพราะมีการสั่งใช้ผิด ๆ

### 3.2 ภาพรวมโครงงาน

<div align="center">
<svg xmlns="http://www.w3.org/2000/svg" width="100%" viewBox="0 0 1010 478" style="max-width:1010px" font-family="Sarabun, 'Leelawadee UI', Tahoma, sans-serif" font-size="15" fill="currentColor">
<defs><marker id="a-gray" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#94a3b8"/></marker><marker id="a-teal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#14b8a6"/></marker><marker id="a-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#f59e0b"/></marker></defs>
<text x="10" y="28" font-size="18" font-weight="bold">ภาพรวมโครงงาน: พยากรณ์ปริมาณการใช้ยารายสัปดาห์และแจ้งเตือนเมื่อใช้เกินช่วงปกติ</text>
<rect x="10" y="90" width="140" height="130" rx="12" fill="#94a3b8" fill-opacity="0.14" stroke="#94a3b8" stroke-width="2"/>
<text x="80.0" y="118" font-size="16" font-weight="bold" text-anchor="middle">ข้อมูลการใช้ยา</text>
<text x="80.0" y="146" font-size="13" text-anchor="middle" opacity="0.8">ไฟล์ข้อมูลรายสัปดาห์</text>
<text x="80.0" y="172" font-size="13" text-anchor="middle" opacity="0.8">พัฒนา: ข้อมูลจำลอง</text>
<text x="80.0" y="190" font-size="13" text-anchor="middle" opacity="0.8">ทดสอบ: ข้อมูลจริง</text>
<text x="80.0" y="208" font-size="13" text-anchor="middle" opacity="0.8">(แพทย์รันเอง)</text>
<rect x="180" y="90" width="140" height="130" rx="12" fill="#94a3b8" fill-opacity="0.14" stroke="#94a3b8" stroke-width="2"/>
<text x="250.0" y="118" font-size="16" font-weight="bold" text-anchor="middle">เตรียมข้อมูล</text>
<text x="250.0" y="142" font-size="13" text-anchor="middle" opacity="0.8">รวมรายสัปดาห์</text>
<text x="250.0" y="158" font-size="13" text-anchor="middle" opacity="0.8">เติมศูนย์</text>
<text x="250.0" y="174" font-size="13" text-anchor="middle" opacity="0.8">แยกสัปดาห์ยาหมด</text>
<text x="250.0" y="190" font-size="13" text-anchor="middle" opacity="0.8">จัดประเภท ADI-CV²</text>
<text x="250.0" y="206" font-size="13" text-anchor="middle" opacity="0.8">แบ่งข้อมูลตามเวลา</text>
<rect x="350" y="70" width="140" height="170" rx="12" fill="#14b8a6" fill-opacity="0.2" stroke="#14b8a6" stroke-width="2"/>
<text x="420.0" y="100" font-size="16" font-weight="bold" text-anchor="middle" fill="#14b8a6">พยากรณ์</text>
<text x="420.0" y="138" font-size="17" font-weight="bold" text-anchor="middle">SES / TSB</text>
<text x="420.0" y="190" font-size="13" text-anchor="middle" opacity="0.8">ผล: ค่าที่คาด</text>
<text x="420.0" y="208" font-size="13" text-anchor="middle" opacity="0.8">+ ขอบบนช่วงปกติ</text>
<rect x="520" y="70" width="140" height="170" rx="12" fill="#14b8a6" fill-opacity="0.2" stroke="#14b8a6" stroke-width="2"/>
<text x="590.0" y="100" font-size="16" font-weight="bold" text-anchor="middle" fill="#14b8a6">แจ้งเตือน</text>
<text x="590.0" y="138" font-size="15" font-weight="bold" text-anchor="middle">ใช้จริง &gt; ขอบบน</text>
<text x="590.0" y="190" font-size="13" text-anchor="middle" opacity="0.8">เตือนสัปดาห์นั้น</text>
<text x="590.0" y="208" font-size="13" text-anchor="middle" opacity="0.8">ให้เภสัชกรตรวจ</text>
<rect x="690" y="90" width="140" height="130" rx="12" fill="#94a3b8" fill-opacity="0.14" stroke="#94a3b8" stroke-width="2"/>
<text x="760.0" y="118" font-size="16" font-weight="bold" text-anchor="middle">ผลลัพธ์ (Output)</text>
<text x="760.0" y="146" font-size="13" text-anchor="middle" opacity="0.8">ค่าพยากรณ์</text>
<text x="760.0" y="164" font-size="13" text-anchor="middle" opacity="0.8">ขอบบนช่วงปกติ</text>
<text x="760.0" y="182" font-size="13" text-anchor="middle" opacity="0.8">สัปดาห์ที่แจ้งเตือน</text>
<rect x="860" y="90" width="140" height="130" rx="12" fill="#f59e0b" fill-opacity="0.18" stroke="#f59e0b" stroke-width="2"/>
<text x="930.0" y="130" font-size="16" font-weight="bold" text-anchor="middle" fill="#f59e0b">เภสัชกร</text>
<text x="930.0" y="158" font-size="13" text-anchor="middle" opacity="0.8">ตรวจสัปดาห์ที่เตือน</text>
<text x="930.0" y="176" font-size="13" text-anchor="middle" opacity="0.8">และตัดสินใจ</text>
<rect x="10" y="345" width="340" height="70" rx="12" fill="#f59e0b" fill-opacity="0.12" stroke="#f59e0b" stroke-width="2" stroke-dasharray="7 5"/>
<text x="180" y="372" font-size="16" font-weight="bold" text-anchor="middle" fill="#f59e0b">แพทย์ที่ปรึกษาร่วม</text>
<text x="180" y="395" font-size="13" text-anchor="middle" opacity="0.8">รันกับข้อมูลจริงเอง แล้วส่งผลสรุปกลับ</text>
<line x1="152" y1="155" x2="178" y2="155" stroke="#94a3b8" stroke-width="2.2" marker-end="url(#a-gray)"/>
<line x1="322" y1="155" x2="348" y2="155" stroke="#94a3b8" stroke-width="2.2" marker-end="url(#a-gray)"/>
<line x1="492" y1="155" x2="518" y2="155" stroke="#14b8a6" stroke-width="2.2" marker-end="url(#a-teal)"/>
<line x1="662" y1="155" x2="688" y2="155" stroke="#94a3b8" stroke-width="2.2" marker-end="url(#a-gray)"/>
<line x1="832" y1="155" x2="858" y2="155" stroke="#94a3b8" stroke-width="2.2" marker-end="url(#a-gray)"/>
<path d="M930,222 L930,380 L353,380" fill="none" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="7 5" marker-end="url(#a-amber)"/>
<text x="640" y="370" font-size="13" text-anchor="middle" opacity="0.8">ผลตอบกลับเพื่อปรับปรุงโปรแกรม</text>
<path d="M80,343 L80,223" fill="none" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="7 5" marker-end="url(#a-amber)"/>
<text x="92" y="290" font-size="13" opacity="0.8">ข้อมูลจริง</text>
<rect x="10" y="445" width="22" height="14" rx="3" fill="#14b8a6" fill-opacity="0.25" stroke="#14b8a6" stroke-width="2"/>
<text x="40" y="457" font-size="13">ส่วนที่เป็น AI</text>
<rect x="150" y="445" width="22" height="14" rx="3" fill="#94a3b8" fill-opacity="0.25" stroke="#94a3b8" stroke-width="2"/>
<text x="180" y="457" font-size="13">ข้อมูล / ผลลัพธ์</text>
<rect x="330" y="445" width="22" height="14" rx="3" fill="#f59e0b" fill-opacity="0.25" stroke="#f59e0b" stroke-width="2"/>
<text x="360" y="457" font-size="13">คนตัดสินใจ / ผู้ทดสอบ</text>
<line x1="560" y1="452" x2="592" y2="452" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="7 5"/>
<text x="600" y="457" font-size="13">วงรอบทดสอบและปรับปรุง</text>
</svg>
</div>

### 3.3 ข้อมูลที่ใช้

ข้อมูลต้องไม่มีข้อมูลผู้ป่วย (ระดับผู้ป่วยรายคนไม่จำเป็นต่อการพยากรณ์) คอลัมน์ขั้นต่ำที่ต้องตกลงกับแพทย์ที่ปรึกษาร่วมมีดังนี้

| คอลัมน์ | ใช้ทำอะไร | งานวิจัยอ้างอิง |
|---|---|---|
| รหัสหรือชื่อยา | แยกอนุกรมต่อยา | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |
| วันที่จ่าย | รวมเป็นรายสัปดาห์ | [Kalaya และคณะ (2019)](https://he01.tci-thaijo.org/index.php/IJPS/article/view/119594) |
| ปริมาณที่จ่าย (หน่วยเล็กสุด เช่น หลอด) | ตัวแปรที่พยากรณ์ | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |
| ยาคงเหลือ | แยกสัปดาห์ที่ยาหมดออกจากสัปดาห์ที่ไม่มีคนใช้ | [Svetunkov และ Sroginis (2025)](https://arxiv.org/abs/2504.05894) |

### 3.4 ขั้นตอน (ขั้นเตรียมข้อมูล)

| ลำดับ | ขั้นตอน | งานวิจัยอ้างอิง |
|---|---|---|
| 1 | รวมข้อมูลเป็นรายสัปดาห์ต่อยา และเติมศูนย์ในสัปดาห์ที่ไม่มีการใช้ | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366), [Kalaya และคณะ (2019)](https://he01.tci-thaijo.org/index.php/IJPS/article/view/119594) |
| 2 | แยกสัปดาห์ที่ยาหมด (ยาคงเหลือเป็นศูนย์) ไม่นับเป็นศูนย์ของความต้องการ และตัดออกจากชุดทดสอบ | [Svetunkov และ Sroginis (2025)](https://arxiv.org/abs/2504.05894) |
| 3 | จัดประเภทยาด้วย ADI-CV² เพื่อเลือกใช้ SES หรือ TSB | [Syntetos และ Boylan (2005)](https://doi.org/10.1016/j.ijforecast.2004.10.001), [Jaikla และคณะ (2027)](https://doi.org/10.69598/tbps.22.1.37-50) |
| 4 | แบ่งข้อมูลตามเวลา ช่วงต้นฝึก ช่วงท้ายทดสอบ แบบ rolling origin | [Hyndman และ Athanasopoulos (2021) FPP3](https://otexts.com/fpp3/), [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |

### 3.5 การพยากรณ์

**ระยะพยากรณ์:** พยากรณ์ล่วงหน้า 1 สัปดาห์ในแต่ละรอบของ rolling origin ตามปัญหาข้อ 2

**กติกาเลือกวิธีตามประเภทยา**

| ประเภท (ADI-CV²) | วิธีที่ใช้ | งานวิจัยอ้างอิง |
|---|---|---|
| Smooth, Erratic | SES | [Jaikla และคณะ (2027)](https://doi.org/10.69598/tbps.22.1.37-50), [Jamroenkhajonsuk และ Cheawchanwattana (2022)](https://he01.tci-thaijo.org/index.php/TJPP/article/view/252140) |
| Intermittent, Lumpy | TSB | [Teunter และคณะ (2011)](https://doi.org/10.1016/j.ejor.2011.05.018), [Kalaya และคณะ (2019)](https://he01.tci-thaijo.org/index.php/IJPS/article/view/119594) |

Jaikla และคณะใช้ Croston กับสองกลุ่มหลัง โครงงานนี้ใช้ TSB แทนเพราะลดค่าพยากรณ์ได้เมื่อไม่มีการใช้ (Teunter, 2011) และเก็บ Croston ไว้เป็นตัวเทียบ นอกจากตัวเทียบในตาราง 3.6 จะทดสอบเพิ่ม 2 แบบ คือ SES กับทุกยา และ TSB กับทุกยา เพื่อตอบว่าการจัดประเภทก่อนเลือกวิธีคุ้มหรือไม่

**ขอบบนของช่วงปกติ:** คำนวณเป็นควอนไทล์ระดับ 90% ของค่าคลาดเคลื่อนสะสมจากชุดฝึก ไม่สมมติว่าข้อมูลแจกแจงปกติ ตามแนว [Barrow และคณะ (2026)](https://doi.org/10.1080/01605682.2026.2620515) ระดับ 90% ตรงกับระดับบริการที่ [Jaikla และคณะ (2027)](https://doi.org/10.69598/tbps.22.1.37-50) ใช้ ขอบบนนี้เป็นเกณฑ์ของการแจ้งเตือนใน 3.8

### 3.6 การเปรียบเทียบ (ขั้นพยากรณ์)

| ลำดับ | วิธี | งานวิจัยอ้างอิง |
|---|---|---|
| วิธีที่ใช้งาน | Simple Exponential Smoothing (SES) สำหรับยาที่ใช้สม่ำเสมอ และ TSB สำหรับยาที่ใช้ไม่บ่อย | SES: [Jamroenkhajonsuk และ Cheawchanwattana (2022)](https://he01.tci-thaijo.org/index.php/TJPP/article/view/252140), [Jaikla และคณะ (2027)](https://doi.org/10.69598/tbps.22.1.37-50) · TSB: [Teunter และคณะ (2011)](https://doi.org/10.1016/j.ejor.2011.05.018), [Kalaya และคณะ (2019)](https://he01.tci-thaijo.org/index.php/IJPS/article/view/119594) |
| เปรียบเทียบ 1 | Naïve | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |
| เปรียบเทียบ 2 | Croston | [Croston (1972)](https://doi.org/10.1057/jors.1972.50), [Kalaya และคณะ (2019)](https://he01.tci-thaijo.org/index.php/IJPS/article/view/119594) |
| เปรียบเทียบ 3 | IMAPA | [Kislinskii และ Hameed (2026)](https://arxiv.org/abs/2609.14718), [Sbrana และ Babai (2026)](https://doi.org/10.1016/j.ejor.2026.06.009) |
| เปรียบเทียบ 4 | Linear Regression | [Almaktoom และ Yusuf (2025)](https://doi.org/10.1108/ijphm-12-2024-0143) |
| เปรียบเทียบ 5 | LightGBM | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |

### 3.7 การวัดผลความคลาดเคลื่อน (error)

| ลำดับ | ตัวชี้วัด | งานวิจัยอ้างอิง |
|---|---|---|
| 1 | MASE: ความคลาดเคลื่อนเทียบกับ Naïve ค่าน้อยกว่า 1 แปลว่าดีกว่า Naïve ใช้ได้เมื่อมีศูนย์ | [Hyndman และ Koehler (2006)](https://doi.org/10.1016/j.ijforecast.2006.03.001), [Hyndman และ Athanasopoulos (2021) FPP3](https://otexts.com/fpp3/) |
| 2 | wMAPE: ผลรวมความคลาดเคลื่อนหารผลรวมปริมาณใช้จริง ไม่หารด้วยศูนย์ | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |
| 3 | RMSSE: เหมือน MASE แต่ใช้กำลังสอง ให้ค่าต่ำสุดที่ค่าเฉลี่ย ไม่ดึงไปทางศูนย์เหมือน MASE ซึ่งให้ค่าต่ำสุดที่มัธยฐาน | [Makridakis และคณะ (2022)](https://doi.org/10.1016/j.ijforecast.2021.11.013), [Svetunkov และ Sroginis (2025)](https://arxiv.org/abs/2504.05894) |
| 4 | ความเอนเอียง (bias): พยากรณ์ต่ำหรือสูงกว่าจริงโดยเฉลี่ย เกี่ยวกับยาขาดหรือยาเกิน | [Chin และคณะ (2026)](https://arxiv.org/abs/2609.13840) |
| 5 | ขอบบน: สัดส่วนสัปดาห์ที่ค่าจริงไม่เกินขอบบน (ควรใกล้ 90%) | [Barrow และคณะ (2026)](https://doi.org/10.1080/01605682.2026.2620515) |
| 6 | ขอบบน: pinball loss (ความคลาดเคลื่อนของควอนไทล์) | [Damato และคณะ (2025)](https://doi.org/10.1016/j.ijforecast.2025.10.001) |

### 3.8 การแจ้งเตือนเมื่อใช้เกินช่วงปกติ

สัปดาห์ที่ปริมาณใช้จริงมากกว่าขอบบน จะถูกแจ้งเตือนให้เภสัชกรตรวจ การแจ้งเตือนบอกเพียงว่าปริมาณเกินช่วงที่คาด ไม่ได้ตัดสินว่าเป็นการใช้ผิด เภสัชกรเป็นผู้ยืนยันเสมอ ([Knight และคณะ, 2022](https://doi.org/10.1093/ajhp/zxac035)) ขั้นนี้ตรวจได้เฉพาะปริมาณรายสัปดาห์ ไม่ตรวจว่าใครเป็นผู้สั่งหรือการสั่งเหมาะสมทางการแพทย์หรือไม่

**เกณฑ์แจ้งเตือน**

| ลำดับ | เกณฑ์ | งานวิจัยอ้างอิง |
|---|---|---|
| วิธีที่ใช้งาน | ปริมาณจริง &gt; ขอบบนควอนไทล์ 90% ของค่าคลาดเคลื่อนสะสม | [Barrow และคณะ (2026)](https://doi.org/10.1080/01605682.2026.2620515), [Hundman และคณะ (2018)](https://arxiv.org/abs/1802.04431) |
| เปรียบเทียบ 1 | ปริมาณจริง &gt; ค่าพยากรณ์ + 1.96σ (สมมติการแจกแจงปกติ) | [Hyndman และ Athanasopoulos (2021) FPP3](https://otexts.com/fpp3/) |
| เปรียบเทียบ 2 | ปริมาณจริง &gt; ค่าเฉลี่ย + kσ ของข้อมูลในอดีต (ไม่ใช้การพยากรณ์) | [Hundman และคณะ (2018)](https://arxiv.org/abs/1802.04431) |

**การประเมิน**

| ลำดับ | ตัวชี้วัด | งานวิจัยอ้างอิง |
|---|---|---|
| 1 | สัดส่วนความผิดปกติจำลองที่จับได้ (recall) และสัดส่วนการเตือนที่ถูก (precision) บนข้อมูลจำลองที่ใส่ความผิดปกติไว้ในตำแหน่งที่รู้ | [Xiaoyang (2025)](https://doi.org/10.1038/s41598-025-26449-4) |
| 2 | จำนวนการเตือนผิดต่อ 52 สัปดาห์ของข้อมูลปกติ | [Hundman และคณะ (2018)](https://arxiv.org/abs/1802.04431) |
| 3 | สัดส่วนสัปดาห์ที่ถูกเตือนในข้อมูลจริงซึ่งแพทย์ยืนยันว่าผิดปกติจริง | [Knight และคณะ (2022)](https://doi.org/10.1093/ajhp/zxac035) |

ผลบนข้อมูลจำลองแสดงเพียงว่าโปรแกรมทำงานตามที่ออกแบบ ไม่ใช่ความถูกต้องกับสถานการณ์จริง ส่วนข้อ 3 ขึ้นกับการที่แพทย์ตรวจสัปดาห์ที่ถูกเตือนและส่งผลกลับ
