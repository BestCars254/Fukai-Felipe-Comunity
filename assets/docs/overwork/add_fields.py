"""Add clickable checkboxes + a count text field to ../UNIAO-overwork-check.pdf using boxes.json."""
import json
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DictionaryObject, FloatObject, NameObject, NumberObject,
                           StreamObject, TextStringObject, BooleanObject)

HERE = Path(__file__).parent
PDF = HERE.parent / "UNIAO-overwork-check.pdf"
K = 72 / 96  # css px -> pt

r = PdfReader(str(PDF)); w = PdfWriter(); w.append(r)
info = json.loads((HERE / "boxes.json").read_text())
fields = ArrayObject()


def stream(wr, content, bbox):
    s = StreamObject()
    s._data = content.encode()
    s.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
              NameObject("/BBox"): ArrayObject([FloatObject(v) for v in bbox])})
    return wr._add_object(s)


for pg in info:
    page = w.pages[pg["page"]]
    H = float(page.mediabox.height)
    annots = page.get("/Annots") or ArrayObject()
    for b in pg["boxes"]:
        x0, y1 = b["x"] * K, H - b["y"] * K
        x1, y0 = x0 + b["w"] * K, y1 - b["h"] * K
        wd, ht = x1 - x0, y1 - y0
        d = DictionaryObject({
            NameObject("/Type"): NameObject("/Annot"), NameObject("/Subtype"): NameObject("/Widget"),
            NameObject("/Rect"): ArrayObject([FloatObject(v) for v in (x0, y0, x1, y1)]),
            NameObject("/F"): NumberObject(4), NameObject("/T"): TextStringObject(b["id"]),
            NameObject("/P"): page.indirect_reference,
        })
        if b["id"] == "count":
            d.update({NameObject("/FT"): NameObject("/Tx"), NameObject("/V"): TextStringObject(""),
                      NameObject("/DA"): TextStringObject("/Helv 18 Tf 0 g"), NameObject("/Q"): NumberObject(1),
                      NameObject("/MaxLen"): NumberObject(2)})
        else:
            # red check mark drawn inside the printed square
            m = min(wd, ht)
            on = (f"q 0.612 0.188 0.18 RG {m*0.13:.2f} w 1 J 1 j "
                  f"{wd*0.2:.2f} {ht*0.52:.2f} m {wd*0.42:.2f} {ht*0.27:.2f} l {wd*0.82:.2f} {ht*0.78:.2f} l S Q")
            d.update({NameObject("/FT"): NameObject("/Btn"), NameObject("/V"): NameObject("/Off"),
                      NameObject("/AS"): NameObject("/Off"),
                      NameObject("/MK"): DictionaryObject({NameObject("/CA"): TextStringObject("4")}),
                      NameObject("/DA"): TextStringObject("/ZaDb 0 Tf 0.612 0.188 0.18 rg"),
                      NameObject("/AP"): DictionaryObject({NameObject("/N"): DictionaryObject({
                          NameObject("/Yes"): stream(w, on, (0, 0, wd, ht)),
                          NameObject("/Off"): stream(w, "", (0, 0, wd, ht))})})})
        ref = w._add_object(d)
        annots.append(ref); fields.append(ref)
    page[NameObject("/Annots")] = annots

helv = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                         NameObject("/BaseFont"): NameObject("/Helvetica"), NameObject("/Encoding"): NameObject("/WinAnsiEncoding")})
zadb = DictionaryObject({NameObject("/Type"): NameObject("/Font"), NameObject("/Subtype"): NameObject("/Type1"),
                         NameObject("/BaseFont"): NameObject("/ZapfDingbats")})
w._root_object[NameObject("/AcroForm")] = DictionaryObject({
    NameObject("/Fields"): fields, NameObject("/NeedAppearances"): BooleanObject(False),
    NameObject("/DA"): TextStringObject("/Helv 0 Tf 0 g"),
    NameObject("/DR"): DictionaryObject({NameObject("/Font"): DictionaryObject({
        NameObject("/Helv"): w._add_object(helv), NameObject("/ZaDb"): w._add_object(zadb)})}),
})
w.add_metadata({"/Title": "オーバーワークサイン・セルフチェック｜UNIÃO"})
with open(PDF, "wb") as f:
    w.write(f)
print("fields:", len(fields))
