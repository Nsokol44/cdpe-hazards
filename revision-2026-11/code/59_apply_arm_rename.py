#!/usr/bin/env python3
"""Revision step 59 - Nick-directed rename 2026-11-29: remove all
"Arm A / Arm B / arm" trial language; use plain names throughout.

  Arm A -> the definition envelope (noun) / definition-envelope (modifier)
  Arm B -> the reanalysis test (noun) / reanalysis-test (modifier)
  lagged arm / same-month arm -> the lagged timing / the same-month timing
  bare "Arm" table headers -> "Catalog and timing"
  title page "the hazards arm" -> "the hazards analysis",
  "both sensitivity arms" -> "both sensitivity tests"

Every edit is an exact-match replacement asserted to occur the expected
number of times; any miss aborts before that file is written. No edit
changes a data number: numeric multisets (excluding citation keys) are
asserted identical before and after for every file, and citation keys
are asserted unchanged. After all edits, no standalone "arm"/"arms"
token (any case) remains in any of the four sources or the bib.
"""
import re
import shutil
from collections import Counter
from pathlib import Path

REV = Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d+(?:\.\d+)?")
ARM = re.compile(r"\barms?\b", re.I)
LOG = []

PRE = REV / "neon-pass" / "pre-arm-rename"
PRE.mkdir(parents=True, exist_ok=True)
FILES = ("Sokol_CDPEHazards_TAC_Manuscript_rev.md",
         "Sokol_CDPEHazards_TAC_SI_rev.md",
         "Sokol_CDPEHazards_TAC_ResponseLetter.md",
         "Sokol_CDPEHazards_TAC_TP_rev.md")
for f in FILES:
    shutil.copy2(REV / f, PRE / f)
print("pre-rename copies saved to", PRE)


def nums_no_citekeys(text):
    t = re.sub(r"\[@[^\]]+\]", "", text)
    t = re.sub(r"@\w+", "", t)
    return Counter(NUM.findall(t))


def apply(text, old, new, tag, expect=1):
    n = text.count(old)
    assert n == expect, f"{tag}: expected {expect} occurrence(s), found {n}"
    LOG.append(f"{tag} x{n}")
    return text.replace(old, new)


def process(fname, edits):
    path = REV / fname
    text = path.read_text(encoding="utf-8")
    nums_before = nums_no_citekeys(text)
    keys_before = Counter(re.findall(r"@(\w+)", text))
    for old, new, tag, *rest in edits:
        text = apply(text, old, new, tag, rest[0] if rest else 1)
    assert nums_no_citekeys(text) == nums_before, (
        f"{fname}: numeric multiset changed: "
        f"added {nums_no_citekeys(text) - nums_before} "
        f"removed {nums_before - nums_no_citekeys(text)}")
    assert Counter(re.findall(r"@(\w+)", text)) == keys_before, (
        f"{fname}: citation keys changed")
    assert not ARM.search(text), (
        f"{fname}: 'arm' token remains: "
        f"{[m.group(0) for m in ARM.finditer(text)][:5]}")
    path.write_text(text, encoding="utf-8")
    print(f"wrote {fname}")


# ---------------------------------------------------------- manuscript
MS = [
    # Arm A (21)
    ("The SPI-1 sets of the definition envelope (Arm A, Section 2.4)",
     "The SPI-1 sets of the definition envelope (Section 2.4)",
     "MS-A01"),
    ("the Arm A SPEI fields", "the definition-envelope SPEI fields",
     "MS-A02"),
    ("The Arm A inputs", "The definition-envelope inputs", "MS-A03"),
    ("| Arm A envelope | Ported detector |",
     "| Definition envelope | Ported detector |", "MS-A04"),
    ("| SPI-1 sets in Arm A |",
     "| SPI-1 sets in the definition envelope |", "MS-A05"),
    ("Arm A, the first sensitivity analysis, is the definition envelope. "
     "It takes",
     "The definition envelope, the first sensitivity test, takes",
     "MS-A06"),
    ("The earlier Arm A port returned 46 months",
     "The earlier definition-envelope port returned 46 months", "MS-A07"),
    ("the 46 Arm A months", "the 46 definition-envelope months", "MS-A08"),
    ("14 months appear only in Arm A",
     "14 months appear only in the definition envelope", "MS-A09"),
    ("the Arm A definition envelope", "the definition envelope", "MS-A10"),
    ("the 23 included Arm A envelope configurations",
     "the 23 included definition-envelope configurations", "MS-A11"),
    ("the Arm A baseline configuration",
     "the definition-envelope baseline configuration", "MS-A12"),
    ("the Arm A catalog (46 months, SPEIbase v2.10)",
     "the definition-envelope catalog (46 months, SPEIbase v2.10)",
     "MS-A13"),
    ("Arm A catalog (46 months), Storm Events segment counts",
     "Definition-envelope catalog (46 months), Storm Events segment counts",
     "MS-A14", 2),
    ("Across the 23 included Arm A configurations",
     "Across the 23 included definition-envelope configurations", "MS-A15"),
    ("shares of 0.854 in Arm A and 0.786 in Arm B",
     "shares of 0.854 in the definition envelope and 0.786 in the "
     "reanalysis test", "MS-A16"),
    ("in Arm A, faceted by index",
     "in the definition envelope, faceted by index", "MS-A17"),
    ("for Arm A (36 scenarios) and for Arm B with the corrected "
     "tie-break (720 scenarios)",
     "for the definition envelope (36 scenarios) and for the reanalysis "
     "test with the corrected tie-break (720 scenarios)", "MS-A18"),
    ("matches Arm A.", "matches the definition envelope.", "MS-A19"),
    ("the Arm A port (S1)", "the definition-envelope port (S1)", "MS-A20"),
    ("| Arm | Hazard | Ratio (95 percent interval) | NB IRR (95 percent "
     "interval) |",
     "| Catalog and timing | Hazard | Ratio (95 percent interval) | NB IRR "
     "(95 percent interval) |", "MS-A21"),
    # Arm B (11; two already covered inside MS-A16/MS-A18)
    ("| Arm B (supplement) |", "| Reanalysis test (supplement) |",
     "MS-B01"),
    ("Arm B, the second sensitivity analysis, reported in full in the "
     "Supplementary Information, refits",
     "The reanalysis test, the second sensitivity test, reported in full "
     "in the Supplementary Information, refits", "MS-B02"),
    ("the corrected Arm B results", "the corrected reanalysis-test results",
     "MS-B03"),
    ("Arm B changes materially once its detector artifact",
     "The reanalysis test changes materially once its detector artifact",
     "MS-B04"),
    ("in Arm B collapses from 0.345 before the fix to 0.0003 after it",
     "in the reanalysis test collapses from 0.345 before the fix to "
     "0.0003 after it", "MS-B05"),
    ("The distribution sensitivity in the original Arm B was therefore "
     "substantially a tie-breaking artifact",
     "The distribution sensitivity in the original reanalysis test was "
     "therefore substantially a tie-breaking artifact", "MS-B06"),
    ("the corrected Arm B, where a detector tie-breaking rule",
     "the corrected reanalysis test, where a detector tie-breaking rule",
     "MS-B07"),
    ("Arm B ends in 2014", "The reanalysis test ends in 2014", "MS-B08"),
    ("the corrected Arm B detector",
     "the corrected reanalysis-test detector", "MS-B09"),
    # lagged arm (11)
    ("It adds a lagged arm, a companion analysis that repeats the "
     "estimation with the exposure shifted one month",
     "It adds a lagged timing that repeats the estimation with the "
     "exposure shifted one month", "MS-L01"),
    ("the lagged arm, robustness displays, pole-relative strata, the "
     "envelope, and detectability",
     "the lagged timing, robustness displays, pole-relative strata, the "
     "envelope, and detectability", "MS-L02"),
    ("The lagged arm is a companion analysis that repeats both estimators "
     "with the exposure shifted one month:",
     "The lagged timing repeats both estimators with the exposure shifted "
     "one month:", "MS-L03"),
    ("The reason for the lagged arm is circularity",
     "The reason for the lagged timing is circularity", "MS-L04"),
    ("The lagged arm cannot be reverse-caused in that way",
     "The lagged timing cannot be reverse-caused in that way", "MS-L05"),
    ("## 3.3 The lagged arm", "## 3.3 The lagged timing", "MS-L06"),
    ("the lagged arm moves the convective estimates toward one",
     "the lagged timing moves the convective estimates toward one",
     "MS-L07"),
    ("including the lagged arm", "including the lagged timing", "MS-L08"),
    ("The lagged arm repeats the estimation with the outcome month "
     "following the index month",
     "The lagged timing repeats the estimation with the outcome month "
     "following the index month", "MS-L09"),
    ("the lagged arm guides how it should be read",
     "the lagged timing guides how it should be read", "MS-L10"),
    ("The lagged arm returns convective estimates of 1.00 and 0.96",
     "The lagged timing returns convective estimates of 1.00 and 0.96",
     "MS-L11"),
]
process("Sokol_CDPEHazards_TAC_Manuscript_rev.md", MS)

# ---------------------------------------------------------- supplement
SI = [
    # Arm A (13)
    ("## S1. The aligned catalog and the Arm A port",
     "## S1. The aligned catalog and the definition-envelope port",
     "SI-A01"),
    ("The Arm A port of the same detector",
     "The definition-envelope port of the same detector", "SI-A02"),
    ("the 46 Arm A months", "the 46 definition-envelope months", "SI-A03"),
    ("The 14 months only in Arm A (v2.10) are:",
     "The 14 months only in the definition envelope (v2.10) are:",
     "SI-A04"),
    ("the Arm A SPEI-3 and SPEI-6 counts",
     "the definition-envelope SPEI-3 and SPEI-6 counts", "SI-A05"),
    ("the Arm A SPI-1 sets", "the definition-envelope SPI-1 sets",
     "SI-A06"),
    ("a member of the Arm A envelope family",
     "a member of the definition-envelope family", "SI-A07"),
    ("In Arm A, where the tie problem does not arise",
     "In the definition envelope, where the tie problem does not arise",
     "SI-A08"),
    ("Of the 23 included Arm A envelope configurations",
     "Of the 23 included definition-envelope configurations", "SI-A09"),
    ("(Arm A baselines)", "(definition-envelope baselines)", "SI-A10", 2),
    ("Aligned v2.11 against Arm A v2.10 (SPEI-1)",
     "Aligned v2.11 against definition-envelope v2.10 (SPEI-1)", "SI-A11"),
    ("The aligned and Arm A SPEI-1 catalogs overlap far above chance",
     "The aligned and definition-envelope SPEI-1 catalogs overlap far "
     "above chance", "SI-A12"),
    ("| Arm | Hazard |", "| Catalog and timing | Hazard |", "SI-A13", 3),
    # Arm B (5)
    ("## S2. Corrected Arm B: the tie-break fix",
     "## S2. Corrected reanalysis test: the tie-break fix", "SI-B01"),
    ("The original Arm B detector selected",
     "The original reanalysis-test detector selected", "SI-B02"),
    ("contributes essentially nothing in Arm B",
     "contributes essentially nothing in the reanalysis test", "SI-B03"),
    ("The distribution sensitivity of the original Arm B was "
     "substantially a tie-breaking artifact",
     "The distribution sensitivity of the original reanalysis test was "
     "substantially a tie-breaking artifact", "SI-B04"),
    ("(Arm B masked baselines)", "(reanalysis-test masked baselines)",
     "SI-B05"),
]
process("Sokol_CDPEHazards_TAC_SI_rev.md", SI)

# ---------------------------------------------------------- response letter
LETTER = [
    ("the Arm A catalog (46 months, SPEIbase v2.10)",
     "the definition-envelope catalog (46 months, SPEIbase v2.10)",
     "RL-A01"),
    ("The same-month estimates on Arm A are",
     "The same-month estimates on the definition envelope are", "RL-A02"),
    ("The lagged arm is less stable across catalogs than the same-month "
     "arm",
     "The lagged timing is less stable across catalogs than the "
     "same-month timing", "RL-L01"),
]
process("Sokol_CDPEHazards_TAC_ResponseLetter.md", LETTER)

# ---------------------------------------------------------- title page
TP = [
    ("the hazards arm", "the hazards analysis", "TP-01"),
    ("both sensitivity arms", "both sensitivity tests", "TP-02"),
]
process("Sokol_CDPEHazards_TAC_TP_rev.md", TP)

# ---------------------------------------------------------- final sweep
for name in FILES + ("Sokol_CDPEHazards_TAC_References_rev.bib",):
    t = (REV / name).read_text(encoding="utf-8")
    assert not ARM.search(t), f"{name}: 'arm' token remains"
print("zero 'arm'/'arms' tokens in all five revision sources")
print("edits applied:", "; ".join(LOG))
