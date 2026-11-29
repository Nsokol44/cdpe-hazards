#!/usr/bin/env python3
"""Simulate the TAC style-calibration adjustments (splits + colon conversions
+ Conclusions merge) on a COPY of the manuscript and re-measure sentence
stats. Read-only with respect to the real manuscript: the simulated text is
written to /tmp only. Supports TAC_STYLE_CALIBRATION.md.

Usage: python3 code/61_simulate_style_adjustments.py
"""
import re, statistics
from pathlib import Path

SRC = Path("Sokol_CDPEHazards_TAC_Manuscript_rev.md")
text = SRC.read_text(encoding="utf-8")

# (before, after) pairs. Each before must occur exactly once.
REPL = [
# --- Adj 1: §1 splits ---
("What the analysis does depend on is the catalog, and every CDPE catalog is the output of a chain of analyst choices, including the index product and its release, the accumulation timescale, the number of months the index sums over, the fitting distribution, the calibration period, the years used to fit the standardized distribution, the treatment of evaporative demand, the detection threshold and buffer radius, the SPEI value a cell must pass and the size of the circle drawn around each pole, and whether computed fields are masked to land, that is, restricted to land cells.",
 "What the analysis does depend on is the catalog, and every CDPE catalog is the output of a chain of analyst choices, including the index product and its release, the accumulation timescale, the number of months the index sums over, the fitting distribution, the calibration period, the years used to fit the standardized distribution, and the treatment of evaporative demand. The detection threshold and buffer radius, the SPEI value a cell must pass and the size of the circle drawn around each pole, and whether computed fields are masked to land, that is, restricted to land cells, are further choices in that chain."),
("Heat waves, whose measurement conventions are themselves a methodological literature [@perkins2013; @domeisen2023], are the natural hazard of the dry side of the dipole, the dry end of the month's dry-wet pattern, and work on land-atmosphere coupling in the 2022 compound drought-heatwave events over the contiguous United States (CONUS), the states outside Alaska and Hawaii, shows one route by which dry conditions and heat reinforce each other [@yoon2024].",
 "Heat waves, whose measurement conventions are themselves a methodological literature [@perkins2013; @domeisen2023], are the natural hazard of the dry side of the dipole, the dry end of the month's dry-wet pattern. Work on land-atmosphere coupling in the 2022 compound drought-heatwave events over the contiguous United States (CONUS), the states outside Alaska and Hawaii, shows one route by which dry conditions and heat reinforce each other [@yoon2024]."),
# --- Adj 2: §2 splits ---
("For each month and standardized index field over the CONUS bounding box, the rectangular study domain (25 to 50 N, 125 to 66 W), the detector (1) locates the driest and wettest cells, (2) draws a circular buffer, a circular area of radius r, around each, and (3) qualifies a buffer when fewer than a fraction q of its cells are missing and at least a fraction f of its non-missing cells pass the threshold theta, the SPEI value a cell must pass to count as dry or wet, in the appropriate direction.",
 "For each month and standardized index field over the CONUS bounding box, the rectangular study domain (25 to 50 N, 125 to 66 W), the detector locates the driest and wettest cells. It draws a circular buffer, a circular area of radius r, around each. It qualifies a buffer when fewer than a fraction q of its cells are missing and at least a fraction f of its non-missing cells pass the threshold theta, the SPEI value a cell must pass to count as dry or wet, in the appropriate direction."),
("We assign events to the study domain (25 to 50 N, 125 to 66 W) by their begin coordinates, with county centroids, the center points of counties, from the Census Bureau gazetteer as the fallback for records lacking coordinates (of 434,420 tornado and hail records processed, 413,052 carried usable begin coordinates, we placed 21,178 by county centroid, 190 could not be located and were excluded, and 193 located records fell outside the domain, so only a small share of records was lost at this step).",
 "We assign events to the study domain (25 to 50 N, 125 to 66 W) by their begin coordinates, with county centroids, the center points of counties, from the Census Bureau gazetteer as the fallback for records lacking coordinates. Of 434,420 tornado and hail records processed, 413,052 carried usable begin coordinates, we placed 21,178 by county centroid, 190 could not be located and were excluded, and 193 located records fell outside the domain, so only a small share of records was lost at this step."),
("Detectability is summarized by an analytic minimum detectable effect size (MDES), the smallest rate ratio detectable at 80 percent power, meaning the design would detect an effect of that size in four of five repeats, in a two-sided test at alpha = 0.05, meaning a five percent false-positive rate, under the ratio-of-means design, computed from the observed group means and delta-method log-count variances, an approximation to the variance of log counts, with the protective-side MDES, the corresponding limit for a decrease rather than an increase, the reciprocal.",
 "Detectability is summarized by an analytic minimum detectable effect size (MDES), the smallest rate ratio detectable at 80 percent power, meaning the design would detect an effect of that size in four of five repeats. The test is two-sided at alpha = 0.05, meaning a five percent false-positive rate, under the ratio-of-means design. It is computed from the observed group means and delta-method log-count variances, an approximation to the variance of log counts, with the protective-side MDES, the corresponding limit for a decrease rather than an increase, the reciprocal."),
("The SPI-1 sets of the definition envelope (Section 2.4) were computed from CRU TS 4.09 precipitation, CRU TS being the Climatic Research Unit gridded climate dataset, [@harris2020] with the climate_indices package [@adams2017] under a gamma fit, a gamma probability distribution fitted to the precipitation values, and a 1981 to 2010 calibration, the years used to fit that distribution, while the definition-envelope SPEI fields rest on CRU TS 4.08 through SPEIbase v2.10.",
 "The SPI-1 sets of the definition envelope (Section 2.4) were computed from CRU TS 4.09 precipitation, CRU TS being the Climatic Research Unit gridded climate dataset, [@harris2020] with the climate_indices package [@adams2017] under a gamma fit, a gamma probability distribution fitted to the precipitation values, and a 1981 to 2010 calibration, the years used to fit that distribution. The definition-envelope SPEI fields rest on CRU TS 4.08 through SPEIbase v2.10."),
("The definition envelope, the first sensitivity test, takes precomputed index products, SPEI at 1-, 3-, and 6-month timescales, the number of months each index value sums over, from SPEIbase v2.10 [@begueria2014; @harris2020] and the 1-month SPI described in Section 2.1, and varies only the detection threshold theta in {1.0, 1.5, 2.0} and the radius r in {3, 4, 5} degrees, giving 36 configurations over January 1980 to December 2023.",
 "The definition envelope, the first sensitivity test, takes precomputed index products, SPEI at 1-, 3-, and 6-month timescales, the number of months each index value sums over, from SPEIbase v2.10 [@begueria2014; @harris2020] and the 1-month SPI described in Section 2.1. It varies only the detection threshold theta in {1.0, 1.5, 2.0} and the radius r in {3, 4, 5} degrees, giving 36 configurations over January 1980 to December 2023."),
# --- Adj 3: §3 splits ---
("The counts behind the envelope vary steeply with the detector settings (Figure 5), and the corrected variance decomposition, a calculation that splits the total variation in month counts across the settings that were varied, puts the detection threshold first in both sensitivity tests on the log-count scale, the scale of the logarithm of the counts, with shares of 0.854 in the definition envelope and 0.786 in the reanalysis test, and the radius second, with shares of 0.076 and 0.120 (Figure 6), so the threshold setting matters most for how many CDPE months a definition finds.",
 "The counts behind the envelope vary steeply with the detector settings (Figure 5). The corrected variance decomposition, a calculation that splits the total variation in month counts across the settings that were varied, puts the detection threshold first in both sensitivity tests on the log-count scale, the scale of the logarithm of the counts. Its shares are 0.854 in the definition envelope and 0.786 in the reanalysis test, and the radius is second, with shares of 0.076 and 0.120 (Figure 6). The threshold setting therefore matters most for how many CDPE months a definition finds."),
("With the deterministic tie-break of the Supplementary Information, a fixed rule that picks one tied cell reproducibly, in place, the number of zero-count scenarios falls from 272 of 720 to 58 of 720, the masked NARR SPEI-6 empirical baseline count is 68 months rather than 6, and the fitting-distribution share of log-count variance in the reanalysis test collapses from 0.345 before the fix to 0.0003 after it (on raw counts, from 0.188 to 0.005), so the apparent sensitivity to the fitting distribution nearly disappears once ties are handled.",
 "With the deterministic tie-break of the Supplementary Information, a fixed rule that picks one tied cell reproducibly, in place. The number of zero-count scenarios falls from 272 of 720 to 58 of 720, the masked NARR SPEI-6 empirical baseline count is 68 months rather than 6, and the fitting-distribution share of log-count variance in the reanalysis test collapses from 0.345 before the fix to 0.0003 after it (on raw counts, from 0.188 to 0.005). The apparent sensitivity to the fitting distribution therefore nearly disappears once ties are handled."),
("The pole-relative family comprises 12 stratum-hazard estimates, six per timing, with no multiplicity adjustment, a correction for testing many estimates at once, which this paper does not apply, and the same-month pattern carries the circularity of Section 2.3 in geographic form, since a wet pole is located where the month's rain was heaviest and convective storms produce rain, while a dry pole is located where little rain fell, so few same-month storms near a dry pole is close to a restatement of the classification.",
 "The pole-relative family comprises 12 stratum-hazard estimates, six per timing, with no multiplicity adjustment, a correction for testing many estimates at once, which this paper does not apply. The same-month pattern carries the circularity of Section 2.3 in geographic form, since a wet pole is located where the month's rain was heaviest and convective storms produce rain. A dry pole is located where little rain fell, so few same-month storms near a dry pole is close to a restatement of the classification."),
("The paired comparison of the two timings, a paired bootstrap that resamples whole years and refits both count models on the same resampled years so that their difference can be measured directly, gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings, of 0.09 (-0.25 to 0.35) for tornadoes, 0.15 (-0.13 to 0.43) for severe hail, and -0.22 (-0.65 to 0.32) for heat-wave days on the aligned catalog.",
 "The paired comparison of the two timings is a paired bootstrap that resamples whole years and refits both count models on the same resampled years so that their difference can be measured directly. It gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings, of 0.09 (-0.25 to 0.35) for tornadoes, 0.15 (-0.13 to 0.43) for severe hail, and -0.22 (-0.65 to 0.32) for heat-wave days on the aligned catalog."),
("On the US-anchored subset the stratified ratios are 0.99, 1.00, and 0.93, and the NB estimates are 1.04 (0.53 to 2.02), 0.98 (0.74 to 1.29), and 1.05 (0.59 to 1.89), with the wider intervals the 15-month subset implies, so the smaller subset leaves more uncertainty, and every headline interval includes one, the value for no difference, so no headline estimate separates a real change from none.",
 "On the US-anchored subset the stratified ratios are 0.99, 1.00, and 0.93, and the NB estimates are 1.04 (0.53 to 2.02), 0.98 (0.74 to 1.29), and 1.05 (0.59 to 1.89), with wider intervals, as the 15-month subset implies. The smaller subset therefore leaves more uncertainty, and every headline interval includes one, the value for no difference, so no headline estimate separates a real change from none."),
("The 52 months carry 104 poles, two per month, of which 61 poles (58.7 percent) fall inside the CONUS land area, 27 (26.0 percent) in Canada, and 16 (15.4 percent) in Mexico, so 41.3 percent of the catalog poles are anchored outside the United States, meaning the dipole often has at least one end beyond the country whose hazards are counted.",
 "The 52 months carry 104 poles, two per month, of which 61 poles (58.7 percent) fall inside the CONUS land area, 27 (26.0 percent) in Canada, and 16 (15.4 percent) in Mexico. That leaves 41.3 percent of the catalog poles anchored outside the United States, meaning the dipole often has at least one end beyond the country whose hazards are counted."),
# --- Adj 4: §4 splits ---
("The lagged NB estimates differ from the same-month estimates (tornadoes 1.00 against 1.09, severe hail 0.96 against 1.12, heat-wave days 1.14 against 0.91), but the paired differences are small against their intervals: the year-block paired bootstrap of Section 3.3, a resampling method that refits both models on the same resampled years, gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings, of 0.09 (-0.25 to 0.35), 0.15 (-0.13 to 0.43), and -0.22 (-0.65 to 0.32), all including zero.",
 "The lagged NB estimates differ from the same-month estimates (tornadoes 1.00 against 1.09, severe hail 0.96 against 1.12, heat-wave days 1.14 against 0.91), but the paired differences are small against their intervals. The year-block paired bootstrap of Section 3.3, a resampling method that refits both models on the same resampled years, gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings. They are 0.09 (-0.25 to 0.35), 0.15 (-0.13 to 0.43), and -0.22 (-0.65 to 0.32), all including zero."),
("Reporting the envelope, the provenance, the origin and version history, of each analysis set, and the detectability limits beside the headline estimate is the minimum standard these results support, and it is the standard this paper applies to itself, including in the corrected reanalysis test, where a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, not a climate property, produced most of the original distribution sensitivity.",
 "Reporting the envelope, the provenance, the origin and version history, of each analysis set, and the detectability limits beside the headline estimate is the minimum standard these results support. It is the standard this paper applies to itself. In the corrected reanalysis test, a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, not a climate property, produced most of the original distribution sensitivity."),
("When the domain is extended 3 to 5 degrees farther north on the same SPEIbase v2.11 field, the dry pole moves north in 11 of the 16 to 17 cases in which the month still qualifies, and never moves south (Supplementary Information), so in those months the dipole's dry end is anchored in Canada, beyond the stated domain, and the northern dry-pole positions in Figure 2 should be read as at-or-beyond-boundary locations, meaning at the boundary or beyond it.",
 "When the domain is extended 3 to 5 degrees farther north on the same SPEIbase v2.11 field, the dry pole moves north in 11 of the 16 to 17 cases in which the month still qualifies, and never moves south (Supplementary Information). In those months the dipole's dry end is anchored in Canada, beyond the stated domain, and the northern dry-pole positions in Figure 2 should be read as at-or-beyond-boundary locations, meaning at the boundary or beyond it."),
("The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded, and the tornado interval runs from a 21 percent decrease to a 49 percent increase, either of which would matter climatologically.",
 "The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded. The tornado interval runs from a 21 percent decrease to a 49 percent increase, either of which would matter climatologically."),
("In the Great Plains, a significant pluvial year follows a significant drought year about a quarter of the time in the southern and northern parts of the region [@christian2015], though that dipole is a year-to-year transition at one place while ours pairs dry and wet across space in the same month, so the precedent is for the pairing, not for hazards following the poles.",
 "In the Great Plains, a significant pluvial year follows a significant drought year about a quarter of the time in the southern and northern parts of the region [@christian2015]. That dipole is a year-to-year transition at one place, while ours pairs dry and wet across space in the same month, so the precedent is for the pairing, not for hazards following the poles."),
# --- Adj 8 (part): §5 S4 split ---
("Beside that summary, tornado reports coincide geographically with the index poles within CDPE months, concentrated near the wet pole and reduced near the dry pole, but in the following month the near-wet estimate was smaller and its interval included one, the no-difference value, and the pattern is reported as exploratory, a description of where reports fell within the month rather than evidence that CDPE months steer storms.",
 "Beside that summary, tornado reports coincide geographically with the index poles within CDPE months, concentrated near the wet pole and reduced near the dry pole. In the following month the near-wet estimate was smaller and its interval included one, the no-difference value, and the pattern is reported as exploratory, a description of where reports fell within the month rather than evidence that CDPE months steer storms."),
# --- Adj 8 (part): §5 S1 merge (drop repeated bounds parenthetical) ---
("Conditioning tornadoes, severe hail, and heat waves on the shared CDPE catalog gives same-month estimates near one, the value for no difference, with intervals that include effects of substantive size, meaning effects large enough to matter (upper bounds 1.49, 1.41, and 1.37 for tornadoes, severe hail, and heat-wave days).",
 "Conditioning tornadoes, severe hail, and heat waves on the shared CDPE catalog gives same-month estimates near one, the value for no difference, with intervals that include effects of substantive size, meaning effects large enough to matter."),
# --- Adj 5: colon-joined claim sentences ---
("The division of labor between the two studies is deliberate: the catalog study defines and validates the catalog, and this paper tests whether hazards occur differently in its months.",
 "The division of labor between the two studies is deliberate. The catalog study defines and validates the catalog, and this paper tests whether hazards occur differently in its months."),
("A Storm Events record is a county segment of a tornado rather than the tornado itself: NOAA segments a tornado record at county and state lines, so a long-track tornado contributes several records to a monthly total, and the records are counted here as they appear in the details files, with no joining of segments into distinct tornadoes.",
 "A Storm Events record is a county segment of a tornado rather than the tornado itself. NOAA segments a tornado record at county and state lines, so a long-track tornado contributes several records to a monthly total, and the records are counted here as they appear in the details files, with no joining of segments into distinct tornadoes."),
("Storm Events reporting is known to be inhomogeneous, meaning reporting practices changed over time so that counts from different years are not directly comparable: counts rose with population, spotter networks, and the deployment of the NEXRAD radar network, the national weather radar network, weak-tornado reporting is the least homogeneous component [@verbout2006], and hail report characteristics changed over the record [@allentippett2021].",
 "Storm Events reporting is known to be inhomogeneous, meaning reporting practices changed over time so that counts from different years are not directly comparable. Counts rose with population, spotter networks, and the deployment of the NEXRAD radar network, the national weather radar network, weak-tornado reporting is the least homogeneous component [@verbout2006], and hail report characteristics changed over the record [@allentippett2021]."),
("The negative binomial is the established distribution for tornado counts: @thom1963 documented a negative binomial distribution for annual tornado counts in Iowa, and @elsnerwiden2014 used negative binomial regression to relate seasonal tornado counts in the central Great Plains to climate predictors.",
 "The negative binomial is the established distribution for tornado counts. @thom1963 documented a negative binomial distribution for annual tornado counts in Iowa, and @elsnerwiden2014 used negative binomial regression to relate seasonal tornado counts in the central Great Plains to climate predictors."),
("The lagged timing repeats both estimators with the exposure shifted one month: the antecedent-month CDPE sets, the CDPE sets of the preceding month, are the aligned catalog and its US-anchored subset shifted by one month, and the outcomes are hazard counts in the following month, over February 1980 to December 2023.",
 "The lagged timing repeats both estimators with the exposure shifted one month. The antecedent-month CDPE sets, the CDPE sets of the preceding month, are the aligned catalog and its US-anchored subset shifted by one month, and the outcomes are hazard counts in the following month, over February 1980 to December 2023."),
("The pole-relative analysis classifies each 1-degree report cell of each CDPE month by its distance to that month's poles: cells within 4.0 degrees of a pole form the near-dry and near-wet strata, groups of cells near each pole, cells within 4.0 degrees of both poles are assigned to the nearer pole, and all remaining cells form the elsewhere stratum.",
 "The pole-relative analysis classifies each 1-degree report cell of each CDPE month by its distance to that month's poles. Cells within 4.0 degrees of a pole form the near-dry and near-wet strata, groups of cells near each pole. Cells within 4.0 degrees of both poles are assigned to the nearer pole, and all remaining cells form the elsewhere stratum."),
("The pole-relative analysis is also run lagged: the following month's reports are classified by the regime month's poles, with controls drawn from the following months of matched non-CDPE regime months.",
 "The pole-relative analysis is also run lagged. The following month's reports are classified by the regime month's poles, with controls drawn from the following months of matched non-CDPE regime months."),
("The month-level difference is symmetric: the intersection is 32 months, 14 months appear only in the definition envelope, and 20 months appear only in the aligned catalog, for a Jaccard index of 0.485, the share of months in either catalog that appear in both, against 4.5 shared months expected by chance.",
 "The month-level difference is symmetric. The intersection is 32 months, 14 months appear only in the definition envelope, and 20 months appear only in the aligned catalog. The Jaccard index is 0.485, the share of months in either catalog that appear in both, against 4.5 shared months expected by chance."),
("The point estimates are not identical across releases: the tornado estimate moves from 1.09 to 0.96, and the hail estimate moves the other way, from 1.12 to 1.25.",
 "The point estimates are not identical across releases. The tornado estimate moves from 1.09 to 0.96, and the hail estimate moves the other way, from 1.12 to 1.25."),
("The NB analogues, the corresponding negative binomial estimates, move the same way: same-month estimates of 1.01 (0.72 to 1.41), 1.08 (0.85 to 1.36), and 0.80 (0.54 to 1.20), and lagged estimates of 0.92 (0.76 to 1.11), 0.92 (0.78 to 1.08), and 1.02 (0.63 to 1.68).",
 "The NB analogues, the corresponding negative binomial estimates, move the same way. Same-month estimates are 1.01 (0.72 to 1.41), 1.08 (0.85 to 1.36), and 0.80 (0.54 to 1.20), and lagged estimates are 0.92 (0.76 to 1.11), 0.92 (0.78 to 1.08), and 1.02 (0.63 to 1.68)."),
("The strata are small shares of the whole: the near-dry and near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month tornado reports and 2.2 percent and 4.1 percent of CDPE-month severe-hail reports, so the pole-relative estimates describe a small part of each hazard total (Table 4).",
 "The strata are small shares of the whole. The near-dry and near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month tornado reports and 2.2 percent and 4.1 percent of CDPE-month severe-hail reports, so the pole-relative estimates describe a small part of each hazard total (Table 4)."),
("A further caution attaches to the near-dry stratum: when the detection domain was extended north, only five or six of the 20 northern-edge dry poles stayed in the same grid cell (Supplementary Information S11), so a month can remain in the catalog while the reports classified as near dry change.",
 "A further caution attaches to the near-dry stratum. When the detection domain was extended north, only five or six of the 20 northern-edge dry poles stayed in the same grid cell (Supplementary Information S11), so a month can remain in the catalog while the reports classified as near dry change."),
("The land-mask comparison, the comparison of catalogs built with and without a land mask, is a caution in the same spirit: applying a land mask to computed fields changes the field the detector sees, including removing the northern-edge dry cells that the unmasked fields can anchor on, and in the original run it reduced the NARR and ERA5 baseline counts from 175 and 217 months to 44 and 69.",
 "The land-mask comparison, the comparison of catalogs built with and without a land mask, is a caution in the same spirit. Applying a land mask to computed fields changes the field the detector sees, including removing the northern-edge dry cells that the unmasked fields can anchor on. In the original run it reduced the NARR and ERA5 baseline counts from 175 and 217 months to 44 and 69."),
("What the fitted model excludes is read from its intervals: the 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded.",
 "What the fitted model excludes is read from its intervals. The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded."),
("Annual CDPE month counts are essentially uncorrelated with annual hazard totals: Spearman correlations, rank-based measures of association between two yearly series, of -0.14 (p = 0.38) for tornadoes, -0.20 (p = 0.19) for severe hail, and 0.02 (p = 0.91) for heat-wave days over the 44 years, so years with more CDPE months did not have clearly more or fewer hazards.",
 "Annual CDPE month counts are essentially uncorrelated with annual hazard totals. Spearman correlations, rank-based measures of association between two yearly series, are -0.14 (p = 0.38) for tornadoes, -0.20 (p = 0.19) for severe hail, and 0.02 (p = 0.91) for heat-wave days over the 44 years, so years with more CDPE months did not have clearly more or fewer hazards."),
("The aligned catalog also skews early: 24 of its 52 months (46.2 percent) fall in 1980 to 1995, against that era share of 36.4 percent of the window, so early years contribute more CDPE months than their share of the window, a skew the era stratification of Figure 1 (panel b) and the split-era display of Section 3.4 are built to absorb.",
 "The aligned catalog also skews early. Twenty-four of its 52 months (46.2 percent) fall in 1980 to 1995, against that era share of 36.4 percent of the window, so early years contribute more CDPE months than their share of the window, a skew the era stratification of Figure 1 (panel b) and the split-era display of Section 3.4 are built to absorb."),
("The near-wet reports also come from few months: 20 of the 52 months supplied any, and September 2004 supplied 162 of the 447, so the pattern is not a uniform feature of CDPE months.",
 "The near-wet reports also come from few months. Twenty of the 52 months supplied any, and September 2004 supplied 162 of the 447, so the pattern is not a uniform feature of CDPE months."),
("The qualification of the months themselves is more robust: 16 to 17 of the 20 affected months remain CDPE months under the expanded domains.",
 "The qualification of the months themselves is more robust, with 16 to 17 of the 20 affected months remaining CDPE months under the expanded domains."),
]

sim = text
for i, (b, a) in enumerate(REPL, 1):
    n = sim.count(b)
    assert n == 1, f"replacement {i}: before-text occurs {n}x (need exactly 1): {b[:80]}..."
    sim = sim.replace(b, a)
print(f"Applied {len(REPL)} replacements, all unique.")

Path("/tmp/sim_tac_manuscript.md").write_text(sim, encoding="utf-8")

# --- re-measure with script 60's logic (copied) ---
ABBR = ["U.S", "U.S.A", "et al", "Fig", "Figs", "Sects", "Sect", "vs",
        "No", "ca", "e.g", "i.e", "Dr", "St", "Mt", "Jan", "Feb", "Mar",
        "Apr", "Jun", "Jul", "Aug", "Sep", "Sept", "Oct", "Nov", "Dec",
        "Eq", "Eqs", "Ref", "Refs", "Vol", "pp", "approx", "Inc", "Ltd"]
def protect(s):
    for a in ABBR:
        s = s.replace(a + ".", a + "\x00")
    return s
def split_sentences(par):
    p = protect(par.strip())
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"“\(\[])', p)
    return [x.replace("\x00", ".").strip() for x in parts if x.strip()]
def words(s):
    s = re.sub(r'\[@[^\]]+\]', ' ', s)
    s = re.sub(r'[*_`#]', ' ', s)
    return [w for w in s.split() if re.search(r'[A-Za-z0-9]', w)]
def paras_of(block_lines):
    blob = "\n".join(block_lines)
    out = []
    for c in [x.strip() for x in blob.split("\n\n")]:
        if not c or c.startswith("|") or c.startswith("![") or c.startswith("Figure") \
           or c.startswith("Table") or c.startswith("$$") or c.startswith("---"):
            continue
        out.append(c)
    return out
def measure(t):
    lines = t.splitlines()
    sections, cur_head, cur = [], "preamble", []
    for ln in lines:
        if ln.startswith("# "):
            sections.append((cur_head, cur)); cur_head, cur = ln[2:].strip(), []
        else:
            cur.append(ln)
    sections.append((cur_head, cur))
    out = {}
    all_s = []
    for head, block in sections:
        paras = [p for p in paras_of(block) if not ("|" in p and p.count("|") > 3)]
        sents = []
        for p in paras:
            sents.extend(split_sentences(p))
        # drop subsection-heading fragments (<=6 words, no terminal punctuation in source)
        lens = [len(words(s)) for s in sents if len(words(s)) > 6 or s.rstrip().endswith((".", "!", "?"))]
        # keep the same filter script 60 used: it counts sentences from paras; headings
        # slip in as <=6-word fragments; report both raw and prose-only
        out[head] = (len(sents), lens)
        all_s.extend(lens)
    return out, all_s
def stats(lens):
    if not lens: return (0, 0, 0, 0, 0, 0)
    s = sorted(lens)
    p90 = s[min(len(s)-1, int(0.9*len(s)))]
    return (len(lens), sum(lens), round(statistics.mean(lens),1), statistics.median(lens),
            p90, max(lens), round(100*sum(1 for x in lens if x>40)/len(lens),1),
            sum(1 for x in lens if x>60))
for label, t in [("BEFORE", text), ("AFTER (simulated)", sim)]:
    m, all_s = measure(t)
    print(f"\n== {label} ==")
    print(f"whole body: n={stats(all_s)[0]} words={stats(all_s)[1]} mean={stats(all_s)[2]} median={stats(all_s)[3]} p90={stats(all_s)[4]} max={stats(all_s)[5]} >40w={stats(all_s)[6]}% >60w={stats(all_s)[7]}")
    for h in ["1. Introduction","2. Data and methods","3. Results","4. Discussion","5. Conclusions"]:
        if h in m:
            st = stats(m[h][1])
            print(f"  §{h[0]}: n={st[0]} mean={st[2]} median={st[3]} p90={st[4]} max={st[5]} >40w={st[6]}% >60w={st[7]}")
    # §4 paragraph lengths
    lines = t.splitlines()
    sec4 = []
    in4 = False
    for ln in lines:
        if ln.startswith("# 4."): in4 = True; continue
        if ln.startswith("# 5."): in4 = False
        if in4: sec4.append(ln)
    paras = [p for p in paras_of(sec4) if p]
    print(f"  §4 paras: {len(paras)}, words/para={[len(words(p)) for p in paras]}, mean sents/para={round(sum(len(split_sentences(p)) for p in paras)/len(paras),2)}")
    # remaining claim colons in prose
    ncolon = 0
    for ln in t.splitlines():
        if ln.startswith("|") or ln.startswith("[FIGURE") or ln.startswith("**Keywords") or ln.startswith("title:") or ln.startswith("---"):
            continue
        ncolon += len(re.findall(r': (?=[a-zA-Z@0-9])', ln))
    print(f"  ': ' occurrences in prose lines (incl. back matter list colons): {ncolon}")
