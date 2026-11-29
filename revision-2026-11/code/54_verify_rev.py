#!/usr/bin/env python3
"""Revision step 54 - Verify the TAC revision package.

Gates:
1. Citation closure both directions (revised MD + revised bib).
2. DOCX text gates on all four package files: zero em dashes, zero
   semicolons outside citation parentheses and DOI/URL tokens, no
   "inconclusive", abstract 150-250 words counted from the DOCX.
3. Numeric diff, submitted vs revised MD (manuscript and SI): every
   ADDED numeric token must appear in the Phase 1/2 evidence files
   (results CSVs, PHASE1_REPORT.md) or the reviewer comments or a
   small structural allowlist. Every REMOVED token must be in the
   documented removal allowlist.
4. Font audit on all four DOCXs: Times New Roman only at every
   cascade level, all colors 000000, no Gungsuh, creator
   "Nicholas J. Sokol", dc:description empty.
5. "bound" audit: every remaining occurrence printed for the report.
6. MD5s of the package files.
"""
import hashlib
import re
import zipfile
from collections import Counter
from pathlib import Path

from docx import Document

REV = Path(__file__).resolve().parent.parent
TAC = REV.parent
PKG = REV / "package"
RES = REV / "results"

# ---------------------------------------------------------- closure
ns = {"__file__": str(Path(__file__).resolve().parent /
                      "50_build_rev_manuscript.py"),
      "__name__": "b50head"}
src50 = (Path(__file__).resolve().parent /
         "50_build_rev_manuscript.py").read_text()
head = src50[:src50.index("def _set_cell_border")]
exec(compile(head, "b50head", "exec"), ns)
bib = ns["parse_bib"]((REV / "Sokol_CDPEHazards_TAC_References_rev.bib")
                      .read_text(encoding="utf-8"))
raw = (REV / "Sokol_CDPEHazards_TAC_Manuscript_rev.md").read_text(
    encoding="utf-8")
cited = set()
for group in re.findall(r"\[@([^\]]+)\]", raw):
    cited.update(k.strip().lstrip("@") for k in group.split(";"))
cited.update(re.findall(r"(?<![\w@])@(\w+)", raw))
cited.update(ns["prose_companion_keys"](raw, bib))
missing = cited - set(bib)
uncited = set(bib) - cited
print(f"closure: cited={len(cited)} bib={len(bib)} "
      f"missing={sorted(missing)} uncited={sorted(uncited)}")
assert not missing and not uncited

# ---------------------------------------------------------- docx text
def docx_text(path):
    d = Document(path)
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                parts.append(c.text)
    return "\n".join(parts), d

FILES = ("Sokol_CDPEHazards_TAC_Manuscript.docx",
         "Sokol_CDPEHazards_TAC_SI.docx",
         "Sokol_CDPEHazards_TAC_TP.docx",
         "Sokol_CDPEHazards_TAC_ResponseLetter.docx")
for name in FILES:
    txt, _ = docx_text(PKG / name)
    stripped = re.sub(r"10\.\d{4,9}/\S+", "", txt)
    stripped = re.sub(r"https?://\S+", "", stripped)
    noparen = re.sub(r"\([^)]*\)", "", stripped)
    print(f"{name}: em dash x{txt.count(chr(8212))}, semicolons "
          f"outside parens/DOIs x{noparen.count(';')}, "
          f"'inconclusive' x{len(re.findall('inconclusive', txt, re.I))}")
    assert chr(8212) not in txt
    assert ";" not in noparen
    assert "inconclusive" not in txt.lower()

ms_txt, ms_doc = docx_text(PKG / FILES[0])
paras = [p.text for p in ms_doc.paragraphs]
abs_i = next(i for i, t in enumerate(paras) if t.strip() == "Abstract")
n_abs = len(paras[abs_i + 1].split())
print("abstract words in docx:", n_abs)
assert 150 <= n_abs <= 250
ref_i = next(i for i, t in enumerate(paras) if t.strip() == "References")
print("reference entries rendered:",
      len([t for t in paras[ref_i + 1:] if t.strip()]))
for probe in ("Thom HCS (1963)", "Elsner JB, Widen HM (2014)",
              "10.1175/MWR-D-13-00014.1",
              "2.3.CO;2"):
    print(f"probe {probe!r}: x{ms_txt.count(probe)}")
    assert probe in ms_txt
rl_txt, _ = docx_text(PKG / FILES[3])
assert "Dear Dr. Flocas" in rl_txt
print("response letter addressee OK")

# ---------------------------------------------------------- numeric diff
NUM = re.compile(r"\d+(?:\.\d+)?")
def nums_of(text):
    return Counter(NUM.findall(text))

evidence = ""
for f in sorted(RES.glob("*.csv")) + [RES / "PHASE1_REPORT.md"]:
    evidence += f.read_text(encoding="utf-8", errors="ignore")
evidence += (REV / "REVIEWER1_COMMENTS.txt").read_text(
    encoding="utf-8")
ev_tokens = set(NUM.findall(evidence))
STRUCTURAL = {"3", "4", "7", "9", "12", "13", "1963", "2014",
              "2.3", "91", "142", "730", "736", "259", "267",
              "10.1175", "1.00", "20", "60", "36",
              # 2026-11-29 Discussion literature pass: year of the newly
              # added Moore et al. (2024) reference, rendered in the
              # in-text citation; a citation year, not a data number.
              "2024"}
ALLOWED_ADD = ev_tokens | STRUCTURAL
ALLOWED_REMOVE = {
    # old month-paired interval tokens (Section 3.3, Discussion)
    "0.22", "0.37", "0.16", "0.46", "0.85", "0.47",
    # MDES tokens removed from abstract, 3.7, Discussion, Conclusions
    "1.67", "1.74", "1.87", "80",
    # Table 3 -> Table 4 renumber, seven -> nine limitations
    "3", "7",
    # abstract/discussion/conclusions rewrites (counts, years in
    # removed power and paired sentences)
    "52", "1.00", "0.96", "1.14", "0.09", "0.15",
}

def numdiff(old_path, new_path, label):
    a = nums_of(old_path.read_text(encoding="utf-8"))
    b = nums_of(new_path.read_text(encoding="utf-8"))
    added = {k: v for k, v in (b - a).items()}
    removed = {k: v for k, v in (a - b).items()}
    print(f"{label} added tokens: {dict(sorted(added.items()))}")
    print(f"{label} removed tokens: {dict(sorted(removed.items()))}")
    bad_add = set(added) - ALLOWED_ADD
    bad_rem = set(removed) - ALLOWED_REMOVE - ev_tokens
    print(f"{label} untraced additions: {sorted(bad_add)}; "
          f"undocumented removals: {sorted(bad_rem)}")
    assert not bad_add, f"{label}: untraced additions {bad_add}"
    assert not bad_rem, f"{label}: undocumented removals {bad_rem}"

numdiff(TAC / "Sokol_CDPEHazards_TAC_Manuscript.md",
        REV / "Sokol_CDPEHazards_TAC_Manuscript_rev.md", "MS")
numdiff(TAC / "Sokol_CDPEHazards_TAC_SI.md",
        REV / "Sokol_CDPEHazards_TAC_SI_rev.md", "SI")

# ---------------------------------------------------------- bound audit
for name in ("Sokol_CDPEHazards_TAC_Manuscript_rev.md",
             "Sokol_CDPEHazards_TAC_SI_rev.md"):
    text = (REV / name).read_text(encoding="utf-8")
    hits = [m.group(0) for m in re.finditer(
        r"[^\n.]*\bbound\w*[^\n.]*", text)]
    print(f"{name}: 'bound' contexts x{len(hits)}")
    for h in hits:
        print("   ...", h.strip()[:130])

# ---------------------------------------------------------- font audit
def audit(path):
    z = zipfile.ZipFile(path)
    fonts = set()
    gungsuh = 0
    for part in z.namelist():
        if part.endswith(".xml"):
            x = z.read(part).decode("utf-8", "ignore")
            gungsuh += x.count("Gungsuh")
            for block in re.findall(r"<w:rFonts [^>]*/>", x):
                fonts.update(re.findall(
                    r'w:(?:ascii|hAnsi|eastAsia|cs)="([^"]+)"', block))
            fonts.update(re.findall(r'typeface="([^"]+)"', x))
    x = z.read("word/document.xml").decode("utf-8", "ignore")
    colors = set(re.findall(r'<w:color w:val="([^"]+)"', x))
    core = z.read("docProps/core.xml").decode("utf-8", "ignore")
    desc = re.findall(r"<dc:description>([^<]*)</dc:description>",
                      core)
    d = Document(path)
    md5 = hashlib.md5(path.read_bytes()).hexdigest()
    print(f"{path.name}: fonts={sorted(f for f in fonts if f)} "
          f"colors={sorted(colors)} gungsuh={gungsuh} "
          f"creator={d.core_properties.author!r} desc={desc} "
          f"md5={md5}")
    assert fonts <= {"Times New Roman", ""}
    assert colors <= {"000000"}
    assert gungsuh == 0
    assert d.core_properties.author == "Nicholas J. Sokol"
    assert all(v == "" for v in desc)

for name in FILES:
    audit(PKG / name)
print("ALL CHECKS PASSED")
