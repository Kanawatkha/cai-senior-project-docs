# โครงงาน

**การพยากรณ์ปริมาณการใช้ยาเสพติดให้โทษประเภท 2 ด้วยการปรับเรียบเอกซ์โพเนนเชียลและการแจ้งเตือนปริมาณการใช้ที่ผิดปกติ**
Usage Forecasting and Abnormal Usage Alerts for Category 2 Narcotic Drugs Using Exponential Smoothing

---

## รายละเอียดปัญหา

ยาเสพติดให้โทษประเภท 2 เช่น มอร์ฟีน จำเป็นต่อผู้ป่วยมะเร็งระยะสุดท้าย แต่ในโรงพยาบาลชุมชนมีการใช้น้อยและไม่สม่ำเสมอ บางสัปดาห์ไม่มีการใช้เลย จึงไม่รู้ล่วงหน้าว่าสัปดาห์หน้าจะใช้ยาเท่าไร ที่ผ่านมาเคยเกิดยาหมดและยาสูญหาย โดยรู้เมื่อยาหมดหรือเมื่อตรวจนับ และไม่มีสัญญาณเตือนเมื่อปริมาณการใช้ผิดปกติ เช่น เคยมีมอร์ฟีนหมดเพราะมีการสั่งใช้ที่ไม่เหมาะสม

## จะแก้ปัญหานี้อย่างไร

โครงงานนี้พัฒนาโปรแกรมพยากรณ์ปริมาณการใช้ยารายสัปดาห์ล่วงหน้า 1 สัปดาห์ โดยเลือกวิธีปรับเรียบเอกซ์โพเนนเชียลตามความสม่ำเสมอของการใช้ยาแต่ละตัว แล้วแจ้งเตือนเมื่อปริมาณใช้จริงเกินช่วงปกติ เพื่อให้เภสัชกรตรวจสัปดาห์นั้น โปรแกรมไม่ตัดสินว่าการสั่งยาเหมาะสมหรือไม่ เภสัชกรเป็นผู้ตัดสินใจ พัฒนาด้วยข้อมูลจำลอง แล้วให้แพทย์ที่ปรึกษาร่วมรันกับข้อมูลจริง

## แผนภาพรวม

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

---

## วิธีที่ใช้เปรียบเทียบ

### ขั้นพยากรณ์ (7 วิธี)

| # | วิธี | ประเภท | บทบาท | เหมาะกับข้อมูล | งานวิจัยอ้างอิง |
|---|---|---|---|---|---|
| 1 | SES | สถิติ | **วิธีหลัก** | ใช้สม่ำเสมอ ศูนย์น้อย | [Jamroenkhajonsuk และ Cheawchanwattana (2022)](https://he01.tci-thaijo.org/index.php/TJPP/article/view/252140), [Jaikla และคณะ (2027)](https://doi.org/10.69598/tbps.22.1.37-50) |
| 2 | TSB | สถิติ | **วิธีหลัก** | ใช้ไม่บ่อย ศูนย์เยอะ | [Teunter และคณะ (2011)](https://doi.org/10.1016/j.ejor.2011.05.018), [Kalaya และคณะ (2019)](https://he01.tci-thaijo.org/index.php/IJPS/article/view/119594) |
| 3 | Naïve | สถิติ | เปรียบเทียบ | เกณฑ์ฐาน ใช้ค่าสัปดาห์ก่อน | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |
| 4 | Croston | สถิติ | เปรียบเทียบ | ใช้ไม่บ่อย | [Croston (1972)](https://doi.org/10.1057/jors.1972.50), [Kalaya และคณะ (2019)](https://he01.tci-thaijo.org/index.php/IJPS/article/view/119594) |
| 5 | IMAPA | สถิติ | เปรียบเทียบ | ใช้ไม่บ่อย รวมหลายระดับเวลา | [Kislinskii และ Hameed (2026)](https://arxiv.org/abs/2609.14718), [Sbrana และ Babai (2026)](https://doi.org/10.1016/j.ejor.2026.06.009) |
| 6 | Linear Regression | ML | เปรียบเทียบ | ข้อมูลย้อนหลังพอสมควร | [Almaktoom และ Yusuf (2025)](https://doi.org/10.1108/ijphm-12-2024-0143) |
| 7 | LightGBM | ML | เปรียบเทียบ | หลายอนุกรม ข้อมูลมาก | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |

### ขั้นแจ้งเตือน (3 เกณฑ์)

| # | เกณฑ์ | บทบาท | งานวิจัยอ้างอิง |
|---|---|---|---|
| 1 | ใช้จริง > ขอบบนควอนไทล์ 90% ของค่าคลาดเคลื่อนสะสม | **วิธีหลัก** | [Barrow และคณะ (2026)](https://doi.org/10.1080/01605682.2026.2620515), [Hundman และคณะ (2018)](https://arxiv.org/abs/1802.04431) |
| 2 | ใช้จริง > ค่าพยากรณ์ + 1.96σ | เปรียบเทียบ | [Hyndman และ Athanasopoulos (2021) FPP3](https://otexts.com/fpp3/) |
| 3 | ใช้จริง > ค่าเฉลี่ย + kσ ของข้อมูลอดีต | เปรียบเทียบ | [Hundman และคณะ (2018)](https://arxiv.org/abs/1802.04431) |

### การวัดผล

| ขั้น | ตัวชี้วัด | งานวิจัยอ้างอิง |
|---|---|---|
| พยากรณ์ | MASE | [Hyndman และ Koehler (2006)](https://doi.org/10.1016/j.ijforecast.2006.03.001) |
| พยากรณ์ | wMAPE | [Liu และคณะ (2026)](https://doi.org/10.1136/bmjopen-2026-119366) |
| พยากรณ์ | RMSSE | [Makridakis และคณะ (2022)](https://doi.org/10.1016/j.ijforecast.2021.11.013) |
| พยากรณ์ | ความเอนเอียง (bias) | [Chin และคณะ (2026)](https://arxiv.org/abs/2609.13840) |
| ขอบบน | สัดส่วนสัปดาห์ที่ไม่เกินขอบบน (ควรใกล้ 90%) | [Barrow และคณะ (2026)](https://doi.org/10.1080/01605682.2026.2620515) |
| ขอบบน | pinball loss | [Damato และคณะ (2025)](https://doi.org/10.1016/j.ijforecast.2025.10.001) |
| แจ้งเตือน | recall และ precision บนข้อมูลจำลองที่ใส่ความผิดปกติไว้ | [Xiaoyang (2025)](https://doi.org/10.1038/s41598-025-26449-4) |
| แจ้งเตือน | จำนวนเตือนผิดต่อ 52 สัปดาห์ | [Hundman และคณะ (2018)](https://arxiv.org/abs/1802.04431) |
| แจ้งเตือน | สัดส่วนที่แพทย์ยืนยันว่าผิดปกติจริง | [Knight และคณะ (2022)](https://doi.org/10.1093/ajhp/zxac035) |

วิธีหลักเป็นสถิติ ส่วน ML เป็นตัวเปรียบเทียบ ถ้าผลจริงต่างไปจะรายงานตามที่ได้
