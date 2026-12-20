"""ตรวจโครงสร้างไฟล์ .drawio ที่เขียนด้วยมือก่อนเปิดหรือส่งออก

ใช้: python -I -X utf8 check_drawio.py <file.drawio> [...]
ตรวจ: XML อ่านได้, ไม่มี comment, ไม่บีบอัด, มี cell 0 และ 1, id ไม่ซ้ำในหน้าเดียวกัน,
parent/source/target ชี้ไปยัง cell ที่มีจริง, vertex กับ edge ไม่ซ้อนกัน, ทุก cell มี mxGeometry,
ทุก style มี html=1, รูปทรงที่ไม่ใช่สี่เหลี่ยมมี perimeter
"""
import sys
import xml.etree.ElementTree as ET

NON_RECT = {"ellipse": "ellipsePerimeter", "rhombus": "rhombusPerimeter",
            "hexagon": "hexagonPerimeter", "triangle": "trianglePerimeter",
            "parallelogram": "parallelogramPerimeter"}


def style_dict(style):
    d = {}
    for part in (style or "").split(";"):
        if not part:
            continue
        if "=" in part:
            k, v = part.split("=", 1)
            d[k] = v
        else:
            d[part] = None
    return d


def check(path):
    errs, warns = [], []
    raw = open(path, encoding="utf-8").read()
    if "<!--" in raw:
        errs.append("มี XML comment (ห้ามใช้)")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        return [f"XML อ่านไม่ได้: {e}"], warns
    if root.tag != "mxfile":
        warns.append("ไม่ได้ห่อด้วย <mxfile>")
    diagrams = root.findall("diagram") if root.tag == "mxfile" else [root]
    for di, dg in enumerate(diagrams, 1):
        model = dg.find("mxGraphModel") if dg.tag == "diagram" else dg
        if model is None:
            errs.append(f"หน้า {di}: ไม่มี mxGraphModel (อาจถูกบีบอัด ให้เขียนแบบไม่บีบอัด)")
            continue
        cells = model.find("root")
        if cells is None:
            errs.append(f"หน้า {di}: ไม่มี <root>")
            continue
        ids, items = set(), []
        for c in cells:
            cell = c if c.tag == "mxCell" else c.find("mxCell")
            cid = c.get("id")
            if cid is None:
                errs.append(f"หน้า {di}: cell ไม่มี id")
                continue
            if cid in ids:
                errs.append(f"หน้า {di}: id ซ้ำ '{cid}'")
            ids.add(cid)
            items.append((cid, cell if cell is not None else c))
        if "0" not in ids or "1" not in ids:
            errs.append(f"หน้า {di}: ต้องมี cell id='0' และ id='1' parent='0'")
        for cid, cell in items:
            if cid in ("0", "1"):
                continue
            p = cell.get("parent")
            if p not in ids:
                errs.append(f"หน้า {di}: '{cid}' parent '{p}' ไม่มีอยู่จริง")
            v, e = cell.get("vertex") == "1", cell.get("edge") == "1"
            if v and e:
                errs.append(f"หน้า {di}: '{cid}' เป็นทั้ง vertex และ edge")
            if cell.find("mxGeometry") is None and (v or e):
                errs.append(f"หน้า {di}: '{cid}' ไม่มี mxGeometry")
            if e:
                for k in ("source", "target"):
                    t = cell.get(k)
                    if t is not None and t not in ids:
                        errs.append(f"หน้า {di}: เส้น '{cid}' {k} '{t}' ไม่มีอยู่จริง")
            st = style_dict(cell.get("style"))
            if (v or e) and "html" not in st:
                warns.append(f"หน้า {di}: '{cid}' ไม่มี html=1")
            shape = st.get("shape") or next((k for k in NON_RECT if k in st), None)
            if v and shape in NON_RECT and "perimeter" not in st:
                warns.append(f"หน้า {di}: '{cid}' รูป {shape} ควรมี perimeter={NON_RECT[shape]}")
            val = cell.get("value") or ""
            if "\\n" in val:
                warns.append(f"หน้า {di}: '{cid}' มี \\n ตรง ๆ ใช้ &#xa; หรือ <br> แทน")
    return errs, warns


if __name__ == "__main__":
    bad = False
    for f in sys.argv[1:]:
        errs, warns = check(f)
        print(f"== {f}: {'ผ่าน' if not errs else 'ไม่ผ่าน'}")
        for m in errs:
            print("  ERROR", m)
        for m in warns:
            print("  WARN ", m)
        bad = bad or bool(errs)
    sys.exit(1 if bad else 0)
