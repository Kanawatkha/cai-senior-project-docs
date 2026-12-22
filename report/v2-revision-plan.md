# NarcoForecast v2 Report Revision Plan (Chapters 1–3)

**Target working Markdown:** `report/[Report] ระบบพยากรณ์และแจ้งเตือนยาเสพติดประเภท 2.md`  
**Preserved v1 baseline (DO NOT EDIT):** `report/รายงาน_บทที่1-3_v1.md` (52 body pages / 71 total pages in Word)  
**Target Word output (later step):** `report/[Report] ระบบพยากรณ์และแจ้งเตือนยาเสพติดประเภท 2 - Copy.docx`  
**Plan Created:** 2026-12-21

---

## Global Guardrails & Hard Acceptance Criteria

- [ ] **Body length target:** Reduce Chapters 1–3 body from **52 pages** (v1) to **~27–32 pages** (~40–46 pages total including front matter & bibliography), proportional to PIM senior theses (23–33 pages for Ch. 1–3) and Q1 research papers (median 15 pages).
- [ ] **Zero dropped citations:** All **35/35 bibliography entries** MUST remain cited in Chapters 1–3 with balanced `<span style="color:#0066cc">...</span>` tags in the working `.md` (so the user's Word Bibliography Manager entries do not need to be deleted).
- [ ] **ASCII-normalized author names:** Keep `Proano`, `Yilmaz Sucuoglu`, `Candes`, `Kuhl` consistent across both `.md` and `.docx` so `TH SarabunPSK` never falls back to `Calibri`.
- [ ] **Writing quality:** Strictly follow `.claude/skills/academic-report-writing` and `.claude/skills/thai-academic-prose` (formal Thai academic prose, Semester-1 design/future tense in Ch. 3, zero AI Slop, zero fabricated citations/metrics).
- [ ] **Public-repo privacy:** Never include co-advisor's real name, email, hospital name, or patient data.
- [ ] **Protected sections:** Do NOT touch cover pages, approval page, front matter, or the Bibliography text already maintained by the user.

---

## Issue Status Overview

| Issue | Scope | Status |
|---|---|---|
| **Issue 1** | Content tightening, deduplication across Ch. 1–3, removal of Ch. 3 schedule | **`APPROVED — LOCKED`** |
| **Issue 2** | Heading hierarchy reduction & concise 1-line heading titles (≤ 46 chars) | **`APPROVED — LOCKED`** |
| **Issue 3** | Q1-style compact diagrams (4 focused half-page figures, official Thai monochrome) | **`APPROVED — LOCKED`** |
| **Issue 4** | Table consolidation & tightening (9 tables / 74 rows → 8 tables / ~43–45 rows) | **`APPROVED — LOCKED`** |
| **Issue 5** | Compact inline prose equation variable legends (`โดยที่ ...`) | **`APPROVED — LOCKED`** |
| **Issue 6** | Word `.docx` port polish (preserve 35 sources, auto TOC/LOF/LOT, visual QA) | **`APPROVED — LOCKED`** |

---

## Issue 1: Content Tightening & Deduplication (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)**  
**Goal:** Tighten non-table prose from **~64,169 chars** to **~39,000–42,500 chars** (~35–38% reduction) — and total Chapters 1–3 text including tables/equations from **~84,679 chars** to **~47,000–52,000 chars** — bringing total body length (combined with Issues 3, 4, 5) from **52 pages** down to **~27–32 pages**, while keeping **35/35 bibliography citations** intact, removing all `"17 โมดูล"` / `.py` filename drift (standardizing on **"สถาปัตยกรรมแบบแยกส่วน 5 ชั้น"** across Ch. 1 & Ch. 3), and eliminating 4-way cross-chapter repetition.

### Chapter 1 Target: ~11,500–12,500 total chars (~6–7 pages, down from 18,887 chars / ~11 pages)
- [ ] **`1.1` (7,413c → ~5,200–5,600c / ~2.5–2.8 pages):** Preserve full CARS narrative arc, strong academic pacing, 4 clinical/hospital problems, and 4 research gaps (do NOT over-shorten); trim deep secondary statistical details that duplicate Ch. 2 (e.g., `r = 0.912`, per-model sub-details).
- [ ] **`1.2` (2,096c → ~1,500–1,600c):** Retain all 4 objectives + 4 expected benefits; tighten each item from 3–4 lines to 1.5–2 sharp lines.
- [ ] **`1.3` (5,123c → ~2,800–3,100c / ~1.5 pages):** Eliminate duplication with Ch. 3; move formula/parameter specifics (11-metric breakdown, `h = 1` details, column-by-column specs, split ratios) to Ch. 3 and state principle-level scope cleanly across all 5 dimensions (including explicit out-of-scope limits); refer to 5 architectural layers (not 17 `.py` modules).
- [ ] **`1.4` (3,492c → ~1,800–2,000c / ~1.3 pages):** Retain **exact 10 key terms (`1.4.1–1.4.10`)** matching Issue 2; compress each definition from 5–6 lines to 2–3 crisp dictionary-style academic lines without duplicating Ch. 2 theory.

### Chapter 2 Target: ~20,500–22,500 total chars (~11–13 pages, down from 37,079 chars / ~21 pages)
- [ ] **`2.1` (4,014c → ~2,400–2,600c):** Keep Ministerial Regulation 2563, Thai FDA 2568 forms, and public/community hospital 3–13 item constraints (`Jaroonwattana 2563`, `Lapjit 2564`, `Sukhanon 2568`, `Almaktoom 2025`); remove column-by-column repetition covered in Ch. 3.
- [ ] **`2.2` (9,933c → ~5,800–6,300c):** Keep Equations `(2.1)–(2.5)` and Table 1; remove prose that merely repeats Table 1 cells; tighten Croston/TSB/IMAPA/SHOS/LightGBM-Tweedie/Synthetic/Rolling-Origin explanations by ~35%; compress `2.2.4` (4 Data Regimes) from 1,663c to ~900c (~2 crisp lines per regime).
- [ ] **`2.3` (5,522c → ~3,300–3,600c):** Keep Equations `(2.6)` MASE & `(2.7)` SPEC, `Vallejo-Huanga & Proano (2026)` convexity caveat, and all GA/Ensemble/Wilcoxon–Holm citations (`Tu`, `Sakib`, `Samniang`, `Wang`, `Martin`, `Sunendar`, `Azar`); cut textbook-level basic GA mechanics in half.
- [ ] **`2.4` (4,088c → ~2,600–2,800c):** Keep Equations `(2.8)–(2.9)` Conformal P-Control, Table 2, and all citations (`Knight`, `Hundman`, `Kim & Joe`, `Angelopoulos`, `Damato`, `Poly`, `Sun`); cut prose that repeats metric definitions already in Table 2.
- [ ] **`2.5` (4,993c prose → ~2,500–2,800c prose + tightened Table 3):** Rewrite `2.5.1` as **3–4 crisp cross-group synthesis paragraphs** focusing on contrast & limitations (stop repeating numbers already stated in `2.1–2.4`); let Table 3 carry per-study comparisons; close with a sharp 4-gap summary paragraph.

### Chapter 3 Target: ~15,000–17,000 total chars (~10–12 pages, down from 28,713 chars / ~20 pages)
- [ ] **`3.1` (1,862c → ~1,100–1,300c):** Present 5-layer architecture + 2 data-flow paths (experimental vs. operational offline) paired with Figure 1 and 5-row Table 4; remove all `"17 โมดูล"` and `.py` filename references.
- [ ] **`3.2` (5,120c → ~2,800–3,100c):** Stop repeating numeric parameters already shown in Table 5 and steps shown in Figure 2; tighten `บ.ย.ส. 2` schema & 2-tier fallback to 2 concise paragraphs; tighten 5 prep steps to 2–3 lines each.
- [ ] **`3.3` (4,204c → ~2,700–3,000c):** Retain all 3 forecast tracks, Equations `(3.1)–(3.3)`, Table 6, and `q_t` freeze safeguard; remove repetition of parameters already in Table 6.
- [ ] **`3.4` (3,201c → ~1,800–2,000c):** Tighten 6 benchmarks + 2 conventional upper bounds + Ablation/Multi-seed to 1–2 lines each; in `3.4.2`, reference **Table 2 directly** instead of re-listing all 11 metrics, focusing only on 4-regime stratification and Paired Wilcoxon–Holm; keep Table 7.
- [ ] **`3.5` (2,355c → ~1,500–1,700c):** Tighten PDPA allowlist, Streamlit dashboard, and CSV/draft `ร.ย.ส. 2` export paired with Figure 4; remove `.py` filenames.
- [ ] **`3.6` (753c → ~350–450c):** Keep 1 short lead-in paragraph (offline-first + Colab Pro synthetic-only policy) paired with 4–5 row Table 8; **remove `3.6.2` project schedule completely**.

### Issue 1 Verification Gate
- [ ] Automated check confirms **35/35 bibliography entries** cited in Chapters 1–3 (`0` dropped citations).
- [ ] Automated check confirms balanced `<span style="color:#0066cc">...</span>` tags, `0` AI-Slop phrases, Semester-1 future/design tense in Ch. 3, and `0` privacy leaks.

---

## Issue 2: Heading Structure & Concise 1-Line Titles (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)**  
**Goal:** Keep every H2–H3 heading **≤ 46 chars (≤ 42 base glyphs)** so **0 headings wrap onto 2 lines** in Word TOC or body; eliminate all 4 Level-4 (`H4`) headings; enforce PIM rule of ≥ 2 sibling subheadings (removing `3.6.1`/`3.6.2`); keep `1.4.1–1.4.10` concise 1-line Normal Bold terms (excluded from TOC).

### Exact Approved Heading Tree (Chapters 1–3)

- [ ] **Chapter 1:** `# บทที่ 1 บทนำ`
  - `## 1.1 ความเป็นมาและความสำคัญของปัญหา`
  - `## 1.2 วัตถุประสงค์และประโยชน์ของโครงงาน`
    - `### 1.2.1 วัตถุประสงค์ของโครงงาน`
    - `### 1.2.2 ประโยชน์ที่คาดว่าจะได้รับ`
  - `## 1.3 ขอบเขตของโครงงาน`
    - `### 1.3.1 ขอบเขตด้านข้อมูลและแผนสำรอง`
    - `### 1.3.2 ขอบเขตด้านแบบจำลองและการแจ้งเตือน`
    - `### 1.3.3 ขอบเขตด้านการทดลองและประเมินผล`
    - `### 1.3.4 ขอบเขตด้านโปรแกรมออฟไลน์`
    - `### 1.3.5 ข้อจำกัดนอกเหนือขอบเขตโครงงาน`
  - `## 1.4 นิยามศัพท์เฉพาะ` *(Normal Bold in Word, excluded from TOC; move full English terms into definition text)*:
    - `1.4.1 ยาเสพติดให้โทษในประเภท 2`
    - `1.4.2 อุปสงค์แบบขาดช่วงและเมทริกซ์ ADI–CV²`
    - `1.4.3 การแยกสัปดาห์ยาขาดคลัง`
    - `1.4.4 การปรับเรียบเอกซ์โพเนนเชียล (SES และ TSB)`
    - `1.4.5 คุณลักษณะ SHOS`
    - `1.4.6 อัลกอริทึมเชิงพันธุกรรม (GA)`
    - `1.4.7 ต้นทุนความคลาดเคลื่อนเชิงคลัง (SPEC)`
    - `1.4.8 ขอบบนคอนฟอร์มัลด้านเดียว`
    - `1.4.9 ภาวะล้าและการแจ้งเตือนแบบแบ่งระดับ`
    - `1.4.10 ตัวกรองข้อมูลส่วนบุคคล (PDPA)`

- [ ] **Chapter 2:** `# บทที่ 2 บทความเอกสารและงานวิจัยที่เกี่ยวข้อง`
  - `## 2.1 การบริหารคลังยาเสพติดให้โทษประเภท 2`
    - `### 2.1.1 กฎหมายและระบบรายงานยาเสพติดของ อย.`
    - `### 2.1.2 สภาพปัญหาคลังยาในโรงพยาบาลชุมชน`
  - `## 2.2 ทฤษฎีการพยากรณ์อุปสงค์แบบขาดช่วง`
    - `### 2.2.1 เมทริกซ์ ADI–CV² และภาวะยาขาดคลัง`
    - `### 2.2.2 วิธีพยากรณ์เชิงสถิติสำหรับอุปสงค์ขาดช่วง`
    - `### 2.2.3 คุณลักษณะ SHOS และการเรียนรู้ของเครื่อง`
    - `### 2.2.4 บริบทข้อมูล 4 รูปแบบกับการเลือกแบบจำลอง`
  - `## 2.3 อัลกอริทึมเชิงพันธุกรรมและตัวชี้วัดคลังยา`
    - `### 2.3.1 อัลกอริทึมเชิงพันธุกรรมในงานพยากรณ์`
    - `### 2.3.2 ตัวชี้วัดความแม่นยำและต้นทุน SPEC`
    - `### 2.3.3 การประเมินแยกกลุ่มและนัยสำคัญทางสถิติ`
  - `## 2.4 การตรวจจับความผิดปกติและระบบแจ้งเตือน`
    - `### 2.4.1 แนวทางตรวจจับความผิดปกติของยาควบคุม`
    - `### 2.4.2 ขอบบนคอนฟอร์มัลด้านเดียว`
    - `### 2.4.3 ภาวะล้าและการแจ้งเตือนแบบแบ่งระดับ`
  - `## 2.5 งานวิจัยที่เกี่ยวข้องและช่องว่างการวิจัย`
    - `### 2.5.1 การสังเคราะห์งานวิจัยที่เกี่ยวข้อง` *(NO H4 subheadings — 3–4 smooth synthesis paragraphs)*
    - `### 2.5.2 ตารางเปรียบเทียบและช่องว่างการวิจัย`

- [ ] **Chapter 3:** `# บทที่ 3 วิธีการดำเนินงาน`
  - `## 3.1 ภาพรวมและสถาปัตยกรรมของระบบ`
    - `### 3.1.1 สถาปัตยกรรมแบบแยกส่วน 5 ชั้น`
    - `### 3.1.2 เส้นทางการไหลข้อมูล 2 รูปแบบ`
  - `## 3.2 แหล่งข้อมูลและการเตรียมข้อมูล`
    - `### 3.2.1 ชุดข้อมูลจำลองและการฉีดความผิดปกติ`
    - `### 3.2.2 ข้อมูลจริงโรงพยาบาลและแผนสำรอง 2 ระดับ`
    - `### 3.2.3 ขั้นตอนไปป์ไลน์เตรียมข้อมูล 5 ขั้น`
  - `## 3.3 การออกแบบแบบจำลองและการแจ้งเตือน`
    - `### 3.3.1 แนวทางที่ 1 แบบจำลองฐาน SES และ TSB`
    - `### 3.3.2 แนวทางที่ 2 GA ร่วมกับ SES และ TSB`
    - `### 3.3.3 แนวทางที่ 3 GA แบบเดี่ยว (GA Standalone)`
    - `### 3.3.4 กลไกแจ้งเตือนคอนฟอร์มัล 2 ระดับ`
  - `## 3.4 การออกแบบการทดลองและเกณฑ์ประเมินผล`
    - `### 3.4.1 คู่เทียบมาตรฐานและการทดลองตัดองค์ประกอบ`
    - `### 3.4.2 ตัวชี้วัดและการทดสอบนัยสำคัญทางสถิติ`
    - `### 3.4.3 เกณฑ์เป้าหมายความสำเร็จของโครงงาน`
  - `## 3.5 การออกแบบโปรแกรมใช้งานแบบออฟไลน์`
    - `### 3.5.1 ตัวกรองข้อมูลส่วนบุคคล (PDPA Filter)`
    - `### 3.5.2 แดชบอร์ดและการแจ้งเตือนแบบอธิบายเหตุผล`
    - `### 3.5.3 การส่งออกรายงานสรุปและร่าง ร.ย.ส. 2`
  - `## 3.6 เครื่องมือที่ใช้ในการพัฒนา` *(single H2, no H3 children; `3.6.1`/`3.6.2` removed)*

### Issue 2 Verification Gate
- [ ] Every H2–H3 heading in TOC ≤ 46 chars (0 two-line wraps in Word TOC).
- [ ] Zero `####` (H4) headings remain; zero lonely `.1` subheadings remain.

---

## Issue 3: Professional Q1-Style Modular Diagrams (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)**  
**Goal:** Replace 3 tall full-page vertical tower diagrams with **4 compact, focused Q1-style figures (~1/3–1/2 A4 page each)** modeled after `Yilmaz Sucuoglu et al. (2026)`, `Limsakul & Talabgaew (2026)`, and `Sunendar et al. (2026)`, saving ~1.5 pages while drastically improving scannability.

### Shared Visual Design Standards (All 4 Figures)
- [ ] **Color Palette — Official Thai Academic Monochrome (User-updated 2026-12-21):** Pure white background (`#FFFFFF`), crisp black strokes (`#000000`, `1.3–2.0 pt`) and black text (`#000000`), ISO 5807 sharp-corner rectangles (`rounded=0`), using subtle light gray (`#F2F2F2` / `#E8E8E8`), bold borders (`strokeWidth=2`), and dashed lines (`dashed=1`) for role/emphasis differentiation (zero color fills, print-ready for official Thai reports).
- [ ] **Typography & Density:** `TH SarabunPSK` (16–18 pt in draw.io), **2–6 concise words per box (1–2 lines max)**, Open Canvas with orthogonal arrows (no heavy nested multi-layer container boxes).
- [ ] **Compact Aspect Ratio:** Width ~`820–840 px` × Height ~`280–460 px` → renders at `14.3 cm` wide × `5.5–8.5 cm` tall on A4 Word page (1/3 to 1/2 page max).
- [ ] **Source & QA:** 4 tabs inside `report/figures/report-diagrams.drawio`; validate with `check_drawio.py` (0 overlaps / 0 clips); export `-s 3` PNGs and inspect visually with `read_file` before embedding.

### Exact 4-Figure Blueprint
- [ ] **Figure 1 (`3.1.1` → `report/figures/fig3-1-overview.png`):**
  - *Style:* Compact horizontal / 2-column high-level overview (`Sunendar 2026`), ~`820 × 360 px` (~1/3–1/2 page).
  - *Blocks (~8–9 concise blocks):* Left: `ข้อมูลจำลอง (Synthetic)` + `แฟ้มจริง รพ. (บ.ย.ส. 2) → PDPA Filter` → Center: `1. ชั้นเตรียมข้อมูล (5 ขั้น)` → `2. ชั้นแบบจำลองและแจ้งเตือน (SES/TSB, GA, Conformal)` → Right 2 branches: Top `3. ชั้นประเมินผล (คู่เทียบ 6 วิธี & 11 ตัวชี้วัด)` · Bottom `4. แดชบอร์ดออฟไลน์ (กราฟ, เตือน 3 ระดับ, ร่าง ร.ย.ส. 2)` ↔ `แพทย์ที่ปรึกษาร่วม`.
  - *Caption:* `รูปที่ 1 ภาพรวมสถาปัตยกรรมระบบพยากรณ์และแจ้งเตือนยาเสพติดประเภท 2`
- [ ] **Figure 2 (`3.2.3` → `report/figures/fig3-2-prep.png`):**
  - *Style:* Compact left-to-right ISO 5807 flowchart (`Limsakul 2026`), ~`840 × 300 px` (~1/3 page).
  - *Blocks (7 blocks):* `ข้อมูลจ่ายยาดิบ` → `1. รวมรายสัปดาห์ (+ตัดคืนยา)` → Decision `มีคอลัมน์คงเหลือ?` (Yes → `2. กรองสัปดาห์ยาขาดคลัง` / No → dashed Tier-1 fallback bypass) → `3. จำแนก ADI–CV² (SES/TSB)` → `4. สร้างคุณลักษณะ SHOS` → `5. แบ่งเวลา Rolling Origin`.
  - *Caption:* `รูปที่ 2 ขั้นตอนการเตรียมข้อมูลรายสัปดาห์และการแบ่งชุดเวลาแบบไม่รั่วไหล`
- [ ] **Figure 3 (opening of `3.4.1`, bridging `3.3` → `3.4` → `report/figures/fig3-3-modeling.png`):**
  - *Style:* Open-Canvas hierarchical tree (`Yilmaz Sucuoglu 2026`), ~`840 × 460 px` (~1/2 page — hero figure).
  - *Blocks (top-to-bottom):* Top `ข้อมูลหลัง Rolling Origin` → splits into:
    - Left/Center (3 Primary Tracks): `แนวทาง 1: SES / TSB`, `แนวทาง 2: GA + SES/TSB`, `แนวทาง 3: GA Standalone` → merge into `Conformal Alert ด้านเดียว (90% / 95%)` → `แจ้งเตือน 3 ระดับ (เขียว / เหลือง / แดง)`
    - Right (Benchmarks): `คู่เทียบพยากรณ์ 6 วิธี` + `คู่เทียบขอบบน 2 วิธี`
    - Bottom merge: `การประเมินผล 11 ตัวชี้วัด แยก 4 กลุ่ม ADI–CV² + Wilcoxon–Holm`.
  - *Caption:* `รูปที่ 3 โครงสร้างแบบจำลองพยากรณ์ กลไกแจ้งเตือนคอนฟอร์มัล และการประเมินเปรียบเทียบ`
- [ ] **Figure 4 (`3.5.2` → `report/figures/fig3-4-offline-app.png`):**
  - *Style:* Compact left-to-right workflow inside light dashed offline boundary (`ประมวลผลออฟไลน์ 100% ภายในเครื่อง`), ~`840 × 280 px` (~1/3 page).
  - *Blocks (6 blocks):* `อัปโหลดแฟ้ม บ.ย.ส. 2` → `PDPA Allowlist Filter` → `เตรียมข้อมูล & พยากรณ์ 90%/95%` → `แดชบอร์ด & เตือน 3 ระดับ` → `แพทย์ยืนยัน / Feedback` → `ส่งออก CSV & ร่าง ร.ย.ส. 2`.
  - *Caption:* `รูปที่ 4 ผังการทำงานของโปรแกรมแดชบอร์ดออฟไลน์และการคัดกรองข้อมูลส่วนบุคคล`

### Issue 3 Verification Gate
- [ ] All 4 diagrams pass `check_drawio.py` with 0 errors and pass visual inspection via `read_file`.
- [ ] Keep existing v1 PNGs (`fig3-1-architecture.png`, `fig3-2-prep-forecast.png`, `fig3-3-offline-app.png`) untouched in `report/figures/` so `report/รายงาน_บทที่1-3_v1.md` and `slides/README.md` remain unbroken; reference the 4 new PNGs 1-to-1 in v2 Markdown & Word.

---

## Issue 4: Table Consolidation & Tightening (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)**  
**Goal:** Reduce from **9 tables (74 data rows, ~13 Word pages)** to **8 concise tables (~43–45 data rows, ~6.5–7 Word pages)** — saving ~6 pages with zero loss of academic substance, while ensuring compact tables (`Tables 1, 4, 5, 6, 7, 8`) fit cleanly within a single page each.

### Table-by-Table Specification & Verification Checklist

- [ ] **Table 1 (`2.2.1` — ADI–CV² 4-Regime Matrix):**
  - **Action:** Keep all **4 data rows** (5 columns).
  - **Edits:** Shorten table caption to 1 line (e.g., `ตารางที่ 1 เกณฑ์จำแนกรูปแบบอุปสงค์ 4 กลุ่มตามเมทริกซ์ ADI–CV²`); tighten Column 4 (`ลักษณะพฤติกรรมข้อมูล`) phrases slightly; keep `*หมายเหตุ.*` referencing Syntetos & Boylan (2005) and Jaikla et al. (2027).
  - **Target height:** ~0.4 page (fits on 1 page).

- [ ] **Table 2 (end of `2.4.3` — 11 Evaluation Metric Formulas across 3 Dimensions):**
  - **Action:** Keep all **11 data rows** (4 columns) so formulas stay centralized instead of inflating prose.
  - **Edits:** Shorten caption to 1 line (`ตารางที่ 2 สรุปสูตรคำนวณตัวชี้วัดการประเมินผล 3 มิติ (11 ตัวชี้วัด)`); shorten Column 1 dimension labels (`ความแม่นยำ/คลัง`, `ขอบบนพยากรณ์`, `ตรวจจับผิดปกติ`) so they do not wrap to 3 lines per row; keep Column 4 (`การตีความผล`) to 1 concise line per row.
  - **Target height:** ~1.0–1.2 pages (down from ~2.0 pages).

- [ ] **Table 3 (`2.5.2` — Related Literature & Research Gap Synthesis):**
  - **Action:** Consolidate from **12 rows → 8–9 rows** (grouping closely related pairs, e.g., Thai Category 2 narcotic hospital studies; Thai ADI–CV²/TSB pharmacy studies) while retaining **100% of cited works** (no dropped citations).
  - **Edits:** Rewrite every cell from full multi-line sentences into sharp **1–2 line telegraphic phrases**; keep 5 columns (`งานวิจัย | บริบท/ข้อมูล | วิธีการหลัก | ข้อจำกัด/ช่องว่าง | การต่อยอดในโครงงานนี้`).
  - **Target height:** ~1.5–1.8 pages (down from ~4.0 pages).

- [ ] **Table 4 (`3.1` — 5-Layer System Architecture Summary):**
  - **Action:** Consolidate from **17 rows × 4 columns → 5 rows × 3 columns** grouped by the **5 architectural layers** (`0. แหล่งข้อมูล`, `1. ชั้นเตรียมข้อมูล`, `2. ชั้นแบบจำลองและแจ้งเตือน`, `3. ชั้นประเมินผล`, `4. โปรแกรมใช้งานออฟไลน์`).
  - **Edits:** **Remove the `.py` target filename column** (`src/data/...`) — too rigid/granular for a Semester-1 proposal and redundant with diagrams/prose. Use columns: `ชั้นของระบบ | องค์ประกอบหลัก | ข้อมูลเข้าและผลลัพธ์หลัก`.
  - **Target height:** ~0.6–0.7 page (fits on 1 page; down from ~2.8 pages).

- [ ] **Table 5 (`3.2.1` — Simulation & Synthetic Anomaly Injection Parameters):**
  - **Action:** Keep all **6 data rows** (3 columns).
  - **Edits:** Shorten Column 3 (`รายละเอียดและเหตุผลอ้างอิง`) by ~30% while keeping all key numbers (12 main + 4 sensitivity drugs × 104 wks, ADI/CV² ranges, 3–8% stockout, 2.5–4.0× Spike, 1.8–2.5× Sustained Shift) and citations (Lapjit & Chadbunchachai, 2564; Kalaya et al., 2562).
  - **Target height:** ~0.6 page (fits on 1 page; down from ~1.0 page).

- [ ] **Table 6 (`3.3.3` — GA Chromosome & Constraint Design for 3 Modes):**
  - **Action:** Keep all **3 data rows** (4 columns) as-is.
  - **Edits:** Shorten caption to 1 line (`ตารางที่ 6 โครงสร้างโครโมโซมและเงื่อนไขของอัลกอริทึมเชิงพันธุกรรม 3 รูปแบบ`).
  - **Target height:** ~0.4 page (fits on 1 page).

- [ ] **Table 7 (`3.4.3` — 5-Dimension Quantitative Success Criteria):**
  - **Action:** Keep all **5 data rows** (3 columns).
  - **Edits:** Compress Column 3 (`เกณฑ์เป้าหมายความสำเร็จ`) from 4–5 line prose paragraphs into crisp quantitative threshold statements while preserving **every approved numeric target**: `MASE < 1.0`, lower `SPEC (3:1)` with `p < 0.05`, `CV < 5%` across 5–10 seeds + full Ablation, Coverage `85–95%` (90% bound) & `90–99%` (95% bound) + lower Pinball Loss than `±1.96σ`, `Recall ≥ 80%`, `Delay ≤ 2 wks`, `False Alarm ≤ 6/52 wks`, `PDPA 100%`, `≤ 10 s/drug`, valid UTF-8 BOM CSV + draft `ร.ย.ส. 2`.
  - **Target height:** ~0.6 page (fits on 1 page; down from ~1.2 pages).

- [ ] **Table 8 (`3.6` — Development Hardware & Software Environment):**
  - **Action:** Consolidate from **7 rows → 4–5 rows** (3 columns):
    1. `ฮาร์ดแวร์หลัก` (Acer Nitro AN515-57: i5-11400H, RAM 15.8 GB, RTX 3050 4 GB, Windows 11)
    2. `ทรัพยากรเสริม (คลาวด์)` (Google Colab Pro — synthetic & GA multi-seed only; strictly prohibited for hospital data)
    3. `ภาษาและไลบรารีวิเคราะห์/AI` (Python 3.13, NumPy, Pandas, SciPy, Statsmodels, Scikit-learn, LightGBM)
    4. `แดชบอร์ดและเครื่องมือพัฒนา` (Streamlit, Plotly, Matplotlib, Git/GitHub, VS Code, Draw.io)
  - **Target height:** ~0.5 page (fits on 1 page; down from ~1.0 page).

- [ ] **Old Table 9 (`3.6.2` — Project Schedule Gantt Chart):**
  - **Action:** **REMOVE completely** (together with section `3.6.2`).
  - **Result:** Final report has continuous numbering **`ตารางที่ 1` – `ตารางที่ 8`**.

---

## Issue 5: Compact Equation Variable Legends (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)**  
**Goal:** Retain **all 12 equations `(2.1)–(2.9)` and `(3.1)–(3.3)`** with zero mathematical loss, while converting all 46 bullet-style legend lines (3,507 chars / ~4 pages) into **10 concise inline prose paragraphs (~1,800 chars / ~1 page)** modeled after Q1 papers (`Martin 2020`, `Angelopoulos 2023`, `Nathan 2026`), saving ~3 full pages.

### Exact Specification & Verification Checklist
- [ ] **Keep all 12 display equations intact:** Ch. 2 `(2.1)–(2.9)` (ADI, CV², SES, TSB, SHOS, MASE, SPEC, Conformal Upper Bound, Quantile Tracking) and Ch. 3 `(3.1)–(3.3)` (GA Ensemble, GA Standalone, 3-Level Alert Rule).
- [ ] **Convert bullet legends to inline prose:** Immediately below each equation (or paired equations), write a single flush-left (`first_line_indent=False`) prose paragraph starting with `โดยที่ ...` defining each new symbol cleanly in 1–3 lines (no standalone `โดยที่` line, no `- $x$ คือ ...` bullets).
- [ ] **Combine adjacent paired equation legends:**
  - Place `(2.1)` ADI and `(2.2)` CV² consecutively followed by one combined `โดยที่ ...` prose paragraph.
  - Keep `(2.8)` and `(2.9)` paired with one concise `โดยที่ ...` prose paragraph (already paired, convert 5 bullets → 1 crisp paragraph).
- [ ] **No redundant re-definitions:** Do not repeatedly re-define already-introduced base variables ($y_t, \hat{y}_t$) in subsequent equations; define only newly introduced symbols.
- [ ] **Word OMML rendering:** Keep borderless 2-column equation tables (centered native OMML + right-aligned `(X.Y)` in `TH SarabunPSK 16 pt`).

### Issue 5 Verification Gate
- [ ] All 12 equations `(2.1)–(2.9)` and `(3.1)–(3.3)` present and accurately numbered.
- [ ] Zero standalone `โดยที่` + bullet legend blocks remain in Chapters 1–3.

---

## Issue 6: Final Word `.docx` Build & Verification Polish (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)**  
**Goal:** Port v2 Chapters 1–3 cleanly into `report/[Report] ระบบพยากรณ์และแจ้งเตือนยาเสพติดประเภท 2 - Copy.docx` while preserving **100% of the user's 35 Word Bibliography sources** (`customXml/item1.xml`) and live `BIBLIOGRAPHY \l 1054` section, adding auto-updating List of Figures & List of Tables, and passing automated + visual PDF QA.

### Zero-Data-Loss Safeguards (MANDATORY)
- [ ] Verify Word is closed (zero `~$*` lock files in `report/`) before touching `- Copy.docx`.
- [ ] Save a safety backup of current `- Copy.docx` in `scratch/` before splicing.
- [ ] **Read base ZIP directly from current `- Copy.docx`** (NEVER from the old original `.docx`) so `customXml/item1.xml` (all 35 `<b:Source>` entries), cover pages, approval page, Abstract TH/EN, Acknowledgments, and the entire `บรรณานุกรม` (`BIBLIOGRAPHY \l 1054`) remain **100% untouched**.
- [ ] Splice ONLY between the Section Break after List of Tables and the `บรรณานุกรม` heading.

### Builder Updates for v2 Structure
- [ ] Embed all **4 new compact PNG figures** (`fig3-1-overview.png`, `fig3-2-prep.png`, `fig3-3-modeling.png`, `fig3-4-offline-app.png`) at `14.3 cm` width × `5.5–8.5 cm` height, centered, `keepNext`, with `14 pt Bold` centered captions + `SEQ รูปที่` fields.
- [ ] Build all **8 concise tables (`ตารางที่ 1–8`)** with tailored column widths summing to `8306 dxa` (`14.65 cm`), `tblHeader` repeating headers, `cantSplit` rows, `SEQ ตารางที่` fields, and zero mid-syllable Thai header breaks.
- [ ] Build all **12 native OMML equations** `(2.1)–(2.9)`, `(3.1)–(3.3)` in borderless 2-column tables + flush-left inline `โดยที่ ...` prose legends (`first_line_indent=False`).
- [ ] Enforce `TH SarabunPSK` (`<w:cs/>` + `th-TH`) uniformly across all styles (`Normal 16 pt`, `H1 20 pt`, `H2 18 pt`, `H3 16 pt Bold`, `TOC 1–3 16 pt`, `table of figures 16 pt`), strip all `<span ...>` tags, and ensure ASCII-normalized author names (`Proano`, `Yilmaz Sucuoglu`, `Candes`, `Kuhl`) match the Bibliography 100%.

### Auto-Updating TOC, List of Figures & List of Tables
- [ ] Inject native Word **`TOC \h \z \c "รูปที่"`** field below `สารบัญรูปภาพ` header (auto-populates `รูปที่ 1–4` with leader dots & page numbers).
- [ ] Inject native Word **`TOC \h \z \c "ตารางที่"`** field below `สารบัญตาราง` header (auto-populates `ตารางที่ 1–8` with leader dots & page numbers).
- [ ] Run Microsoft Word 16.0 COM to update **ONLY** `TablesOfContents`, `TablesOfFigures`, and `wdFieldSequence` (`SEQ`) fields — **explicitly SKIPPING `BIBLIOGRAPHY` fields** so the user's manual Bibliography formatting remains 100% untouched — then `Repaginate()`, save, and export temporary verification PDF to `scratch/`.

### Final Verification Gate (Automated + Visual)
- [ ] Automated XML check confirms: `<b:Source> == 35`, `BIBLIOGRAPHY` field intact, `0` leftover markdown/HTML/LaTeX artifacts, `35/35` cited references, `0` two-line TOC wraps.
- [ ] Visual PDF inspection via `read_file` confirms: untouched covers & approval page, crisp 1-line TOC, populated List of Figures (4 items) & List of Tables (8 items), all 4 new figures, sample tables/equations, intact 35-item Bibliography, and body length within target **~27–32 pages**.

---

## Execution Order (User-Approved Review Gate Before Word)
1. **Stage A (Issue 3):** Draw all 4 new Q1-style diagrams in `report/figures/report-diagrams.drawio`, validate with `check_drawio.py`, export `-s 3` PNGs, and visually inspect all 4 PNGs via `read_file`.
2. **Stage B (Issues 1, 2, 4, 5):** Rewrite Chapters 1–3 in `report/[Report] ระบบพยากรณ์และแจ้งเตือนยาเสพติดประเภท 2.md` strictly per locked specs (keeping `# บรรณานุกรม` intact); run automated audit script checking 35/35 citations, heading lengths ≤ 46 chars, 8 tables, 4 figures, 12 equations, inline `โดยที่`, 0 AI Slop, 0 privacy leaks.
3. **USER REVIEW GATE (STOP HERE):** Present updated Markdown + 4 new diagrams to the user for review and any Markdown tweaks BEFORE touching Word.
4. **Stage C (Issue 6 — On User Command Only):** Build updated `report/[Report] ระบบพยากรณ์และแจ้งเตือนยาเสพติดประเภท 2 - Copy.docx` directly from current `- Copy.docx`, update ONLY TOC/LOF/LOT/SEQ via Word COM (skipping `BIBLIOGRAPHY`), export verification PDF, and visually inspect rendered pages via `read_file`.
5. **Stage D (Word Visual & Typography Polish — `APPROVED` 2026-12-21):** After full 32-page visual inspection of `- Copy.docx`, apply final OMML equation, table-keeping, page-balance, non-breaking space, and bold-consistency polish across `.md` + Word builder, rebuild `- Copy.docx`, and re-verify every fixed page visually.

---

## Stage D: Word Visual & Typography Polish (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)** — Derived from full 32-page visual inspection (`p.12–p.43`) of v2 `- Copy.docx`.

### D1. Native OMML Equation Polish (106 `<m:oMath>` objects)
- [ ] **Math operator spacing:** Remove `<m:nor/>` from binary/relational operators (`=`, `+`, `−`, `<`, `>`, `≤`, `≥`, `∈`, `·`, `±`, `×`, `,`) so Word applies native LaTeX-style spacing around operators across all 12 display equations and inline math.
- [ ] **Equation `(2.7)` SPEC:** Split intentionally into 2 balanced `\begin{aligned}` lines (shortage $\alpha_1$ term on line 1, holding $\alpha_2$ term + $(t - i + 1)$ on line 2) so it never wraps awkwardly mid-parenthesis.
- [ ] **Aligned `=` & `cases` spacing in `(2.4)`, `(2.5)`, `(3.3)`:** Emit `<m:aln/>` on `=` inside `<m:eqArr>` for dead-straight vertical alignment and widen spacing before `เมื่อ` inside `cases`.
- [ ] **Equation `(2.6)` MASE:** Tune math font size/spacing so nested fractions breathe cleanly.
- [ ] **Unescape `\_` in `\text{...}`:** Fix literal `net\_qty` in `3.2.3` → `net_qty`.
- [ ] **Bind equations to legends:** Set `keepNext` on equation table cell paragraphs so equations (e.g., `(2.5)`) never detach from their `โดยที่ ...` prose legend across a page break.

### D2. Table Integrity & Column Balance
- [ ] **Zero split compact tables:** Set `keepNext` across all rows (except last row) of Tables `1, 4, 5, 6, 7, 8` so Tables `4` and `6` never split 1 row + remaining rows across pages.
- [ ] **Table 1 (`2.2.1`):** Widen `เงื่อนไข ADI` & `เงื่อนไข CV²` (`1080 → 1300 dxa`) so every condition fits on 1 line; tighten `*หมายเหตุ.*` onto 1 line.
- [ ] **Table 2 (`2.4.3`):** Widen formula column (`+180 dxa`), set `math_sz=18`, and enforce uniform left-aligned inline math on all 11 rows so `Pinball Loss` has right padding and `RMSSE`/`Precision` align with sibling rows.
- [ ] **Table 3 (`2.5.2`):** Tighten vertical cell padding (`42 dxa`) to avoid trailing 2-line page spill.

### D3. Page Balance, Keep-With-Next & Non-Breaking Spaces
- [ ] **Eliminate almost-empty trailing pages:** Tighten orphan words in Ch. 1 (`1.1`, `1.3`, `1.4`) + compact `1.4` spacing so Ch. 1 finishes cleanly on **7 full pages** (no 6-line p.8); tighten `2.5.1` by ~2.5 lines so Ch. 2 finishes cleanly with **zero 2-line trailing page**.
- [ ] **Keep headings + lead-in + figure/table together:** Add `keepLines` on lead-in paragraphs and `keepNext` before `![รูปที่` so `3.4 / 3.4.1 + Fig 3` and `3.6 + Table 8` never separate across pages.
- [ ] **Non-breaking space (`\u00A0`) lock:** Auto-insert `\u00A0` in `รูปที่ N`, `ตารางที่ N`, `สมการที่ (`, `ร.ย.ส. 2`, `บ.ย.ส. 2`, `ประเภท 2`, `ร้อยละ N` during Word generation so single digits never orphan onto a new line.

### D4. Bold Consistency & Minor Text Sync
- [ ] Remove inconsistent inline bold in `1.3.1` list items and body prose (`2.2.4`, `3.2.2`, `3.3.2`, `3.4.1`) per PIM academic thesis style (retain bold strictly for headings, captions, table headers, and numbered procedural steps in `3.1.2` / `3.2.3`).
- [ ] Sync `2.4.2` normal-distribution upper bound ($\hat{y} \pm 1.96\sigma$) with `3.4.1` and tighten `3.4.2` future tense (`ระบบจะคำนวณ...`).

---

## Stage E: Publication-Grade Equation Legends & APA 3-Line Tables (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-21)** — User selected **Style B (APA 7th / Q1 Three-Line Academic Tables)** and Thai academic aligned `โดยที่` variable legends matching reference paper *Kalaya et al. (2562)*.

### E1. Aligned `โดยที่` Variable Legend Tables (All 10 Blocks / 12 Equations)
- [ ] Convert all 10 inline `โดยที่ ...` prose paragraphs in `.md` into uniform `โดยที่` + `- $var$ = definition` blocks.
- [ ] Render in Word as an indented (`720 dxa`) **borderless 3-column aligned table** (`OMML symbol` | `=` | `definition`) so every `=` aligns in one dead-straight vertical column, multi-line definitions wrap cleanly under Column 3, and `keepNext` binds the entire block to its equation.

### E2. OMML Equation Micro-Polish (4 Targeted Upgrades)
- [ ] **Equation `(3.1)`:** Replace inner `โดยที่` with `ภายใต้เงื่อนไข` so it does not repeat `โดยที่` on two consecutive lines.
- [ ] **Equation `(3.3)`:** Shorten case labels to `วิกฤต (แดง)`, `เฝ้าระวัง (เหลือง)`, `ปกติ (เขียว)` so `Alert_{t+1} = { ...` sits centered on one clean horizontal line without wrapping.
- [ ] **Comma spacing in OMML:** Auto-insert space after `,` inside sets/intervals (`(0, 1]`, `{0.10, 0.05}`, `{SES, TSB, Croston, IMAPA}`).
- [ ] **Equation `(2.6)` MASE:** Add thin spacing between `\frac{1}{h}` / `\frac{1}{n-1}` and `\sum`.

### E3. Academic First-Mention Rule & Minor Fixes
- [ ] Restore full English first-mention names for `IMAPA`, `RMSSE`, and `wMAPE`.
- [ ] Prevent mid-word wrap on `สมการที่ (2.9)` in `2.4.2` and refine `(ยส.2 จำนวน 3–13 รายการ)` in Table 3 Row 1.

### E4. Style B (APA 7th / Q1 Three-Line Tables) & Chapter-End Balance
- [ ] Upgrade all 8 tables (`ตารางที่ 1–8`) to **APA 7th / Q1 Three-Line style** (`1 pt` top/bottom black borders, `0.75 pt` header divider, subtle `#F5F5F5` header fill, zero vertical borders, ultra-light `#D9D9D9` horizontal row hairlines).
- [ ] Tune compact height on Table 2 (`vpad=26`) and chapter-end spacing so Ch. 1–3 finish with balanced, well-filled pages and zero 2–3 line trailing pages.

---

## Stage F: Sync Report With Finalized 8-Slide Proposal (`APPROVED — LOCKED`)
**Status:** **`APPROVED` (2026-12-22)** — Align Ch. 1 and Ch. 3 with finalized slides and `presentation-outline.md` V6 (retain Thai term **`ออฟไลน์`** per user decision; keep co-advisor/hospital anonymous per public-repo rule).

### F1. Domain-Expert Realism Review of Synthetic Data (*Face Validation*)
- [ ] **`1.3.1` (L53, L55):** State that synthetic data structure and parameters (drug count, zero-demand ratio, dispensing range, anomaly patterns) undergo realism review by the co-advisor physician before model training/testing; sync fallback level 2.
- [ ] **`3.2.1` (L367) & `3.2.2` (L384):** Describe the face-validation loop with the co-advisor physician and parameter adjustment before experiments; sync fallback level 2.
- [ ] **`3.4.3` Table 7 (below Table 7):** Add concise note confirming synthetic data realism review by the co-advisor physician prior to experiment execution.

### F2. Core Models (`SES`, `TSB`, `GA`) vs. Extended Benchmarks (`6 วิธี`)
- [ ] **`1.1` (L27), `1.2.1` (L36), `1.2.2` (L43), `1.3.3` (L65):** Clearly separate primary core models (`SES/TSB`, `GA + SES/TSB`, `GA Standalone`) + minimum baseline `Naïve` (required for `MASE < 1.0`) from the remaining 5 extended benchmarks (`Croston, IMAPA, Simple Average, Linear Regression, LightGBM-Tweedie`) performed as scope extensions when time permits.
- [ ] **`3.1.1` Table 4 (L353), `3.1.2` (L360), `3.4.1` (L467):** Mirror the exact core vs. extended benchmark distinction consistently across Chapter 3.
