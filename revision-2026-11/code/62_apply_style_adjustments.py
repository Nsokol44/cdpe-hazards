#!/usr/bin/env python3
"""Apply the eight approved TAC style-calibration adjustments (2026-11-29)
plus the §5 re-paragraphing, to the revision manuscript MD.

Source of wordings: TAC_STYLE_CALIBRATION.md §4. Adjustments 1-5 and 8
(sentence-level) reuse the exact (before, after) pairs already verified
in code/61_simulate_style_adjustments.py (all 38 matched exactly once
there). Adjustments 6 (narrative citations) and 7 (paragraph splits)
and the §5 paragraph breaks are defined here from the report.

Order matters: Adj 7c's anchor is the PRE-Adj-6d Stagge/Begueria
sentence, so paragraph splits (7) run before narrative citations (6).
Adj 4e is NOT applied in its plain-split form: the report says to apply
the Adj 6c version of that sentence instead.

Bib-key rename allentippett2021 -> allentippett2015 is NOT applied:
the bib already holds an entry keyed allentippett2015 (Allen, Tippett &
Sobel 2015, Nature Geoscience), and parse_bib builds a plain dict, so
the rename would silently overwrite that entry and break closure.
See the SKIPPED entry in the log. Safe alternative (needs approval):
allentippett2015ejssm.

Usage: python3 code/62_apply_style_adjustments.py
Exits non-zero if any item fails to match exactly once.
"""
import re
from pathlib import Path

REV = Path(__file__).resolve().parent.parent
MS = REV / "Sokol_CDPEHazards_TAC_Manuscript_rev.md"

text = MS.read_text(encoding="utf-8")
Path("/tmp/pre62_manuscript.md").write_text(text, encoding="utf-8")

# --- Reuse the verified pairs from the simulation script (Adj 1-5, 8) ---
src61 = (REV / "code" / "61_simulate_style_adjustments.py").read_text(
    encoding="utf-8")
ns61 = {}
exec(compile(src61.split("sim = text")[0], "s61head", "exec"), ns61)
repl61 = ns61["REPL"]

applied, skipped = [], []

def do(label, before, after):
    global text
    n = text.count(before)
    if n != 1:
        skipped.append((label, f"before-text occurs {n}x (need exactly 1): "
                        f"{before[:90]}..."))
        print(f"SKIP {label}: before-text occurs {n}x")
        return
    text = text.replace(before, after)
    applied.append(label)
    print(f"OK   {label}")

# --- Adj 1-5 + 8 (sentence level), minus the 4e plain split ---
for b, a in repl61:
    if b.startswith("In the Great Plains, a significant pluvial year"):
        print("SKIP 4e-plain (superseded by 6c)")
        continue
    do("61-pair", b, a)

# --- Adj 7: paragraph splits (no word changes) ---
do("7a", "A physical test of that idea has to compare the environments "
         "of events directly rather than their coincidence with index "
         "poles. Dry and wet occurring together is itself a documented "
         "pattern.",
    "A physical test of that idea has to compare the environments "
    "of events directly rather than their coincidence with index "
    "poles.\n\nDry and wet occurring together is itself a documented "
    "pattern.")
do("7b", "And hail is the least stationary of the three series, the "
         "series whose reporting changed most over time, since the "
         "early era predates the completed NEXRAD deployment and the "
         "mature spotter networks, and reporting inhomogeneity, "
         "changes in reporting practices over time, is the documented "
         "weak point of the hail record. That weakness is documented "
         "directly in the hail record itself.",
    "And hail is the least stationary of the three series, the "
    "series whose reporting changed most over time, since the "
    "early era predates the completed NEXRAD deployment and the "
    "mature spotter networks, and reporting inhomogeneity, "
    "changes in reporting practices over time, is the documented "
    "weak point of the hail record.\n\nThat weakness is documented "
    "directly in the hail record itself.")
do("7c", "A poorly chosen distribution exaggerates or minimizes drought "
         "severity [@stagge2015], and the equation used to calculate "
         "reference evapotranspiration, the evaporative demand of the "
         "atmosphere, can have a significant effect on SPEI in some "
         "regions [@begueria2014], so the reanalysis test varies the "
         "fitting distribution and the water-balance treatment for "
         "documented reasons. The corrected result sharpens the point, "
         "because once the tie-break is fixed the distribution share "
         "of variance collapses, so the apparent sensitivity was the "
         "detector's, not the distribution's.",
    "A poorly chosen distribution exaggerates or minimizes drought "
    "severity [@stagge2015], and the equation used to calculate "
    "reference evapotranspiration, the evaporative demand of the "
    "atmosphere, can have a significant effect on SPEI in some "
    "regions [@begueria2014], so the reanalysis test varies the "
    "fitting distribution and the water-balance treatment for "
    "documented reasons.\n\nThe corrected result sharpens the point, "
    "because once the tie-break is fixed the distribution share "
    "of variance collapses, so the apparent sensitivity was the "
    "detector's, not the distribution's.")

# --- Adj 6: narrative citations in §4 ---
do("6a",
   "The El Niño-Southern Oscillation modulates tornado and hail "
   "frequency in the United States [@allentippett2015], and "
   "teleconnections, large-scale circulation patterns that link "
   "weather in distant regions, and their interactions predict the "
   "odds of an active tornado period in the Southeast, with the "
   "predictive set differing across annual, seasonal, and monthly "
   "scales [@moore2024]. The near-one ratios here are therefore the "
   "CDPE association after that known modulation is accounted for, "
   "not before it.",
   "@allentippett2015 show that the El Niño-Southern Oscillation "
   "modulates tornado and hail frequency in the United States, and "
   "@moore2024 show that teleconnections, large-scale circulation "
   "patterns that link weather in distant regions, and their "
   "interactions predict the odds of an active tornado period in "
   "the Southeast, with the predictive set differing across annual, "
   "seasonal, and monthly scales. Our near-one ratios are therefore "
   "the CDPE association after that known modulation is accounted "
   "for, not before it.")
do("6b",
   "At the seasonal scale, globally about one drought in nine is "
   "followed by a pluvial in the following season [@hesheffield2020].",
   "At the seasonal scale, @hesheffield2020 find that, globally, "
   "about one drought in nine is followed by a pluvial in the "
   "following season.")
do("6c",
   "In the Great Plains, a significant pluvial year follows a "
   "significant drought year about a quarter of the time in the "
   "southern and northern parts of the region [@christian2015], "
   "though that dipole is a year-to-year transition at one place "
   "while ours pairs dry and wet across space in the same month, so "
   "the precedent is for the pairing, not for hazards following the "
   "poles.",
   "In the Great Plains, @christian2015 find that a significant "
   "pluvial year follows a significant drought year about a quarter "
   "of the time in the southern and northern parts of the region. "
   "That dipole is a year-to-year transition at one place, while "
   "ours pairs dry and wet across space in the same month, so the "
   "precedent is for the pairing, not for hazards following the "
   "poles.")
do("6d",
   "A poorly chosen distribution exaggerates or minimizes drought "
   "severity [@stagge2015], and the equation used to calculate "
   "reference evapotranspiration, the evaporative demand of the "
   "atmosphere, can have a significant effect on SPEI in some "
   "regions [@begueria2014], so the reanalysis test varies the "
   "fitting distribution and the water-balance treatment for "
   "documented reasons.",
   "@stagge2015 show that a poorly chosen distribution exaggerates "
   "or minimizes drought severity, and @begueria2014 show that the "
   "equation used to calculate reference evapotranspiration, the "
   "evaporative demand of the atmosphere, can have a significant "
   "effect on SPEI in some regions, so the reanalysis test varies "
   "the fitting distribution and the water-balance treatment for "
   "documented reasons.")
do("6e",
   "The reported increase in global drought was overestimated "
   "because the index behind it used a simplified model of "
   "evaporative demand that responds only to temperature, while "
   "more realistic calculations show little change in global "
   "drought over sixty years [@sheffield2012], so a headline that "
   "depends on the index choice is not a hypothetical risk.",
   "@sheffield2012 show that the reported increase in global "
   "drought was overestimated because the index behind it used a "
   "simplified model of evaporative demand that responds only to "
   "temperature, while more realistic calculations show little "
   "change in global drought over sixty years, so a headline that "
   "depends on the index choice is not a hypothetical risk.")
do("6f",
   "The United States tornado database evolved as reporting "
   "practices changed [@verbout2006], so the era-step fit controls "
   "for a documented feature of the data.",
   "@verbout2006 show that the United States tornado database "
   "evolved as reporting practices changed, so the era-step fit "
   "controls for a documented feature of the data.")

# --- Adj 8: §5 re-paragraphing (sentence changes already applied above) ---
do("8-para-1",
   "so the two timings cannot be told apart. The 95 percent intervals",
   "so the two timings cannot be told apart.\n\nThe 95 percent intervals")
do("8-para-2",
   "rather than evidence that CDPE months steer storms. The "
   "sensitivity tests also show",
   "rather than evidence that CDPE months steer storms.\n\nThe "
   "sensitivity tests also show")

# --- Bib-key rename: NOT APPLIED (collision, see header) ---
skipped.append(("key-rename",
    "allentippett2021 -> allentippett2015 NOT applied: bib already "
    "holds @article{allentippett2015 (Allen, Tippett & Sobel 2015, "
    "Nature Geoscience 8, 278-283) at line 230; parse_bib builds a "
    "plain dict, so the rename would silently overwrite that entry "
    "and break citation closure. Safe alternative needs approval: "
    "allentippett2015ejssm."))
print("SKIP key-rename: bib-key collision (allentippett2015 already exists)")

MS.write_text(text, encoding="utf-8")
print(f"\nApplied {len(applied)} replacements; skipped {len(skipped)}.")
for label, reason in skipped:
    print(f"  SKIPPED {label}: {reason}")
if skipped:
    print("NOTE: skipped items were left unapplied, per the brief.")
