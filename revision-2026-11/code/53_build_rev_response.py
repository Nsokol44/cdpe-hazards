#!/usr/bin/env python3
"""Revision step 53 - Build the TAC response-letter DOCX from
Sokol_CDPEHazards_TAC_ResponseLetter.md. Modeled on step 41 (cover
letter): Times New Roman, all text black, metadata creator
"Nicholas J. Sokol". Blocks starting with "## " render as bold
heading paragraphs and blocks starting with "> " as italic
paragraphs. Fails on any em dash or semicolon in the source."""
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor

REV = Path(__file__).resolve().parent.parent
SRC = REV / "Sokol_CDPEHazards_TAC_ResponseLetter.md"
OUT = REV / "package" / "Sokol_CDPEHazards_TAC_ResponseLetter.docx"


def main() -> int:
    raw = SRC.read_text(encoding="utf-8")
    assert "—" not in raw, "em dash present"
    assert ";" not in raw, "semicolon present"
    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    for block in raw.split("\n\n"):
        text = " ".join(block.split())
        if not text:
            continue
        bold = text.startswith("## ")
        italic = text.startswith("> ")
        if bold or italic:
            text = text[3:]
        par = doc.add_paragraph()
        run = par.add_run(text)
        run.bold = bold
        run.italic = italic
    for par in doc.paragraphs:
        for run in par.runs:
            run.font.name = "Times New Roman"
            run.font.color.rgb = RGBColor(0, 0, 0)
    for style in doc.styles:
        try:
            style.font.name = "Times New Roman"
            style.font.color.rgb = RGBColor(0, 0, 0)
        except Exception:  # noqa: BLE001
            pass
    cp = doc.core_properties
    cp.author = "Nicholas J. Sokol"
    cp.last_modified_by = "Nicholas J. Sokol"
    cp.title = ("Response to reviewers: CDPE hazards manuscript, "
                "Theoretical and Applied Climatology")
    cp.comments = ""
    doc.save(OUT)
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
