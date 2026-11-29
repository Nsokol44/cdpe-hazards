#!/usr/bin/env python3
"""Revision step 58 - Nick-directed fixes 2026-11-29: remove the AAS
companion paper entirely; remove the "**Lagged design.**" run-in label;
split the Section 2.3 mega-paragraph into three topical paragraphs.

Every edit is an exact-match replacement asserted to occur the expected
number of times; any miss aborts before that file is written. No edit
changes a data number: the manuscript numeric multiset is asserted
identical before and after, and the only citation-key change is the
removal of sokol2026aas. The SI is not touched.
"""
import re
import shutil
from collections import Counter
from pathlib import Path

REV = Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d+(?:\.\d+)?")
LOG = []

PRE = REV / "neon-pass" / "pre-aas-removal"
PRE.mkdir(parents=True, exist_ok=True)
for f in ("Sokol_CDPEHazards_TAC_Manuscript_rev.md",
          "Sokol_CDPEHazards_TAC_SI_rev.md",
          "Sokol_CDPEHazards_TAC_References_rev.bib"):
    shutil.copy2(REV / f, PRE / f)
print("pre-fix copies saved to", PRE)


def apply(text, old, new, tag, expect=1):
    n = text.count(old)
    assert n == expect, f"{tag}: expected {expect} occurrence(s), found {n}"
    LOG.append(f"{tag} x{n}")
    return text.replace(old, new)


def nums_no_citekeys(text):
    """Numeric tokens outside citation keys (keys embed year digits,
    e.g. sokol2026aas, which legitimately leave with the citation)."""
    t = re.sub(r"\[@[^\]]+\]", "", text)
    t = re.sub(r"@\w+", "", t)
    return Counter(NUM.findall(t))


# ---------------------------------------------------------- manuscript
ms_path = REV / "Sokol_CDPEHazards_TAC_Manuscript_rev.md"
ms = ms_path.read_text(encoding="utf-8")
ms_before = ms
nums_before = nums_no_citekeys(ms)
keys_before = Counter(re.findall(r"@(\w+)", ms))

# (a) Section 1: drop the AAS sentence, rework the division-of-labor
# sentence into the two-study relationship, add the plain
# no-physical-interpretation sentence.
ms = apply(
    ms,
    "The division of labor across the companion papers is deliberate. "
    "This paper establishes the frequency evidence over the CONUS record "
    "and reports it with its intervals and its detectability limits "
    "attached. The physical and synoptic interpretation of the catalog, "
    "the severe-storm environments and circulation structures that "
    "accompany and follow these months, is treated in the companion "
    "paper [@sokol2026aas], and we import none of its results.",
    "The division of labor between the two studies is deliberate: the "
    "catalog study defines and validates the catalog, and this paper "
    "tests whether hazards occur differently in its months. This paper "
    "establishes the frequency evidence over the CONUS record and "
    "reports it with its intervals and its detectability limits "
    "attached. This paper does not attempt a physical or synoptic "
    "interpretation of the catalog, the severe-storm environments and "
    "circulation structures that accompany and follow these months.",
    "A1 (Section 1 AAS removal)")

# (b) Section 4: delete the companion-paper task sentence.
ms = apply(
    ms,
    " Their physical and synoptic interpretation, the explanation in "
    "terms of weather patterns and storm environments, is the companion "
    "paper's task [@sokol2026aas], pursued there from the environments "
    "of the events rather than from their counts.",
    "",
    "A2 (Section 4 companion-task removal)")

# (c) Section 4: shorten the physical-test sentence.
ms = apply(
    ms,
    "A physical test of that idea has to compare the environments of "
    "events directly rather than their coincidence with index poles, "
    "which is the agenda of a companion physical-dynamics analysis "
    "(Sokol, under review, Advances in Atmospheric Sciences).",
    "A physical test of that idea has to compare the environments of "
    "events directly rather than their coincidence with index poles.",
    "A3 (Section 4 physical-test shortening)")

# Task 2: remove the "**Lagged design.**" run-in label.
ms = apply(ms, "**Lagged design.** The lagged arm is",
           "The lagged arm is", "L1 (lagged label removal)")

# Task 2: split the Section 2.3 mega-paragraph into three paragraphs,
# changing no words.
ms = apply(
    ms,
    "carries its own bootstrap interval. The pole-relative analysis "
    "classifies",
    "carries its own bootstrap interval.\n\nThe pole-relative analysis "
    "classifies",
    "P1 (split 1: robustness / pole-relative)")
ms = apply(
    ms,
    "report counts on the 1-degree report grid. Detectability is "
    "summarized",
    "report counts on the 1-degree report grid.\n\nDetectability is "
    "summarized",
    "P2 (split 2: pole-relative / detectability)")

# Assertions: no data number changed; only sokol2026aas left the keys.
assert nums_no_citekeys(ms) == nums_before, (
    "numeric multiset changed: "
    f"added {nums_no_citekeys(ms) - nums_before} "
    f"removed {nums_before - nums_no_citekeys(ms)}")
keys_after = Counter(re.findall(r"@(\w+)", ms))
assert keys_before - keys_after == Counter({"sokol2026aas": 2}), (
    f"citation-key change unexpected: {keys_before - keys_after}")
assert keys_after - keys_before == Counter(), (
    f"citation keys added: {keys_after - keys_before}")
assert "sokol2026aas" not in ms
assert "Advances in Atmospheric Sciences" not in ms
assert "AAS" not in ms
assert "Lagged design" not in ms
assert "companion paper" not in ms, "a 'companion paper' phrase remains"
ms_path.write_text(ms, encoding="utf-8")
print("wrote Sokol_CDPEHazards_TAC_Manuscript_rev.md")

# ---------------------------------------------------------- references
bib_path = REV / "Sokol_CDPEHazards_TAC_References_rev.bib"
bib = bib_path.read_text(encoding="utf-8")
bib = apply(
    bib,
    "% --- Added 2026-11-05: the AAS companion, cited in prose in "
    "Section 4\n"
    "% as \"(Sokol, under review, Advances in Atmospheric Sciences)\" "
    "at the\n"
    "% author's direction. No journal field, so the entry renders in "
    "the\n"
    "% in-pipeline form with the submitted-to note. ---\n"
    "@misc{sokol2026aas,\n"
    "  author = {Sokol, Nicholas J.},\n"
    "  title = {Do severe storm environments differ after concurrent "
    "drought-pluvial months? A matched ERA5 comparison, 1979–2023},\n"
    "  year = {2026},\n"
    "  note = {Manuscript submitted to Advances in Atmospheric "
    "Sciences}\n"
    "}\n",
    "",
    "B1 (bib entry removal)")
assert "sokol2026aas" not in bib
assert "Advances in Atmospheric Sciences" not in bib
assert bib.count("@") == 39, f"bib entries now {bib.count('@')}, expected 39"
bib_path.write_text(bib, encoding="utf-8")
print("wrote Sokol_CDPEHazards_TAC_References_rev.bib")

# ---------------------------------------------------------- final sweep
for name in ("Sokol_CDPEHazards_TAC_Manuscript_rev.md",
             "Sokol_CDPEHazards_TAC_SI_rev.md",
             "Sokol_CDPEHazards_TAC_ResponseLetter.md",
             "Sokol_CDPEHazards_TAC_TP_rev.md",
             "Sokol_CDPEHazards_TAC_References_rev.bib"):
    t = (REV / name).read_text(encoding="utf-8")
    for probe in ("sokol2026aas", "Advances in Atmospheric Sciences"):
        assert probe not in t, f"{probe} remains in {name}"
print("zero AAS references in all five revision sources")
print("edits applied:", "; ".join(LOG))
