---
name: drawio-diagrams
description: สร้าง แก้ และส่งออกแผนภาพ draw.io (.drawio) ด้วยการเขียน XML โดยตรง แล้วใช้ draw.io desktop CLI แปลงเป็น PNG/SVG/PDF เพื่อตรวจภาพและใส่รายงาน Word ใช้ทุกครั้งที่ผู้ใช้ขอ diagram, flowchart, แผนภาพกระบวนการ, ภาพรวมระบบ, แผนภาพในบทที่ 3 หรือไฟล์ใน report/figures/
---

# แผนภาพ draw.io สำหรับโครงงาน

เครื่องผู้ใช้มี **draw.io desktop 32.8.0** ที่ `C:\Program Files\draw.io\draw.io.exe` (ตรวจ 2026-12-09) Claude ไม่คลิกในหน้าต่างโปรแกรม แต่เขียนไฟล์ `.drawio` (XML) เอง แล้วสั่ง CLI ส่งออกภาพเพื่อเปิดดูผล ผู้ใช้เปิดไฟล์ใน draw.io แก้ต่อด้วยมือได้

**ป้ายแหล่งข้อมูลในไฟล์นี้:** [ทางการ] = เอกสาร drawio.com หรือ `draw.io --help` ของเครื่องนี้ · [ชุมชน] = skill หรือบทความจากชุมชน · [ทดสอบ] = Claude ลองบนเครื่องผู้ใช้แล้ว

## ที่เก็บไฟล์

- แผนภาพของรายงาน: `report/figures/<ชื่อ>.drawio` คู่กับภาพที่ส่งออก `report/figures/<ชื่อ>.png` (ตั้งชื่อภาษาอังกฤษสั้น ๆ ไม่มีช่องว่าง เช่น `overview.drawio`)
- ไฟล์ทดลองใส่ scratchpad ไม่ใส่ในโปรเจค
- ถ้าผู้ใช้เปิดไฟล์ใน draw.io อยู่ ให้ผลัดกันแก้ทีละคน ไม่งั้นของคนหนึ่งจะทับของอีกคน Claude เห็นเฉพาะที่บันทึกแล้ว ก่อนแก้ไฟล์ที่ผู้ใช้อาจแก้มือไว้ ให้อ่านไฟล์ใหม่ทุกครั้ง

## ขั้นตอนทำงาน (วนจนภาพผ่าน)

1. **วางแผนก่อนเขียน XML** [ชุมชน]: ลำดับกล่อง ทิศทาง (ซ้ายไปขวา หรือบนลงล่าง) กลุ่ม และเส้นเชื่อม คิดเป็นตาราง แถว/คอลัมน์
2. **เขียน XML แบบไม่บีบอัด** ตามโครงด้านล่าง
3. **ตรวจโครงสร้าง:** `python -I -X utf8 ".claude/skills/drawio-diagrams/check_drawio.py" "report/figures/x.drawio"` (สคริปต์ในโฟลเดอร์นี้ ตรวจ id ซ้ำ parent/source/target ที่ไม่มีจริง comment geometry html=1 perimeter)
4. **ส่งออกและเปิดดูภาพด้วย Read:** ดูว่าข้อความล้นกล่องไหม เส้นทับกล่องหรือทับกันไหม ระยะห่างเท่ากันไหม ภาษาไทยแสดงครบไหม
5. แก้แล้ววนข้อ 3-4 จนผ่าน แล้วจึงบอกผู้ใช้

## โครง XML ที่ต้องมี [ทางการ]

```xml
<mxfile>
  <diagram name="ภาพรวม" id="overview">
    <mxGraphModel dx="0" dy="0" grid="1" gridSize="10" page="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="n1" value="ข้อมูลการใช้ยา" style="rounded=1;whiteSpace=wrap;html=1;fontFamily=TH SarabunPSK;fontSize=20;" vertex="1" parent="1">
          <mxGeometry x="40" y="40" width="140" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="n1" target="n2">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

กฎ:
- ต้องมี `mxCell id="0"` และ `id="1" parent="0"` ทุกหน้า cell อื่นวางแบนใน `<root>` ความซ้อนกำหนดด้วย `parent` ไม่ใช่การซ้อน XML
- `id` ไม่ซ้ำในหน้าเดียวกัน · `vertex="1"` (กล่อง) กับ `edge="1"` (เส้น) ห้ามมีพร้อมกัน · ทุก cell มี `<mxGeometry as="geometry">` เส้นใช้ `relative="1"`
- พิกัดเป็นพิกเซล จุดเริ่มมุมซ้ายบน ลูกในกล่อง container ใช้พิกัดเทียบกับ container
- **ห้ามใส่ XML comment** (`<!-- -->`) และ escape `& < > "` ในค่า attribute เช่น `value="&lt;b&gt;หัวข้อ&lt;/b&gt;"`
- ขึ้นบรรทัดใหม่ในข้อความใช้ `&#xa;` หรือ `&lt;br&gt;` (ต้องมี `html=1`) ห้ามใช้ `\n`
- ใส่ `html=1` ทุก style · style เป็น `key=value;` ไม่มีช่องว่างรอบ `=` `;` ตัวพิมพ์เล็กใหญ่มีผล ค่า boolean ใช้ 0/1 สีใช้ `#RRGGBB` key ที่พิมพ์ผิดจะถูกเงียบ ๆ ไม่ error
- รูปที่ไม่ใช่สี่เหลี่ยมใส่ perimeter ให้ตรง เช่น `rhombus;perimeter=rhombusPerimeter;` ไม่งั้นเส้นไปเกาะกรอบสี่เหลี่ยม
- เส้นที่เชื่อมข้าม container ให้ใช้ `parent="1"` ไม่งั้นถูกตัดขอบ

## แนวทางออกแบบสำหรับรายงานวิชาการและราชการ (มาตรฐานที่ใช้ในโครงงานนี้)

ผู้ใช้เลือกสไตล์ **มินิมอล ขาว-ดำ ทางการ** ตามแนวทางวิทยานิพนธ์ไทยและมาตรฐานผังงานสากล ISO 5807 (ตัดสิน 2026-12-12) เพื่อไม่ให้ภาพดูเหมือนอินโฟกราฟิกที่เจนจาก AI และพิมพ์ขาว-ดำหรือถ่ายเอกสารได้คมชัด

1. **โทนสี (Monochrome / Grayscale):**
   - พื้นหลังภาพและกล่องขั้นตอนหลักเป็น **สีขาว (`#ffffff`)** เส้นขอบและตัวอักษรเป็น **สีดำ (`#000000`)**
   - **งดใช้สีพาสเทล/สีฉูดฉาด** (ฟ้า แดง เหลือง ฯลฯ) และงดเงา (`shadow=0`) หรือไล่สี
   - ใช้ **สีเทาอ่อนมาก (`#f2f2f2`)** เฉพาะจุดที่ต้องแยกบทบาทอย่างสุภาพ เช่น แถบหัวกล่องกลุ่ม (`swimlane`) และกล่องบุคลากร/ผู้ตัดสินใจ (แพทย์ เภสัชกร)
2. **รูปทรงตามมาตรฐาน ISO 5807:**
   - **สี่เหลี่ยมมุมฉาก (`rounded=0`)**: ขั้นตอนการประมวลผล กล่องกลุ่ม และกล่องประกอบ (ไม่ใช้มุมโค้งมนแบบ UI แอป)
   - **ข้าวหลามตัด (`rhombus;perimeter=rhombusPerimeter;`)**: จุดตัดสินใจ/เงื่อนไข พร้อมป้ายกำกับทุกทางออก (เช่น `ใช่` / `ไม่`)
   - **เอกสาร (`shape=document;`)**: ข้อมูลนำเข้า/ไฟล์เอกสาร
   - **แคปซูล (`rounded=1;arcSize=50;`)**: ใช้เฉพาะจุดเริ่ม/จบ (Terminator) เมื่อผังงานมี Start/End
3. **ใช้รูปแบบและน้ำหนักเส้นแทนสี:**
   - **เส้นทึบ (`strokeWidth=1` ถึง `1.2`)**: กระบวนการหลัก
   - **เส้นประ (`dashed=1;dashPattern=6 4;strokeWidth=1`)**: ส่วนเปรียบเทียบ การวัดผล และวงรอบข้อมูลจริง/ผลตอบกลับ
   - **เส้นขอบหนา (`strokeWidth=2`) + ตัวหนา**: เน้นกล่องผลลัพธ์สำคัญ (เช่น การแจ้งเตือน) แทนการใช้สีแดง
   - หัวลูกศรใช้สามเหลี่ยมทึบสีดำ (`endArrow=block;endFill=1;strokeColor=#000000;`) เส้นมุมฉาก (`edgeStyle=orthogonalEdgeStyle;rounded=0;`)
4. **ความเรียบง่ายและขนาดภาพ:**
   - ไม่ต้องใส่แถบคำอธิบายสี (Legend) เมื่อภาพใช้ขาว-ดำและเส้นทึบ/เส้นประที่สื่อความหมายได้ในตัวเอง
   - คุมความกว้างภาพประมาณ **550–600 px** ให้พอดีความกว้างเนื้อหาหน้า A4 ของรายงาน PIM (ขอบซ้าย 3.81 ซม. ขวา 2.54 ซม.) เพื่อไม่ให้ตัวอักษร `TH SarabunPSK` ถูกย่อจนเล็ก

## แนวทางออกแบบโหมดสถาปัตยกรรมระบบ (AWS Open-Canvas Style — สำหรับวางแผนและออกแบบโมดูลโค้ด)

ผู้ใช้เลือกสไตล์ **AWS Architecture (Open-Canvas)** สำหรับการคุยวางแผนและออกแบบสถาปัตยกรรมระบบ (อัปเดต 2026-12-20, ใช้กับแท็บหลัก `System Architecture` ใน `overview.drawio` → `architecture-v2.png`) โดยพักกฎขาว-ดำไว้ใช้ตอนเตรียมรูปลงเล่ม Word:

1. **1 บล็อกไอคอน = 1 โมดูลโค้ด (`.py`):** ใช้ไอคอนสี่เหลี่ยมจัตุรัสสีทึบขนาดเท่ากัน (`56×56 px`, `rounded=0`) ลายเส้นขาวข้างใน แยกสีตามหมวดหน้าที่ (เขียว = ข้อมูล/ส่งออก/Regime ที่เลือก, ม่วง = เตรียมข้อมูล/คัดกรอง, ส้ม = โมเดลหลัก/แจ้งเตือน, น้ำเงิน = เทียบ/วัดผล, แดงชมพู = UI/กราฟ, เทาจาง `#94A3B8` = กลุ่มข้อมูล/โมเดลที่ไม่ได้เลือกใช้, ลายเส้นขาว-ดำไม่มีพื้น = ผู้ใช้ภายนอก) **ไม่มีกล่องครอบซ้ำรอบแต่ละโมดูล** และมีชื่อแค่ **2 บรรทัด** ใต้ไอคอน
2. **ลดกล่องซ้อน (Minimal Containment / Rule of ≤3 Nesting):** หลีกเลี่ยงกล่องสี่เหลี่ยมซ้อนหลายชั้น (Box Maze) ให้วางโมดูลส่วนใหญ่ **โล่ง ๆ บนพื้นขาวโปร่งใส** แล้วใช้การจัดแนวกับพื้นที่ว่าง (Whitespace 60–100 px) แยกหมวดแทน ใส่กรอบครอบเฉพาะสิ่งที่จำเป็นจริง ๆ คือ กรอบระบบนอกสุด 1 ชั้น (`NarcoForecast v2`), กรอบกลุ่มย่อยที่ทำงานคู่ขนานกัน (`Forecast Tracks`), และเส้นประแนวนอนแบ่งโซน 1 เส้น (`Offline Local Application`)
3. **เส้นเชื่อม 90° แยกสีชัดเจน (Zero Crossings):** เส้นตรงมุมฉาก (`rounded=0`) สีเข้ม/ส้ม/น้ำเงินสำหรับสายทำงานจริง และเส้นประสีเทาสำหรับกลุ่มที่ตัดออกหรือ Feedback Loop · ระวังไม่ให้เส้นพาดทับข้อความหรือหัวข้อ
4. **การฝังไอคอน SVG และการส่งออก CLI บน Windows [ทดสอบ]:** เข้ารหัส SVG เป็น Base64 ในรูปแบบ `shape=image;html=1;imageAspect=1;aspect=fixed;image=data:image/svg+xml,<BASE64>;` (**ห้ามใส่ `;base64`**) · เมื่อสั่ง `draw.io.exe` บน PowerShell 5.1 ให้ใช้ `Start-Process -Wait` เพื่อรอให้ Electron เขียนไฟล์ PNG เสร็จจริงก่อนเปิดตรวจด้วย `read_file` (และระบุ `-p` เป็นเลขหน้าแบบ 1-indexed เช่น หน้า 4 ใช้ `-p 4`)

## style ที่ใช้บ่อย [ทางการ]

| ใช้ทำ | style |
|---|---|
| กล่องขั้นตอน | `rounded=1;whiteSpace=wrap;html=1;arcSize=12;` |
| จุดตัดสินใจ | `rhombus;perimeter=rhombusPerimeter;whiteSpace=wrap;html=1;` |
| เริ่ม/จบ | `ellipse;perimeter=ellipsePerimeter;whiteSpace=wrap;html=1;` หรือ `rounded=1;arcSize=50;` |
| ข้อมูล/ไฟล์ | `shape=document;whiteSpace=wrap;html=1;` หรือ `shape=cylinder3;` (ฐานข้อมูล) |
| ข้อความลอย | `text;html=1;align=center;verticalAlign=middle;` |
| กลุ่มมีหัว | `swimlane;startSize=30;html=1;` (`horizontal=0` หัวอยู่ด้านซ้าย) · กลุ่มมองไม่เห็น `group;` |
| เส้นมุมฉาก | `edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;` |
| เส้นประ | เพิ่ม `dashed=1;dashPattern=6 4;` |
| ข้อความบนเส้น | ใส่ใน `value` ของเส้น + `labelBackgroundColor=#FFFFFF;` สั้น 1-3 คำ |
| เส้นข้ามกันชัด | `jumpStyle=arc;jumpSize=8;` |

ตัวหนา/เอียง: `fontStyle` เป็น bitmask 1 หนา 2 เอียง 4 ขีดเส้นใต้ จุดเกาะเส้น `exitX/exitY/entryX/entryY` (0-1) ใช้เฉพาะเมื่อเส้นอัตโนมัติวิ่งผิด และใส่คู่ `exitPerimeter=0` ไม่ต้องใส่ waypoint ถ้าปล่อยให้จัดเส้นเอง

## ผังและระยะ

- ตารางตำแหน่ง [ชุมชน, jgraph xml-reference]: `x = คอลัมน์ × 180 + 40`, `y = แถว × 120 + 40` กล่อง 140×60 รูปข้าวหลามตัด 140×80 ปรับระยะได้แต่ให้เท่ากันทั้งภาพ วางทุกค่าให้ลงกริด 10
- ใช้ edgeStyle แบบเดียวทั้งภาพ เส้นไม่ควรตัดผ่านกล่อง ถ้าหลายเส้นมารวมจุดเดียวให้มีกล่องกลางรับ
- ให้ draw.io จัดผังเองได้ด้วย `--layout` [ทางการ] (ดูหัวข้อ CLI) เหมาะตอนร่างแรก แต่จะเลื่อนตำแหน่งที่วางไว้ จึงใช้กับไฟล์ร่างแล้วค่อยเก็บพิกัดที่ได้
- **ความกว้างสำหรับรายงาน:** หน้า A4 ขอบซ้าย 3.81 ขวา 2.54 ซม. เหลือกว้างประมาณ 14.6 ซม. ≈ 550 px ที่ 96 dpi ถ้าออกแบบภาพกว้างราว 550-600 px ขนาดตัวอักษรในภาพจะใกล้กับขนาดจริงในเล่ม ภาพที่กว้างกว่านี้มากจะถูกย่อจนตัวอักษรเล็กอ่านยาก ถ้าเนื้อหาเยอะให้เรียงบนลงล่างแทนซ้ายไปขวา

## ฟอนต์ภาษาไทย [ทดสอบ]

- ใช้ **`fontFamily=TH SarabunPSK;`** ทุก style ตามคู่มือ PIM (ผู้ใช้ตัดสินใช้ PSK ไม่ใช้ Sarabun New 2026-12-09)
- **ติดตั้งแบบทุกผู้ใช้แล้ว 2026-12-10:** 4 ไฟล์ `THSarabun*.ttf` ที่ `C:\Windows\Fonts` + ลงทะเบียน HKLM (ค่าเป็นชื่อไฟล์เปล่า เช่น `TH SarabunPSK (TrueType)` = `THSarabun.ttf`) ติดตั้งผ่าน `Start-Process powershell -Verb RunAs` ผู้ใช้กดอนุญาต UAC เอง รายการ HKCU เดิมลบแล้ว ส่วนไฟล์เดิมใน `%LOCALAPPDATA%\Microsoft\Windows\Fonts` ยังค้างอยู่ (ลบไม่ได้ขณะระบบใช้งาน ไม่มีผล) ไฟล์ต้นทางจาก `07-TH-Sarabun-PSK.zip` หน้า [13 ฟอนต์ SIPA บน f0nt.com](https://www.f0nt.com/release/13-free-fonts-from-sipa/) (สัญญา DIP & SIPA: ใช้ แจกจ่ายฟรี ห้ามขายแยก)
- **บทเรียนการติดตั้ง:** คัดลอกไฟล์ + เขียน registry อย่างเดียว โปรแกรมยังไม่เห็นฟอนต์จนกว่าจะออกจากระบบ ต้องเรียก `AddFontResourceW` (gdi32) กับแต่ละไฟล์แล้วส่ง `WM_FONTCHANGE` (0x001D) ไปที่ `HWND_BROADCAST` จึงใช้ได้ทันที และต้องปิดหน้าต่าง draw.io ที่เปิดค้างก่อนติดตั้ง เพราะ CLI ส่งงานไปทำในหน้าต่างที่เปิดอยู่ซึ่งจำรายชื่อฟอนต์ชุดเก่า ตรวจว่า Windows เห็นแล้วด้วย `System.Drawing.Text.InstalledFontCollection`
- **บทเรียน EFS (2026-12-10):** เครื่องนี้ตั้งให้โฟลเดอร์ใต้ `AppData` (รวม scratchpad ใน Temp และ `%LOCALAPPDATA%\Microsoft\Windows\Fonts`) **เข้ารหัสไฟล์ใหม่อัตโนมัติด้วย EFS** ไฟล์ฟอนต์ที่เข้ารหัสใช้ได้เฉพาะตอนเรียก `AddFontResourceW` เอง แต่หลังรีสตาร์ท บริการฟอนต์ของ Windows อ่านไฟล์ไม่ได้ ฟอนต์จึงหายเงียบ ๆ draw.io กับ Word จะแสดงด้วยฟอนต์สำรองทั้งที่ช่องฟอนต์ยังเขียนว่า TH SarabunPSK อาการที่เห็นคือตัวอักษรหน้าตาเปลี่ยนและข้อความล้นกรอบ
  - ตรวจ: `(Get-Item <ไฟล์>).Attributes` มีคำว่า `Encrypted` หรือใช้ `cipher /c <ไฟล์>` คัดลอกเข้า `C:\Windows\Fonts` จะล้มด้วยข้อความ "The specified file could not be encrypted"
  - `[IO.File]::Decrypt` ใช้ไม่ได้ (access denied ขณะฟอนต์ถูกโหลด) วิธีที่ได้ผลคือให้ผู้ใช้ปกติอ่านไบต์ (`ReadAllBytes`) แล้วเขียนลงโฟลเดอร์ที่ไม่เข้ารหัส เช่น `C:\Users\Public\<ชื่อชั่วคราว>` ซึ่งจะได้สำเนาที่ไม่เข้ารหัส จากนั้นค่อยคัดลอกแบบ admin เข้า `C:\Windows\Fonts` เสร็จแล้วลบโฟลเดอร์ชั่วคราว
  - ข้อสรุป: บนเครื่องนี้**อย่าติดตั้งฟอนต์แบบเฉพาะผู้ใช้** ให้ติดตั้งแบบทุกผู้ใช้เสมอ ถ้าฟอนต์ใด "หายหลังรีสตาร์ท" ให้ตรวจ EFS ก่อนอย่างอื่น
- วิธีที่ไม่ได้ผล [ทดสอบ]: `fontSource` ชี้ไฟล์ `file:///` และ `fontFamily=Sarabun` + `fontSource` Google Fonts ตอนส่งออกด้วย CLI ไม่โหลดฟอนต์
- ขนาด: เนื้อหาในกล่อง `fontSize=20` ข้อความบนเส้น `fontSize=18` (TH SarabunPSK ตัวเล็กกว่าฟอนต์อื่นที่ขนาดเดียวกัน 20 px ในภาพกว้าง ~700 px ดูใกล้ 14-16 pt ในเล่ม) หัวกลุ่มใช้ `fontStyle=1`
- ถ้าต้องส่งไฟล์ให้เครื่องอื่นที่ไม่มีฟอนต์ ให้ส่ง PNG ไม่ใช่ .drawio เพราะเครื่องนั้นจะแสดงด้วยฟอนต์แทน
- เปลี่ยนฟอนต์ทั้งภาพในครั้งเดียว: แก้ทุก style ให้ตรงกันเสมอ อย่าผสมหลายฟอนต์

## ส่งออกด้วย CLI [ทางการ: `draw.io --help` เวอร์ชัน 32.8.0]

```bash
"/c/Program Files/draw.io/draw.io.exe" -x -f png -s 3 -b 10 -o "report/figures/overview.png" "report/figures/overview.drawio"
```

| flag | ความหมาย |
|---|---|
| `-x` | ส่งออก (รับ .drawio, .vsdx, .csv, Mermaid .mmd ได้) |
| `-f png\|svg\|pdf\|jpg\|xml\|html\|json` | รูปแบบ (ถ้า `-o` มีนามสกุลจะใช้ตามนามสกุล) |
| `-o` | ไฟล์ผลลัพธ์ |
| `-s 3` | ขยาย 3 เท่า (ภาพคมพอสำหรับ Word และพิมพ์) |
| `-b 10` | ขอบรอบภาพเป็นพิกเซล (ค่าเริ่ม 0) |
| `-t` | พื้นหลังโปร่งใส (PNG/SVG) รายงานไม่ต้องใช้ |
| `--width` / `--height` | ย่อขยายให้พอดีความกว้าง/สูง คงสัดส่วน |
| `-p 2` | เลือกหน้าที่ 2 (เริ่ม 1) ค่าเริ่มคือหน้าแรก · `-a` ทุกหน้า (PDF/SVG) |
| `-e` | ฝังแผนภาพไว้ใน PNG/SVG/PDF ให้เปิดแก้ใน draw.io ได้อีก |
| `--theme light` | บังคับธีมสว่าง (ค่าเริ่มของ PNG ก็สว่างอยู่แล้ว) |
| `--layout verticalFlow\|horizontalFlow\|verticalTree\|horizontalTree\|radialTree\|organic` | จัดผังอัตโนมัติก่อนส่งออก หรือส่ง JSON เช่น `[{"layout":"elkLayered","config":{"elk.direction":"RIGHT"}}]` |
| `--normalize` | ซ่อมโมเดล: ย้ายเส้นไปอยู่ parent ที่ถูก เติม geometry ให้เส้นที่ขาด ขยาย container ที่ตัดลูก ไม่ขยับตำแหน่งที่วางไว้ |
| `-u` | ส่งออก XML แบบไม่บีบอัด (ใช้แปลงไฟล์ที่ผู้ใช้บันทึกแบบบีบอัดกลับมาอ่าน: `-x -f xml -u`) |

หมายเหตุ: CLI พิมพ์ error เรื่อง `disk_cache` / `Gpu Cache` ทุกครั้ง ไม่มีผลกับผลลัพธ์ ให้ดูบรรทัด `x.drawio -> x.png` แทน (`| grep -v ERROR`) และ path ภาษาไทยมีช่องว่าง ต้องครอบเครื่องหมายคำพูดเสมอ

**ใส่ Word:** แนะนำ PNG `-s 3` (SVG ใน Word บางรุ่นไม่แสดงข้อความแบบ HTML label) แทรกแล้ว Caption ใต้ภาพ "รูปที่ N ..." 14 pt ตัวหนากึ่งกลาง ตามคู่มือ (ดู skill `academic-report-writing` ไฟล์ formatting.md) แผนภาพที่ผู้จัดทำวาดเองไม่ต้องมีบรรทัดที่มา ถ้าดัดแปลงจากงานอื่นต้องใส่ "หมายเหตุ. ดัดแปลงจาก ..."

## เทคนิคจากชุมชน (ตรวจกับเครื่องนี้แล้วเฉพาะที่ติด [ทดสอบ])

- skill ทางการของ jgraph (drawio-mcp) แนะนำว่า flowchart มาตรฐานเขียนเป็น **Mermaid** แล้วให้ CLI แปลงและจัดผังเองได้ (`-x` รับ `.mmd`) ส่วน XML ใช้เมื่อต้องคุมตำแหน่ง สี และรูปแบบเอง [ชุมชน/ทางการ] โครงงานนี้ใช้ XML เป็นหลักเพราะต้องคุมฟอนต์และขนาดให้เข้ากับเล่ม
- ตรวจ schema ได้ด้วย `mxfile-1.0.xsd` จาก drawio.com + `xmllint` แต่ XSD ไม่ตรวจ style, id ซ้ำ หรือ parent ที่ไม่มีจริง จึงใช้ `check_drawio.py` แทน (เครื่องนี้ไม่มี xmllint)
- awesome-copilot draw-io skill: วางแผนผังก่อน → เขียน XML → รันสคริปต์ตรวจ → ค่อยเปิด [ชุมชน] (ตรงกับขั้นตอนข้างบน)
- `libavoidRouting=1` ร่วมกับ `orthogonalEdgeStyle` ให้เส้นอ้อมกล่อง [ทางการ] แต่ทำงานในตัวแก้ไข ต้องดูภาพที่ส่งออกว่าได้ผลจริง

## แหล่งที่มา (ค้น 2026-12-09)

- draw.io: [Generate and validate diagrams with AI](https://www.drawio.com/doc/faq/ai-drawio-generation), [Style reference](https://www.drawio.com/docs/reference/diagram-generation/style-reference/), [File format](https://www.drawio.com/docs/reference/file-format/)
- jgraph: [@drawio/mcp xml-reference.md](https://cdn.jsdelivr.net/npm/@drawio/mcp@1.5.0/src/xml-reference.md), [drawio skill](https://skills.sh/jgraph/drawio-mcp/drawio)
- ชุมชน: [awesome-copilot draw-io](https://awesome-copilot.github.com/instruction/draw-io/), [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill)
- `draw.io --help` บนเครื่องผู้ใช้ (32.8.0) เป็นแหล่งหลักของ flag CLI
