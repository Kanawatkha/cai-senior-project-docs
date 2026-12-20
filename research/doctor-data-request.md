# โครงงาน

**การพยากรณ์ปริมาณการใช้ยาเสพติดให้โทษประเภท 2 ด้วยการปรับเรียบเอกซ์โพเนนเชียลและการแจ้งเตือนปริมาณการใช้ที่ผิดปกติ**
Usage Forecasting and Abnormal Usage Alerts for Category 2 Narcotic Drugs Using Exponential Smoothing

---

## รายละเอียดปัญหา

ยาเสพติดให้โทษประเภท 2 เช่น มอร์ฟีน จำเป็นต่อผู้ป่วยมะเร็งระยะสุดท้าย แต่ในโรงพยาบาลชุมชนมีการใช้น้อยและไม่สม่ำเสมอ บางสัปดาห์ไม่มีการใช้เลย จึงไม่รู้ล่วงหน้าว่าสัปดาห์หน้าจะใช้ยาเท่าไร ที่ผ่านมาเคยเกิดยาหมดและยาสูญหาย โดยรู้เมื่อยาหมดหรือเมื่อตรวจนับ และไม่มีสัญญาณเตือนเมื่อปริมาณการใช้ผิดปกติ เช่น เคยมีมอร์ฟีนหมดเพราะมีการสั่งใช้ที่ไม่เหมาะสม

## จะแก้ปัญหานี้อย่างไร

โครงงานนี้พัฒนาโปรแกรมพยากรณ์ปริมาณการใช้ยารายสัปดาห์ล่วงหน้า 1 สัปดาห์ แล้วแจ้งเตือนเมื่อปริมาณใช้จริงเกินช่วงปกติ เพื่อให้เภสัชกรตรวจสัปดาห์นั้น โปรแกรมไม่ตัดสินว่าการสั่งยาเหมาะสมหรือไม่ เภสัชกรเป็นผู้ตัดสินใจ พัฒนาด้วยข้อมูลจำลอง แล้วให้คุณหมอรันกับข้อมูลจริง โดยไม่ต้องใช้ข้อมูลผู้ป่วย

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
<text x="250.0" y="190" font-size="13" text-anchor="middle" opacity="0.8">จัดกลุ่มยาตามการใช้</text>
<text x="250.0" y="206" font-size="13" text-anchor="middle" opacity="0.8">แบ่งข้อมูลตามเวลา</text>
<rect x="350" y="70" width="140" height="170" rx="12" fill="#14b8a6" fill-opacity="0.2" stroke="#14b8a6" stroke-width="2"/>
<text x="420.0" y="100" font-size="16" font-weight="bold" text-anchor="middle" fill="#14b8a6">พยากรณ์</text>
<text x="420.0" y="138" font-size="15" font-weight="bold" text-anchor="middle">วิธีสถิติตามกลุ่มยา</text>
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

## ตัวอย่างหน้าตาข้อมูล

| วันที่ | เวลา | รหัสยา | ชื่อยา | ความแรง | รูปแบบ | รายการ | จำนวน | หน่วย | คงเหลือหลังรายการ | แผนก/หอผู้ป่วย |
|---|---|---|---|---|---|---|---|---|---|---|
| 06/01/2568 | 08:42 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 2 | หลอด | 48 | ผู้ป่วยใน |
| 06/01/2568 | 14:10 | P01 | Pethidine | 50 mg/mL | ยาฉีด | จ่าย | 1 | หลอด | 19 | ห้องฉุกเฉิน |
| 21/01/2568 | 09:15 | M02 | Morphine | 10 mg/5 mL | ยาน้ำ | จ่าย | 1 | ขวด | 11 | OPD |
| 03/02/2568 | 10:30 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 1 | หลอด | 47 | ผู้ป่วยใน |
| 17/02/2568 | 09:05 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 3 | หลอด | 44 | ผู้ป่วยใน |
| 18/02/2568 | 16:20 | M01 | Morphine | 10 mg/mL | ยาฉีด | รับเข้า | 20 | หลอด | 64 | คลังยา |
| 04/03/2568 | 11:00 | P01 | Pethidine | 50 mg/mL | ยาฉีด | จ่าย | 2 | หลอด | 17 | ห้องฉุกเฉิน |
| 11/03/2568 | 08:55 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 2 | หลอด | 62 | ผู้ป่วยใน |
| 25/03/2568 | 13:40 | M02 | Morphine | 10 mg/5 mL | ยาน้ำ | จ่าย | 1 | ขวด | 10 | OPD |
| 08/04/2568 | 09:20 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 1 | หลอด | 61 | ผู้ป่วยใน |
| 22/04/2568 | 10:05 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 4 | หลอด | 57 | ผู้ป่วยใน |
| 23/04/2568 | 15:30 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 5 | หลอด | 52 | ผู้ป่วยใน |
| … | … | … | … | … | … | … | … | … | … | … |
| 12/01/2569 | 09:48 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 2 | หลอด | 36 | ผู้ป่วยใน |
| 19/02/2569 | 14:25 | P01 | Pethidine | 50 mg/mL | ยาฉีด | รับเข้า | 10 | หลอด | 22 | คลังยา |
| 02/03/2569 | 10:12 | M01 | Morphine | 10 mg/mL | ยาฉีด | จ่าย | 1 | หลอด | 35 | ผู้ป่วยใน |

*ข้อมูลสมมติ ไม่ใช่ข้อมูลจริง*
