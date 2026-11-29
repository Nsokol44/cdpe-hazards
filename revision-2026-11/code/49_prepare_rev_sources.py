#!/usr/bin/env python3
"""Phase 3, step 49 - Prepare the revised TAC sources for the major
revision (SNAPP a62866c2-ebe1-479c-8185-ffe4cfb506b0).

Copies the submitted TAC sources from ../tac/ into this revision
folder and applies an exact edit ledger answering Reviewer 1's
Points 1-7 and the smaller point, plus the editor's general
instructions. Every edit is asserted to match exactly once (or, for
span edits, to have unique start and end markers). No number is
changed unless the edit tag says so, and every added or changed
number traces to ../results/ (Phase 1 and 2 outputs).

Outputs (in tac/revision-2026-11/):
  Sokol_CDPEHazards_TAC_Manuscript_rev.md
  Sokol_CDPEHazards_TAC_SI_rev.md
  Sokol_CDPEHazards_TAC_TP_rev.md
  Sokol_CDPEHazards_TAC_References_rev.bib
"""
from pathlib import Path

REV = Path(__file__).resolve().parents[1]
TAC = REV.parent

LOG = []


def apply_exact(text, old, new, tag):
    n = text.count(old)
    assert n == 1, f"{tag}: expected 1 occurrence, found {n}"
    LOG.append(tag)
    return text.replace(old, new)


def apply_span(text, start, end, new, tag):
    i = text.index(start)
    j = text.index(end, i) + len(end)
    assert text.count(start) == 1, tag
    LOG.append(tag)
    return text[:i] + new + text[j:]


# ---------------------------------------------------------------- bib
bib = (TAC / "Sokol_CDPEHazards_TAC_References.bib").read_text(
    encoding="utf-8")
bib_add = """
% --- Added 2026-11-29 for the TAC major revision, Reviewer 1
% Points 1 and 2. Both journal articles existence-verified against
% Crossref on 2026-11-29 (see ../results/CITATION_VERIFICATION.md).
% The SPC entry is the dataset of the Phase 2 distinct-tornado
% build (provenance in ../results/phase2_provenance.json). ---

@article{thom1963,
  author = {Thom, H. C. S.},
  title = {Tornado probabilities},
  journal = {Monthly Weather Review}, year = {1963}, volume = {91}, number = {10}, pages = {730--736},
  doi = {10.1175/1520-0493(1963)091<0730:TP>2.3.CO;2}
}
@article{elsnerwiden2014,
  author = {Elsner, James B. and Widen, Holly M.},
  title = {Predicting spring tornado activity in the central Great Plains by 1 March},
  journal = {Monthly Weather Review}, year = {2014}, volume = {142}, number = {1}, pages = {259--267},
  doi = {10.1175/MWR-D-13-00014.1}
}
@misc{spc_tornadoes,
  author = {{NOAA/NWS Storm Prediction Center}},
  title = {Severe Weather Database, tornado records (one row per tornado)},
  year = {2026},
  howpublished = {NOAA/NWS Storm Prediction Center, severe weather database files},
  note = {Tornado file (actual tornadoes, 1950 to 2025), retrieved 29 November 2026 from https://www.spc.noaa.gov/wcm/}
}
"""
bib = bib.rstrip("\n") + "\n" + bib_add
LOG.append("BIB: add thom1963, elsnerwiden2014, spc_tornadoes")

# ---------------------------------------------------------- manuscript
ms = (TAC / "Sokol_CDPEHazards_TAC_Manuscript.md").read_text(
    encoding="utf-8")

ABSTRACT_NEW = (
    "This paper reports the first national-scale test of whether "
    "concurrent drought-pluvial event (CDPE) months change the "
    "occurrence of severe weather, using a validated compound-event "
    "definition. The headline catalog is the companion national "
    "study's catalog, built with its frozen detector on SPEIbase "
    "v2.11: 52 CDPE months from the 1-month standardized precipitation "
    "evapotranspiration index (SPEI-1) over January 1980 to December "
    "2023, with a 15-month US-anchored subset whose poles both fall "
    "inside the contiguous United States. A negative binomial count "
    "model with calendar month effects, a year term, and an Oceanic "
    "Ni\u00f1o Index covariate is primary. Same-month incidence rate "
    "ratios are 1.09 (0.79 to 1.49) for tornadoes, 1.12 (0.89 to 1.41) "
    "for severe hail, and 0.91 (0.60 to 1.37) for heat-wave days. The "
    "following-month tornado ratio, the persistence estimate, is 1.00 "
    "(0.79 to 1.25), and the following-month estimates are 0.96 for "
    "severe hail and 1.14 for heat-wave days. Paired differences "
    "between the arms include zero for all three hazards. Refitting "
    "the primary model to distinct tornadoes from the Storm "
    "Prediction Center, one row per tornado, rather than to Storm "
    "Events county segments, gives a same-month tornado ratio of 1.14 "
    "(0.85 to 1.53). Tornado reports concentrate near the wet pole "
    "within CDPE months. In the following month the near-wet estimate "
    "was smaller and its interval included one, and the pattern is "
    "exploratory. The tornado interval runs from a 21 percent "
    "decrease to a 49 percent increase, so it does not separate an "
    "association of important size from none. Smaller effects remain "
    "possible.")
ms = apply_span(
    ms,
    "This paper reports the first national-scale test of whether "
    "concurrent drought-pluvial event (CDPE) months change the "
    "occurrence of severe weather",
    "For reference, the design had 80 percent power to detect rate "
    "ratios of 1.67, 1.74 and 1.87.",
    ABSTRACT_NEW,
    "MS-01 abstract rewritten (Point 3: intervals plain, power out, "
    "bound language out; Point 7 phrasing; Point 1 distinct result in)")

ms = apply_exact(
    ms,
    "This paper establishes the frequency evidence over the CONUS "
    "record and states that evidence as a bound, with its "
    "detectability limits attached.",
    "This paper establishes the frequency evidence over the CONUS "
    "record and reports it with its intervals and its detectability "
    "limits attached.",
    "MS-02 Introduction: bound description removed (Point 3)")

ms = apply_exact(
    ms,
    "And we report the estimates as a bound, beside their definition "
    "envelope, their pole geography, and their detectability limits, "
    "so that the strength of the evidence is part of the result.",
    "And we report the estimates with their intervals, beside their "
    "definition envelope, their pole geography, and their "
    "detectability limits, so that the strength of the evidence is "
    "part of the result.",
    "MS-03 Introduction contributions: bound description removed "
    "(Point 3)")

ms = apply_exact(
    ms,
    "The primary tornado metric is the monthly count of tornado "
    "reports. Pre-specified secondary metrics restrict the count to "
    "tornadoes rated F/EF1 or stronger and F/EF2 or stronger.",
    "The primary tornado metric is the monthly count of tornado "
    "reports. A Storm Events record is a county segment of a tornado "
    "rather than the tornado itself: NOAA segments a tornado record "
    "at county and state lines, so a long-track tornado contributes "
    "several records to a monthly total, and the records are counted "
    "here as they appear in the details files, with no joining of "
    "segments into distinct tornadoes. The primary tornado metric is "
    "therefore a count of tornado segments. So that the practical "
    "importance of segment counting can be judged from the estimates "
    "rather than asserted, Section 3.2 also fits the primary model "
    "to a monthly count of distinct tornadoes built from the Storm "
    "Prediction Center severe weather database, whose tornado file "
    "carries one row per tornado track [@spc_tornadoes]. "
    "Pre-specified secondary metrics restrict the count to tornadoes "
    "rated F/EF1 or stronger and F/EF2 or stronger.",
    "MS-04 Section 2.2: segments counted, not joined, stated "
    "plainly (Point 1)")

ms = apply_exact(
    ms,
    "The exponentiated CDPE coefficient is an incidence rate ratio "
    "(IRR).",
    "The exponentiated CDPE coefficient is an incidence rate ratio "
    "(IRR). The negative binomial is the established distribution "
    "for tornado counts: @thom1963 documented a negative binomial "
    "distribution for annual tornado counts in Iowa, and "
    "@elsnerwiden2014 used negative binomial regression to relate "
    "seasonal tornado counts in the central Great Plains to climate "
    "predictors.",
    "MS-05 Section 2.3: Thom (1963) and Elsner and Widen (2014) "
    "context added (Point 2)")

ms = apply_exact(
    ms,
    "We fitted Poisson models first, and the Pearson dispersion "
    "ranged from 44.9 to 2048 across hazards and arms, which rules "
    "the Poisson variance out and makes the NB model primary in "
    "every cell. Poisson estimates are reported in the archived "
    "results for comparison.",
    "We fitted Poisson models first, and the Pearson dispersion "
    "ranged from 44.9 to 2048 across hazards and arms, which rules "
    "the Poisson variance out and makes the NB model primary in "
    "every cell. The dispersion statistics speak to the variance "
    "assumption only, so the Supplementary Information (S12) reports "
    "the Poisson and negative binomial CDPE estimates side by side "
    "under the same year-clustered inference, and the archived "
    "results carry both families as well.",
    "MS-06 Section 2.3: Poisson vs NB pointer to S12 (smaller point)")

ms = apply_exact(
    ms,
    "The arms are also compared directly, by a month-paired "
    "bootstrap that resamples outcome months, refits both count "
    "models on each resample with the negative binomial dispersion "
    "held at its full-frame estimate for the hazard and arm, and "
    "takes the difference in log incidence rate ratio per replicate "
    "(B = 2000).",
    "The arms are also compared directly, by a paired bootstrap "
    "that resamples whole years, so that every outcome month of a "
    "sampled year enters together and each month keeps its own "
    "exposure and outcome. The bootstrap refits both count models "
    "on each resample with the negative binomial dispersion held at "
    "its full-frame estimate for the hazard and arm, and takes the "
    "difference in log incidence rate ratio per replicate "
    "(B = 2000). Year blocks are resampled because the primary "
    "intervals are clustered by year, and resampling individual "
    "months would break the temporal structure that clustering "
    "protects.",
    "MS-07 Section 2.3: paired comparison now year-block (Point 7)")

# ------------------------------------------- Section 3.2 additions
TABLE3 = """**Table 3.** Primary negative binomial incidence rate ratios under the revision robustness fits. Each row refits the primary specification of Section 2.3 with one change from the headline fit, which is the first row. The outcome window is 1980 to 2023 for the same-month rows and February 1980 to December 2023 for the following-month rows. The distinct-tornado rows use the Storm Prediction Center count of Section 2.2, and the era-step rows add an indicator for years from 1996 onward. Cells marked n/a are fits the check does not call for, because the check concerns the tornado count basis or a tornado outcome subset.

| Specification | Timing | Tornadoes | Hail (at least 1.00 in) | Heat-wave days |
|---|---|---|---|---|
| Aligned catalog (52 months), Storm Events segment counts | Same-month | 1.09 (0.79 to 1.49) | 1.12 (0.89 to 1.41) | 0.91 (0.60 to 1.37) |
| Aligned catalog (52 months), Storm Events segment counts | Following month | 1.00 (0.79 to 1.25) | 0.96 (0.79 to 1.17) | 1.14 (0.66 to 1.96) |
| Arm A catalog (46 months), Storm Events segment counts | Same-month | 0.96 (0.77 to 1.19) | 1.25 (0.92 to 1.68) | 0.96 (0.68 to 1.35) |
| Arm A catalog (46 months), Storm Events segment counts | Following month | 1.20 (0.98 to 1.46) | 1.16 (0.95 to 1.42) | 0.95 (0.52 to 1.72) |
| Aligned catalog (52 months), SPC distinct tornadoes | Same-month | 1.14 (0.85 to 1.53) | n/a | n/a |
| Aligned catalog (52 months), SPC distinct tornadoes | Following month | 0.98 (0.79 to 1.22) | n/a | n/a |
| Aligned catalog (52 months), era-step model | Same-month | 1.09 (0.81 to 1.46) | 1.16 (0.91 to 1.49) | 0.89 (0.59 to 1.35) |
| Aligned catalog (52 months), tornadoes rated F/EF1 or stronger | Same-month | 1.12 (0.81 to 1.54) | n/a | n/a |
| Aligned catalog (52 months), tornadoes rated F/EF2 or stronger | Same-month | 1.03 (0.71 to 1.50) | n/a | n/a |"""

S32_NEW = (
    "The tornado counts above are Storm Events segments "
    "(Section 2.2). Over the same domain and window, the Storm "
    "Prediction Center file holds 49,991 distinct tornadoes against "
    "54,607 segment records, so segmentation raises the counted "
    "total by 9.2 percent. Refitting the primary model to the "
    "monthly distinct-tornado count gives a same-month rate ratio "
    "of 1.14 (0.85 to 1.53) and a following-month ratio of 0.98 "
    "(0.79 to 1.22), against 1.09 (0.79 to 1.49) and 1.00 (0.79 to "
    "1.25) for the segment count (Table 3). The distinct-tornado "
    "estimate is slightly the larger of the two, with a similar "
    "interval, and the following-month estimates agree closely, so "
    "segment counting does not drive the headline result in either "
    "direction."
    "\n\n"
    "The headline catalog is one of two releases of the same "
    "product, and the releases classify 34 months differently "
    "(Section 3.1). Table 3 therefore also fits the primary "
    "negative binomial specification to the Arm A catalog "
    "(46 months, SPEIbase v2.10), holding the outcome series, the "
    "sample period, and the controls fixed. The same-month "
    "estimates on that catalog are 0.96 (0.77 to 1.19) for "
    "tornadoes, 1.25 (0.92 to 1.68) for severe hail, and 0.96 "
    "(0.68 to 1.35) for heat-wave days. Every same-month interval "
    "includes 1 on both catalogs, and the two catalogs give "
    "overlapping intervals for all three hazards. The point "
    "estimates are not identical across releases: the tornado "
    "estimate moves from 1.09 to 0.96, and the hail estimate moves "
    "the other way, from 1.12 to 1.25. The adjusted estimates are "
    "therefore compatible across releases rather than invariant to "
    "them, and the lagged arm is less stable across catalogs than "
    "the same-month arm, with lagged tornado estimates of 1.00 "
    "and 1.20."
    "\n\n"
    "Two further fits test the reporting record in the headline "
    "model itself. Adding a reporting-era step at 1996, the start "
    "of the 1996 to 1998 hail-reporting step and the boundary of "
    "the split-era display, leaves the CDPE estimates nearly "
    "unchanged, at 1.09 (0.81 to 1.46) for tornadoes, 1.16 (0.91 "
    "to 1.49) for severe hail, and 0.89 (0.59 to 1.35) for "
    "heat-wave days. The step itself is large where the paper "
    "identifies reporting change, at 1.76 (1.31 to 2.36) for hail, "
    "but it does not move the CDPE coefficient at any consequential "
    "size. The prespecified secondary tornado outcomes give "
    "same-month rate ratios of 1.12 (0.81 to 1.54) for tornadoes "
    "rated F/EF1 or stronger and 1.03 (0.71 to 1.50) for tornadoes "
    "rated F/EF2 or stronger, beside 1.09 for all reports, with "
    "the wider intervals their smaller counts imply. The "
    "Supplementary Information (S13) reports the step terms and "
    "the following-month secondary estimates in full."
    "\n\n" + TABLE3)

ms = apply_exact(
    ms,
    "Intervals are whole-year bootstrap intervals for the "
    "stratified ratio estimator.",
    "Intervals are whole-year bootstrap intervals for the "
    "stratified ratio estimator."
    "\n\n" + S32_NEW,
    "MS-08 Section 3.2: distinct-tornado refit (Point 1), "
    "both-catalog primary fits (Point 4), era step and secondary "
    "outcomes (Point 5), new Table 3")

ms = apply_exact(
    ms,
    "The paired comparison of the two arms, a month-paired "
    "bootstrap that refits both count models on the same resampled "
    "outcome months, gives differences in log incidence rate ratio "
    "of 0.09 (-0.22 to 0.37) for tornadoes, 0.15 (-0.16 to 0.46) "
    "for severe hail, and -0.22 (-0.85 to 0.47) for heat-wave days "
    "on the aligned catalog.",
    "The paired comparison of the two arms, a paired bootstrap "
    "that resamples whole years and refits both count models on "
    "the same resampled years, gives differences in log incidence "
    "rate ratio of 0.09 (-0.25 to 0.35) for tornadoes, 0.15 "
    "(-0.13 to 0.43) for severe hail, and -0.22 (-0.65 to 0.32) "
    "for heat-wave days on the aligned catalog.",
    "MS-09 Section 3.3: year-block paired intervals replace "
    "month-paired intervals (Point 7)")

# ------------------------------------------- Section 3.5 and Table 4
ms = apply_exact(
    ms,
    "The one structured pattern in the paper is geographic, and it "
    "is confined to the regime month itself (Table 3).",
    "The one structured pattern in the paper is geographic, and it "
    "is confined to the regime month itself (Table 4).",
    "MS-10 Section 3.5: pole table renumbered to Table 4")

CONTRAST_PARA = (
    "The direct test of the geographic pattern is the wet-to-dry "
    "contrast, the near-wet rate ratio divided by the near-dry "
    "rate ratio, with its interval computed within each bootstrap "
    "replicate so that both poles of a given month stay together. "
    "For tornadoes the contrast is 4.54 (2.17 to 19.44), and for "
    "severe hail it is 1.61 (0.99 to 4.07). The tornado contrast is "
    "not a footprint of the April and May 2011 outbreak months, "
    "which supplied only 3 of the 447 near-wet reports: excluding "
    "those months leaves the contrast at 4.59 (2.18 to 17.50). "
    "The near-wet total is nonetheless concentrated in a minority "
    "of months. Only 20 of the 52 CDPE months supplied any "
    "near-wet tornado reports, September 2004 alone supplied 162 "
    "of the 447 (36 percent), and the three largest months "
    "supplied 266 (60 percent), so the contrast rests on few "
    "months and is dominated by one of them. The full month list "
    "is in the Supplementary Information (S7). A further caution "
    "attaches to the near-dry stratum: when the detection domain "
    "was extended north, only five or six of the 20 northern-edge "
    "dry poles stayed in the same grid cell (Supplementary "
    "Information S11), so a month can remain in the catalog while "
    "the reports classified as near dry change.")

ms = apply_exact(
    ms,
    "The strata are small shares of the whole: the near-dry and "
    "near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month "
    "tornado reports and 2.2 percent and 4.1 percent of CDPE-month "
    "severe-hail reports, so the pole-relative estimates describe a "
    "small part of each hazard total and carry the wide intervals "
    "the counts imply.",
    "The strata are small shares of the whole: the near-dry and "
    "near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month "
    "tornado reports and 2.2 percent and 4.1 percent of CDPE-month "
    "severe-hail reports, so the pole-relative estimates describe a "
    "small part of each hazard total and carry the wide intervals "
    "the counts imply."
    "\n\n" + CONTRAST_PARA,
    "MS-11 Section 3.5: wet-to-dry contrast, month concentration, "
    "S11 caution in main text (Point 6)")

ms = apply_exact(
    ms,
    "**Table 3.** Pole-relative rate ratios by timing.",
    "**Table 4.** Pole-relative rate ratios by timing.",
    "MS-12 Table caption renumbered to Table 4")

# ------------------------------------------------ Section 3.7, 4, 5
ms = apply_exact(
    ms,
    "The bound on the same-month conclusion comes from the fitted "
    "model: the 95 percent intervals of the primary negative "
    "binomial model exclude rate ratios above 1.49 for tornadoes, "
    "1.41 for severe hail and 1.37 for heat-wave days, and below "
    "0.79, 0.89 and 0.60. Smaller effects remain possible. For "
    "reference, the design had 80 percent power to detect rate "
    "ratios of 1.67, 1.74 and 1.87. The full MDES table is in the "
    "Supplementary Information.",
    "What the fitted model excludes is read from its intervals: "
    "the 95 percent intervals of the primary negative binomial "
    "model exclude rate ratios above 1.49 for tornadoes, 1.41 for "
    "severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 "
    "and 0.60. Smaller effects remain possible. The full MDES "
    "table is in the Supplementary Information.",
    "MS-13 Section 3.7: bound sentence rewritten, duplicated power "
    "sentence removed (Point 3)")

ms = apply_exact(
    ms,
    "The frequency result is a bound, and the intervals of the "
    "primary model are what set it. The 95 percent intervals of "
    "the primary negative binomial model exclude rate ratios above "
    "1.49 for tornadoes, 1.41 for severe hail and 1.37 for "
    "heat-wave days, and below 0.79, 0.89 and 0.60. Smaller "
    "effects remain possible. For reference, the design had 80 "
    "percent power to detect rate ratios of 1.67, 1.74 and 1.87. "
    "A stronger design, meaning a longer record, a larger catalog, "
    "or a sharper estimand, would be needed to separate an "
    "association below those bounds from one, and this paper does "
    "not claim a null. We also assign the bounds no physical "
    "cause.",
    "The frequency result is stated by the intervals of the "
    "primary model. The 95 percent intervals of the primary "
    "negative binomial model exclude rate ratios above 1.49 for "
    "tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, "
    "and below 0.79, 0.89 and 0.60. Smaller effects remain "
    "possible, and the tornado interval runs from a 21 percent "
    "decrease to a 49 percent increase, either of which would "
    "matter climatologically. A stronger design, meaning a longer "
    "record, a larger catalog, or a sharper estimand, would be "
    "needed to separate an association below those limits from "
    "one, and this paper does not claim a null. We also offer no "
    "physical explanation of the estimates.",
    "MS-14 Discussion: bound framing rewritten plainly, power "
    "sentence removed (Point 3)")

ms = apply_exact(
    ms,
    "but the paired differences are small against their intervals: "
    "the month-paired bootstrap of Section 3.3 gives differences "
    "in log incidence rate ratio of 0.09 (-0.22 to 0.37), 0.15 "
    "(-0.16 to 0.46), and -0.22 (-0.85 to 0.47), all including "
    "zero.",
    "but the paired differences are small against their intervals: "
    "the year-block paired bootstrap of Section 3.3 gives "
    "differences in log incidence rate ratio of 0.09 (-0.25 to "
    "0.35), 0.15 (-0.13 to 0.43), and -0.22 (-0.65 to 0.32), all "
    "including zero.",
    "MS-15 Discussion: year-block paired intervals (Point 7)")

ms = apply_exact(
    ms,
    "The strata also hold small shares of each hazard total "
    "(1.4 percent near the dry pole and 6.3 percent near the wet "
    "pole, of CDPE-month tornado reports), so even as description "
    "the pattern covers a small part of the hazard burden.",
    "The strata also hold small shares of each hazard total "
    "(1.4 percent near the dry pole and 6.3 percent near the wet "
    "pole, of CDPE-month tornado reports), so even as description "
    "the pattern covers a small part of the hazard burden. The "
    "near-wet reports also come from few months: 20 of the 52 "
    "months supplied any, and September 2004 supplied 162 of the "
    "447, so the pattern is not a uniform feature of CDPE months.",
    "MS-16 Discussion: pole-result month concentration stated "
    "(Point 6)")

LIMITS_NEW = (
    "Nine limitations qualify the results. First, the SPEI-3 and "
    "SPEI-6 envelope rests on SPEIbase v2.10, because v2.11 files "
    "for those timescales could not be obtained, so no aligned "
    "multi-month catalog exists and the lagged arm is a SPEI-1 arm "
    "only. Second, 41.3 percent of the aligned catalog poles fall "
    "outside the CONUS, which motivates the US-anchored subset, "
    "whose 15 months widen every interval it carries. Third, Storm "
    "Events reporting is non-stationary, and calendar matching and "
    "era displays absorb only part of that inhomogeneity. The "
    "era-step fit of Section 3.2, which leaves the CDPE estimates "
    "nearly unchanged when a reporting-era step is added to the "
    "headline model, limits this concern without removing it. "
    "Fourth, the catalog skews toward the earlier era, with 46.2 "
    "percent of months in 1980 to 1995. Fifth, the tornado counts "
    "are Storm Events segments rather than distinct tornadoes. The "
    "distinct-tornado refit of Section 3.2 gives nearly the same "
    "estimates, so the segment basis does not drive the result, "
    "but every tornado count in this paper is a segment count "
    "unless it is labeled distinct. Sixth, the two SPEIbase "
    "releases classify 34 months differently, and the primary "
    "model returns a tornado estimate of 1.09 on one release and "
    "0.96 on the other. The intervals are compatible, but a "
    "single-catalog version of this study would have reported a "
    "different point estimate. Seventh, the pole-relative strata "
    "hold small shares of each hazard total, so the exploratory "
    "pole-relative pattern rests on small counts, and its near-wet "
    "reports are concentrated in 20 of the 52 months, with one "
    "month supplying 36 percent of them. Eighth, Arm B ends in "
    "2014, because the reanalysis factorial was built on the 1980 "
    "to 2014 window, so its sensitivity results describe that "
    "window only. Ninth, the dry poles that sit along the northern "
    "boundary of the detection domain are boundary-clipped "
    "positions. When the domain is extended 3 to 5 degrees farther "
    "north on the same SPEIbase v2.11 field, the dry pole moves "
    "north in 11 of the 16 to 17 cases in which the month still "
    "qualifies, and never moves south (Supplementary Information), "
    "so in those months the dipole's dry end is anchored in "
    "Canada, beyond the stated domain, and the northern dry-pole "
    "positions in Figure 2 should be read as at-or-beyond-boundary "
    "locations. The qualification of the months themselves is more "
    "robust: 16 to 17 of the 20 affected months remain CDPE "
    "months under the expanded domains. Domain extent joins "
    "threshold and radius as a catalog choice that conditions "
    "built on CDPE months inherit.")
ms = apply_span(
    ms,
    "Seven limitations bound the results.",
    "Domain extent joins threshold and radius as a catalog choice "
    "that conditions built on CDPE months inherit.",
    LIMITS_NEW,
    "MS-17 Limitations rewritten: seven to nine, adding segment "
    "counting, release sensitivity, pole concentration, era-step "
    "evidence on reporting (editor + Points 1, 4, 5, 6)")

ms = apply_exact(
    ms,
    "Conditioning tornadoes, severe hail, and heat waves on the "
    "shared CDPE catalog bounds their association with CDPE "
    "months. Same-month estimates sit near one with intervals that "
    "include effects of substantive size, the lagged arm returns "
    "convective estimates of 1.00 and 0.96 with paired differences "
    "from the same-month estimates that include zero. The 95 "
    "percent intervals of the primary negative binomial model "
    "exclude rate ratios above 1.49 for tornadoes, 1.41 for severe "
    "hail and 1.37 for heat-wave days, and below 0.79, 0.89 and "
    "0.60. Smaller effects remain possible. For reference, the "
    "design had 80 percent power to detect rate ratios of 1.67, "
    "1.74 and 1.87. Two results stand beside that summary. Tornado "
    "reports coincide geographically with the index poles within "
    "CDPE months, concentrated near the wet pole and reduced near "
    "the dry pole, but that pattern does not survive lagging and "
    "is reported as exploratory.",
    "Conditioning tornadoes, severe hail, and heat waves on the "
    "shared CDPE catalog gives same-month estimates near one, with "
    "intervals that include effects of substantive size. The "
    "lagged arm returns convective estimates of 1.00 and 0.96, "
    "with paired differences from the same-month estimates that "
    "include zero. The 95 percent intervals of the primary "
    "negative binomial model exclude rate ratios above 1.49 for "
    "tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, "
    "and below 0.79, 0.89 and 0.60. Smaller effects remain "
    "possible. Two results stand beside that summary. Tornado "
    "reports coincide geographically with the index poles within "
    "CDPE months, concentrated near the wet pole and reduced near "
    "the dry pole, but in the following month the near-wet "
    "estimate was smaller and its interval included one, and the "
    "pattern is reported as exploratory.",
    "MS-18 Conclusions: bound and does-not-survive-lagging "
    "rewritten, power sentence removed (Points 3 and 7)")

ms = apply_exact(
    ms,
    "The author thanks the developers and providers of the "
    "SPEIbase, CRU TS, NARR, ERA5, gridMET, and Storm Events "
    "datasets used in this study.",
    "The author thanks the developers and providers of the "
    "SPEIbase, CRU TS, NARR, ERA5, gridMET, Storm Events, and "
    "Storm Prediction Center datasets used in this study.",
    "MS-19 Acknowledgments: SPC added")

DA_OLD = (
    "Source data are publicly available: SPEIbase from the CSIC "
    "SPEI database, CRU TS from the Climatic Research Unit, NARR "
    "from the NOAA Physical Sciences Laboratory, ERA5 through the "
    "Copernicus Climate Data Store, gridMET from the University of "
    "Idaho, and Storm Events from NOAA NCEI. All analysis code for "
    "this paper, including data acquisition, the hazards arm, and "
    "figure generation, together with the CDPE month sets for both "
    "sensitivity arms, is deposited in a public GitHub repository "
    "(github.com/Nsokol44/cdpe-hazards).")
DA_NEW = (
    "Source data are publicly available: SPEIbase from the CSIC "
    "SPEI database, CRU TS from the Climatic Research Unit, NARR "
    "from the NOAA Physical Sciences Laboratory, ERA5 through the "
    "Copernicus Climate Data Store, gridMET from the University of "
    "Idaho, Storm Events from NOAA NCEI, and the severe weather "
    "database from the NOAA/NWS Storm Prediction Center. All "
    "analysis code for this paper, including data acquisition, the "
    "hazards arm, and figure generation, together with the CDPE "
    "month sets for both sensitivity arms and the revision "
    "analysis code and results, is deposited in a public GitHub "
    "repository (github.com/Nsokol44/cdpe-hazards).")
ms = apply_exact(ms, DA_OLD, DA_NEW,
                 "MS-20 Data Availability: SPC source and revision "
                 "deposit added")

ms = apply_exact(
    ms,
    "The Supplementary Information carries the aligned catalog and "
    "the Arm A port (S1), the corrected Arm B detector, baseline "
    "counts, and variance decomposition (S2), the nClimGrid masked "
    "control (S3), split-era rate ratios (S4), median contrasts "
    "(S5), leave-one-month-out ranges (S6), pole-relative strata "
    "(S7), the seven hail configurations with intervals excluding "
    "1 (S8), catalog agreement and chance baselines (S9), minimum "
    "detectable effect sizes and annual correlations (S10), and "
    "the northern-edge domain-extent test (S11).",
    "The Supplementary Information carries the aligned catalog and "
    "the Arm A port (S1), the corrected Arm B detector, baseline "
    "counts, and variance decomposition (S2), the nClimGrid masked "
    "control (S3), split-era rate ratios (S4), median contrasts "
    "(S5), leave-one-month-out ranges (S6), pole-relative strata "
    "with the wet-to-dry contrasts and the near-wet month "
    "contributions (S7), the seven hail configurations with "
    "intervals excluding 1 (S8), catalog agreement and chance "
    "baselines (S9), minimum detectable effect sizes and annual "
    "correlations (S10), the northern-edge domain-extent test "
    "(S11), the Poisson and negative binomial comparison (S12), "
    "and the revision robustness fits (S13).",
    "MS-21 Supplementary Information listing updated for S7, S12, "
    "S13")

# ------------------------------------------------------------ SI
si = (TAC / "Sokol_CDPEHazards_TAC_SI.md").read_text(encoding="utf-8")

si = apply_exact(
    si,
    "The pole-relative table of the main text (its Table 3) is "
    "repeated here for completeness.",
    "The pole-relative table of the main text (its Table 4) is "
    "repeated here for completeness.",
    "SI-01 S7: main-text table number updated to Table 4")

S7_ADD = """The wet-to-dry contrast divides the near-wet rate ratio by the near-dry rate ratio, with the contrast computed within each bootstrap replicate so that both poles of a given month stay together under resampling.

| Hazard | Variant | Near-wet ratio | Near-dry ratio | Wet-to-dry contrast (95 percent interval) |
|---|---|---|---|---|
| Tornadoes | All 52 months | 2.52 | 0.56 | 4.54 (2.17 to 19.44) |
| Tornadoes | Excluding April and May 2011 | 2.58 | 0.56 | 4.59 (2.18 to 17.50) |
| Hail (at least 1.00 in) | All 52 months | 1.13 | 0.71 | 1.61 (0.99 to 4.07) |
| Hail (at least 1.00 in) | Excluding April and May 2011 | 1.16 | 0.71 | 1.64 (0.99 to 4.17) |

The 447 near-wet tornado reports come from 20 of the 52 CDPE months. April 2011 supplied none of them and May 2011 supplied 3. The months that supplied any near-wet tornado reports are:

| Month | Near-wet tornado reports |
|---|---|
| 2004-09 | 162 |
| 1998-04 | 56 |
| 2004-05 | 48 |
| 2001-04 | 37 |
| 1982-05 | 22 |
| 2007-05 | 21 |
| 2013-06 | 19 |
| 2015-06 | 18 |
| 2004-11 | 12 |
| 2004-04 | 10 |
| 2020-05 | 10 |
| 1992-05 | 9 |
| 1987-12 | 5 |
| 1987-03 | 4 |
| 2021-07 | 3 |
| 2009-09 | 3 |
| 2011-05 | 3 |
| 1991-07 | 2 |
| 1999-08 | 2 |
| 1980-05 | 1 |

September 2004 supplied 162 of the 447 reports (36 percent), and the three largest months supplied 266 (60 percent).

"""
si = apply_exact(
    si,
    "Heat waves have no pole-relative strata, because the "
    "heat-wave field is a gridMET mean over its own land grid "
    "rather than report counts on the 1-degree report grid.",
    S7_ADD +
    "Heat waves have no pole-relative strata, because the "
    "heat-wave field is a gridMET mean over its own land grid "
    "rather than report counts on the 1-degree report grid.",
    "SI-02 S7: wet-to-dry contrasts and near-wet month "
    "contributions added (Point 6)")

si = apply_exact(
    si,
    "Analytic minimum detectable rate ratios at 80 percent power, "
    "two-sided alpha of 0.05, under the ratio-of-means design. The "
    "protective-side value is the reciprocal.",
    "Analytic minimum detectable rate ratios at 80 percent power, "
    "two-sided alpha of 0.05, under the ratio-of-means design. The "
    "protective-side value is the reciprocal. These are design "
    "quantities for the stratified ratio-of-means estimator, and "
    "they are carried here rather than in the abstract because "
    "they answer a different question from the confidence "
    "intervals of the primary negative binomial regression, which "
    "are the intervals the abstract and the main text report.",
    "SI-03 S10: MDES estimator named, placement explained "
    "(Point 3)")

S12_S13 = """
## S12. Poisson and negative binomial estimates under the same inference

The Pearson dispersion statistics for the same-month fits (44.9 for tornadoes, 100.7 for severe hail, and 2043.4 for heat-wave cell-days) reject the ordinary Poisson variance assumption. They do not by themselves establish that the negative binomial gives a better CDPE coefficient, so both families are reported here for the same-month aligned design, each with year-clustered intervals. The point estimates differ by at most 0.10, no interval excludes 1 under either family, and the substantive conclusion does not depend on the family choice.

| Hazard | Poisson rate ratio (95 percent interval) | Negative binomial rate ratio (95 percent interval) | Pearson dispersion |
|---|---|---|---|
| Tornadoes | 1.16 (0.86 to 1.56) | 1.09 (0.79 to 1.49) | 44.9 |
| Hail (at least 1.00 in) | 1.02 (0.79 to 1.33) | 1.12 (0.89 to 1.41) | 100.7 |
| Heat-wave days per cell | 0.89 (0.57 to 1.40) | 0.91 (0.60 to 1.37) | 2043.4 |

## S13. Revision robustness fits

This section collects the full results of the robustness fits reported in Section 3.2 of the main text, which were run for the revision.

The era-step fits add an indicator for years from 1996 onward to the primary specification, retaining the linear year term. The year 1996 is the boundary of the split-era display of S4 and the start of the 1996 to 1998 hail-reporting step.

| Hazard | CDPE ratio, primary model | CDPE ratio, with era step | Era step ratio (1996 onward) |
|---|---|---|---|
| Tornadoes | 1.09 (0.79 to 1.49) | 1.09 (0.81 to 1.46) | 1.33 (1.08 to 1.64) |
| Hail (at least 1.00 in) | 1.12 (0.89 to 1.41) | 1.16 (0.91 to 1.49) | 1.76 (1.31 to 2.36) |
| Heat-wave days per cell | 0.91 (0.60 to 1.37) | 0.89 (0.59 to 1.35) | 0.67 (0.33 to 1.37) |

The prespecified secondary tornado outcomes of Section 2.2, fitted with the primary specification on the aligned catalog, are:

| Outcome | Reports, 1980 to 2023 | Same-month ratio (95 percent interval) | Following-month ratio (95 percent interval) |
|---|---|---|---|
| Tornadoes rated F/EF1 or stronger | 25,533 | 1.12 (0.81 to 1.54) | 1.02 (0.76 to 1.36) |
| Tornadoes rated F/EF2 or stronger | 7,958 | 1.03 (0.71 to 1.50) | 0.96 (0.66 to 1.40) |

The distinct-tornado count was built from the Storm Prediction Center severe weather database file of actual tornadoes (1950 to 2025 release, retrieved 29 November 2026), which carries one row per tornado track and no state or county segments. Rows were assigned to the study domain by their begin coordinates, as in the main text, over January 1980 to December 2023, with all ratings counted, including unknown ratings. The file gives 49,991 distinct tornadoes in the domain and window, against 54,607 Storm Events segment records, a ratio of 0.915. The monthly distinct-tornado series is deposited with the revision code. The primary specification fitted to each count basis gives:

| Count basis | Same-month ratio (95 percent interval) | Following-month ratio (95 percent interval) |
|---|---|---|
| Storm Events entries (segments) | 1.09 (0.79 to 1.49) | 1.00 (0.79 to 1.25) |
| SPC distinct tornadoes | 1.14 (0.85 to 1.53) | 0.98 (0.79 to 1.22) |

The paired comparison of the same-month and following-month arms was recomputed with whole years as the resampling unit (44 outcome years), keeping each month's exposure and outcome aligned and both arms fitted on the same resampled years. The point differences are unchanged, because the full-frame fits are unchanged, and the intervals change modestly, narrowing most for heat-wave days.

| Hazard | Difference in log rate ratio | Year-block interval | Original month-paired interval |
|---|---|---|---|
| Tornadoes | 0.09 | -0.25 to 0.35 | -0.22 to 0.37 |
| Hail (at least 1.00 in) | 0.15 | -0.13 to 0.43 | -0.16 to 0.46 |
| Heat-wave days per cell | -0.22 | -0.65 to 0.32 | -0.85 to 0.47 |
"""
si = apply_exact(
    si,
    "The catalog of record stays the 52, so this section is a "
    "robustness result, not a redefinition, and the test does not "
    "indict the southern or interior poles.",
    "The catalog of record stays the 52, so this section is a "
    "robustness result, not a redefinition, and the test does not "
    "indict the southern or interior poles."
    "\n" + S12_S13.rstrip("\n"),
    "SI-04 S12 (Poisson vs NB, smaller point) and S13 (era step, "
    "secondary outcomes, distinct build, year-block paired) added")

# ------------------------------------------------------------ TP
tp = (TAC / "Sokol_CDPEHazards_TAC_TP.md").read_text(encoding="utf-8")
tp = apply_exact(tp, DA_OLD, DA_NEW,
                 "TP-01 Data Availability: SPC source and revision "
                 "deposit added (mirrors MS-20)")

# ------------------------------------------------------------ write
(REV / "Sokol_CDPEHazards_TAC_Manuscript_rev.md").write_text(
    ms, encoding="utf-8")
(REV / "Sokol_CDPEHazards_TAC_SI_rev.md").write_text(
    si, encoding="utf-8")
(REV / "Sokol_CDPEHazards_TAC_TP_rev.md").write_text(
    tp, encoding="utf-8")
(REV / "Sokol_CDPEHazards_TAC_References_rev.bib").write_text(
    bib, encoding="utf-8")

import re
m = re.search(r"## Abstract\n\n(.+?)\n\n\*\*Keywords", ms, re.S)
abs_words = len(m.group(1).split())
print(f"abstract words (MD count): {abs_words}")
assert 150 <= abs_words <= 250, "abstract outside TAC 150-250"
print(f"{len(LOG)} edits applied:")
for tag in LOG:
    print(" -", tag)
print("wrote revised sources to", REV)
