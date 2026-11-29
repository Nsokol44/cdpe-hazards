#!/usr/bin/env python3
"""Step 43 - Build the TAC title page DOCX from
tac/Sokol_CDPEHazards_TAC_TP.md.

Springer asks for the article's statements on a separate title page
(Funding, Competing Interests, Ethics approval, Consent, Data
Availability, Author Contributions), so the TAC package carries this
file beside the identified manuscript. Layout mirrors the manuscript
title block: centered title, author, affiliation, and corresponding
author line, then the Declarations as headed paragraphs. Times New
Roman, all text black, metadata creator "Nicholas J. Sokol". Fails
on any em dash or semicolon in the source.
"""
import re
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, RGBColor

PKG = Path(__file__).resolve().parents[3]
REV = PKG / "tac" / "revision-2026-11"
SRC = REV / "Sokol_CDPEHazards_TAC_TP_rev.md"
OUT = REV / "package" / "Sokol_CDPEHazards_TAC_TP.docx"


def main() -> int:
    raw = SRC.read_text(encoding="utf-8")
    assert "—" not in raw, "em dash present"
    assert ";" not in raw, "semicolon present"
    lines = raw.splitlines()
    meta, i = {}, 0
    if lines[0].strip() == "---":
        i = 1
        while lines[i].strip() != "---":
            m = re.match(r'(\w+):\s*"(.*)"', lines[i].strip())
            if m:
                meta[m.group(1)] = m.group(2)
            i += 1
        i += 1

    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    for style_name, size in (("Heading 1", 14), ("Heading 2", 13)):
        st = doc.styles[style_name]
        st.font.name = "Times New Roman"
        st.font.size = Pt(size)
        st.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(meta["title"]); r.bold = True; r.font.size = Pt(16)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(meta["author"]); r.bold = True
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(meta["affiliation"])
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run(f"Corresponding author: {meta['author']}, "
              f"{meta['affiliation']}. E-mail: {meta['email']}. "
              f"ORCID: {meta['orcid']}.")

    buf = []

    def flush():
        nonlocal buf
        if buf:
            text = " ".join(s.strip() for s in buf).strip()
            if text:
                doc.add_paragraph(text)
            buf = []

    for line in lines[i:]:
        s = line.strip()
        if s.startswith("## "):
            flush()
            doc.add_heading(s[3:], level=2)
        elif s.startswith("# "):
            flush()
            doc.add_heading(s[2:], level=1)
        elif s == "":
            flush()
        else:
            buf.append(line)
    flush()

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
    cp.title = meta["title"]
    cp.comments = ""
    doc.save(OUT)
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
