#!/usr/bin/env python3
"""Revision step 60 - Enrich Discussion (section 4) with literature
connections (2026-11-29).

Adds 10 citation instances across section 4 (9 re-cited existing keys,
1 new reference: moore2024). Also fixes a pre-existing bib error:
allentippett2021 carried year 2021 for a paper published in 2015
(Allen & Tippett, EJSSM 10(3), 1-31; the journal's own citation
reads 2015). Every insertion is an exact-match append after a
verified-once anchor sentence. Added prose contains no digit tokens,
no em dashes, and no semicolons (asserted; citation keys are excluded
from the digit check).
"""
import re
from pathlib import Path

REV = Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d")
LOG = []


def insert_after(text, anchor, new, tag):
    n = text.count(anchor)
    assert n == 1, f"{tag}: anchor expected once, found {n}"
    prose_only = re.sub(r"\[@[^\]]+\]", "", new)
    assert not NUM.search(prose_only), f"{tag}: digit token in added prose"
    assert "\u2014" not in new, f"{tag}: em dash in added text"
    assert ";" not in new, f"{tag}: semicolon in added text"
    LOG.append(tag)
    return text.replace(anchor, anchor + " " + new, 1)


def apply_manuscript(ms):
    S1 = ("That the model carries an Oceanic Ni\u00f1o Index term is a control "
          "for a known effect rather than a precaution. The El Ni\u00f1o-Southern "
          "Oscillation modulates tornado and hail frequency in the United States "
          "[@allentippett2015], and teleconnections, large-scale circulation "
          "patterns that link weather in distant regions, and their interactions "
          "predict the odds of an active tornado period in the Southeast, with "
          "the predictive set differing across annual, seasonal, and monthly "
          "scales [@moore2024]. The near-one ratios here are therefore the CDPE "
          "association after that known modulation is accounted for, not before it.")
    ms = insert_after(
        ms, "We also offer no physical explanation of the estimates.", S1, "D1")

    S2 = ("That weakness is documented directly in the hail record itself. "
          "United States hail reports carry an increasing frequency over time "
          "from causes that are not meteorological, including verification "
          "procedures and a change in the severe-hail size threshold, while hail "
          "days, days with at least one hail report, show no national trend "
          "[@allentippett2021], so an early-era split built on hail reports is "
          "the estimate most exposed to those changes.")
    ms = insert_after(
        ms, "is the documented weak point of the hail record.", S2, "D2")

    S3 = ("The lag itself is a documented phenomenon rather than a formality. "
          "At the seasonal scale, globally about one drought in nine is followed "
          "by a pluvial in the following season [@hesheffield2020]. Asking "
          "whether hazards stay elevated in the month after a CDPE month is "
          "therefore a genuine question, and the answer here is that the two "
          "timings cannot be told apart.")
    ms = insert_after(
        ms, "That difference is a further reason to report both without ranking them.",
        S3, "D3")

    S4 = ("Dry and wet occurring together is itself a documented pattern. In "
          "the Great Plains, a significant pluvial year follows a significant "
          "drought year about a quarter of the time in the southern and northern "
          "parts of the region [@christian2015], though that dipole is a "
          "year-to-year transition at one place while ours pairs dry and wet "
          "across space in the same month, so the precedent is for the pairing, "
          "not for hazards following the poles. In the typology of compound "
          "events, a CDPE month is a spatially compounding event, dry and wet "
          "conditions in connected locations at once [@zscheischler2020], which "
          "makes the pole-relative analysis the natural geographic test, and the "
          "test returns an exploratory verdict because the spatial structure is "
          "in the index and the hazards do not clearly follow it.")
    ms = insert_after(
        ms,
        "A physical test of that idea has to compare the environments of events "
        "directly rather than their coincidence with index poles.",
        S4, "D4")

    S5 = ("That a distribution choice can bias index values is the warning of "
          "the drought-index literature. A poorly chosen distribution exaggerates "
          "or minimizes drought severity [@stagge2015], and the equation used to "
          "calculate reference evapotranspiration, the evaporative demand of the "
          "atmosphere, can have a significant effect on SPEI in some regions "
          "[@begueria2014], so the reanalysis test varies the fitting "
          "distribution and the water-balance treatment for documented reasons. "
          "The corrected result sharpens the point, because once the tie-break is "
          "fixed the distribution share of variance collapses, so the apparent "
          "sensitivity was the detector's, not the distribution's.")
    S6 = ("The stakes are visible at the largest scale. The reported increase in "
          "global drought was overestimated because the index behind it used a "
          "simplified model of evaporative demand that responds only to "
          "temperature, while more realistic calculations show little change in "
          "global drought over sixty years [@sheffield2012], so a headline that "
          "depends on the index choice is not a hypothetical risk.")
    ms = insert_after(
        ms, "produced most of the original distribution sensitivity.",
        S5 + " " + S6, "D5+D6")

    S7 = ("The same non-stationarity is documented for the tornado record "
          "itself. The United States tornado database evolved as reporting "
          "practices changed [@verbout2006], so the era-step fit controls for a "
          "documented feature of the data.")
    ms = insert_after(
        ms, "limits this concern without removing it.", S7, "D7")
    return ms


# ---------------------------------------------------------- manuscript
ms_path = REV / "Sokol_CDPEHazards_TAC_Manuscript_rev.md"
ms = ms_path.read_text(encoding="utf-8")
sec4_now = ms.split("# 4. Discussion")[1].split("# 5. Conclusions")[0]
if len(re.findall(r"\[@[^\]]+\]", sec4_now)) == 10:
    print("manuscript inserts already present; skipping to bib edits")
else:
    ms = apply_manuscript(ms)
    ms_path.write_text(ms, encoding="utf-8")
    print("wrote Sokol_CDPEHazards_TAC_Manuscript_rev.md")

# ---------------------------------------------------------- references
bib_path = REV / "Sokol_CDPEHazards_TAC_References_rev.bib"
bib = bib_path.read_text(encoding="utf-8")

old_entry = ("@article{allentippett2021,\n"
             "  author = {Allen, John T. and Tippett, Michael K.},\n"
             "  title = {The Characteristics of United States Hail Reports: 1955\u20132014},\n"
             "  journal = {E-Journal of Severe Storms Meteorology},\n"
             "  year = {2021},")
new_entry = ("@article{allentippett2021,\n"
             "  author = {Allen, John T. and Tippett, Michael K.},\n"
             "  title = {The Characteristics of United States Hail Reports: 1955\u20132014},\n"
             "  journal = {E-Journal of Severe Storms Meteorology},\n"
             "  year = {2015},")
n = bib.count(old_entry)
assert n == 1, f"bib year fix: entry found {n} times"
bib = bib.replace(old_entry, new_entry, 1)
LOG.append("BIB-YEAR-FIX allentippett2021 2021->2015")

moore = ("@article{moore2024,\n"
         "  author = {Moore, Todd W. and DeBoer, Tiffany A. and Fricker, Tyler},\n"
         "  title = {Multi-timescale exploration of teleconnection/tornado activity relationships in the Southeastern United States},\n"
         "  journal = {Theoretical and Applied Climatology},\n"
         "  year = {2024},\n"
         "  volume = {155},\n"
         "  pages = {5577--5592},\n"
         "  doi = {10.1007/s00704-024-04960-4}\n"
         "}\n\n")
assert bib.count("@misc{ncei_storm_events,") == 1, "moore insert anchor not unique"
assert "moore2024" not in bib, "moore2024 already in bib"
bib = bib.replace("@misc{ncei_storm_events,", moore + "@misc{ncei_storm_events,", 1)
LOG.append("BIB-ADD moore2024")
bib_path.write_text(bib, encoding="utf-8")
print("wrote Sokol_CDPEHazards_TAC_References_rev.bib")

# ---------------------------------------------------------- checks
ms = ms_path.read_text(encoding="utf-8")
sec4 = ms.split("# 4. Discussion")[1].split("# 5. Conclusions")[0]
groups = re.findall(r"\[@[^\]]+\]", sec4)
print(f"section 4 citation groups: {len(groups)}")
for g in groups:
    print("  ", g)
assert len(groups) == 10, f"expected 10 citation groups in section 4, got {len(groups)}"
bib = bib_path.read_text(encoding="utf-8")
assert "moore2024" in bib, "moore2024 missing from bib"
print("edits applied:", "; ".join(LOG))
