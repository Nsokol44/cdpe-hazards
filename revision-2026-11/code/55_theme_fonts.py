#!/usr/bin/env python3
"""Revision step 55 - Full font-name normalization for the package
DOCXs, matching the submitted TAC package's state: every typeface
attribute in the theme set to Times New Roman, every w:rFonts slot
in every XML part set to Times New Roman (via the AAS fontfix
_fix_rfonts), and word/fontTable.xml pruned to the Times New Roman
entry only. Text content is never touched. Run AFTER fontfix.py."""
import shutil
import sys
import zipfile
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path.home() / "workspace" / "papers-finish" /
                       "cdpe-dynamics-aas" / "aas-submission"))
from fontfix import _fix_rfonts, FONT  # noqa: E402

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def fix_part(name: str, data: bytes) -> bytes:
    if not name.endswith(".xml"):
        return data
    try:
        root = etree.fromstring(data)
    except etree.XMLSyntaxError:
        return data
    changed = False
    if root.iter(W + "rFonts") is not None:
        if _fix_rfonts(root):
            changed = True
    for el in root.iter():
        if el.get("typeface") is not None and el.get("typeface") != FONT:
            el.set("typeface", FONT)
            changed = True
    if name == "word/fontTable.xml":
        for font_el in list(root.iter(W + "font")):
            if font_el.get(W + "name") != FONT:
                font_el.getparent().remove(font_el)
                changed = True
    if not changed:
        return data
    return etree.tostring(root, xml_declaration=True,
                          encoding="UTF-8", standalone=True)


def normalize(path: Path) -> None:
    tmp = path.with_suffix(".theme.tmp.docx")
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(
            tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            zout.writestr(item, fix_part(item.filename,
                                         zin.read(item.filename)))
    shutil.move(tmp, path)
    print("theme/fontTable normalized:", path)


if __name__ == "__main__":
    pkg = Path(__file__).resolve().parent.parent / "package"
    for f in sorted(pkg.glob("*.docx")):
        normalize(f)
