# Phase 1 (+ Phase 2) Report — TAC Major Revision, CDPE Hazards Paper

Manuscript: "Do tornadoes, hail, and heat waves occur differently during
concurrent drought-pluvial months? A count-model analysis over the
contiguous United States", submitted to *Theoretical and Applied
Climatology* (SNAPP a62866c2-ebe1-479c-8185-ffe4cfb506b0). Editor:
Helena Flocas. Revision deadline: 20 Dec 2026.

Scope of this report: verification of Reviewer 1's factual claims
against the submitted manuscript, supplement, code, and results
(Step 0); every requested re-analysis that runs on data already on
disk (Phase 1, analyses A–E plus the documentation item F); and the
authorized SPC distinct-tornado rerun (Phase 2, Reviewer 1 Point 1).

Reproducibility: all fits replicate the submitted pipeline
(`code/34_glm_models.py`) through `code/common.py` in this folder.
Validation: the shared module reproduces the archived headline fits
bit-for-bit at printed precision (tornado NB IRR 1.08522524747928,
CI 0.792670579877614–1.485754445369097, alpha 0.5128546218281568;
identically for hail and heat waves). Environment: Python 3.12,
numpy 2.5.5, pandas 3.1.1, statsmodels 0.15.0, scipy 1.18.1
(`requirements.txt`, venv in `.venv/`). One-command rerun:
`bash run_all.sh`. Seeds fixed at 20261102 throughout; bootstraps
B = 2000. Every number below traces to a CSV/JSON written by the
revision code into `results/` (this folder's results directory).

---

## Step 0 — Verification of Reviewer 1's claims

Verdict key: CONFIRMED = the claim matches the submitted record.
No claim was found wrong. Two carry nuances, noted in the table.

| # | Reviewer claim | Verdict | Evidence |
|---|---|---|---|
| a | §2.2 counts NOAA Storm Events yearly-details entries; segments not joined; 54,607 tornado reports | CONFIRMED | Manuscript §2.2: "We take tornado and hail occurrence from the NOAA Storm Events database [@ncei_storm_events], yearly details files, January 1980 to December 2023… The primary tornado metric is the monthly count of tornado reports." The word "segment" appears nowhere in the manuscript or SI. §3.2: "the domain recorded 54,607 tornado reports". The counting code of record (`code/35_pole_relative.py`, which asserts the same total) counts each details-file row once, with no joining by event or track. See item F below. |
| b | §2.2 designates F/EF1+ and F/EF2+ counts as prespecified secondary outcomes, and the paper reports their totals | CONFIRMED | §2.2: "Pre-specified secondary metrics restrict the count to tornadoes rated F/EF1 or stronger and F/EF2 or stronger." Totals in §3.2: 25,533 rated F/EF1 or stronger; 7,958 rated F/EF2 or stronger. The monthly series are on disk (`cdpe-hazards-aas/results/monthly_series_all.csv`, columns `tornado_ef1plus`, `tornado_ef2plus`) and assert to exactly these totals (verified in `code/common.py`). |
| c | Primary tornado RR 1.09 (0.79–1.49); following-month 1.00 (0.79–1.25); the abstract's 80% MDES of 1.67 belongs to the stratified ratio-of-means estimator, not the NB regression | CONFIRMED (one nuance) | Table 2 / §3.2: NB 1.09 (0.79 to 1.49) same-month; lagged NB 1.00 (0.79 to 1.25). §2.3 defines the MDES "under the ratio-of-means design"; §3.7 states "These minimum detectable effects are design quantities for the ratio-of-means estimator". Nuance: the abstract itself ("the design had 80 percent power to detect rate ratios of 1.67, 1.74 and 1.87") does not name the estimator — the attribution exists in the body (§§2.3, 3.7) but not beside the number in the abstract, which is exactly the reviewer's point. His interval arithmetic also checks: 0.79 ↔ a 21% decrease, 1.49 ↔ a 49% increase. |
| d | Table 3: 2.52 near the wet pole, 0.56 near the dry pole; strata hold 6.3% and 1.4% of exposed-month tornado reports; 447 near-wet reports | CONFIRMED | Table 3 / §3.5: near wet 2.52 (1.12 to 5.02), 447 reports, 6.3 percent; near dry 0.56 (0.17 to 0.77), 98 reports, 1.4 percent (shares of the 7,047 CDPE-month tornado reports). My rebuild of the stratum accounting from `monthly_cell_counts.csv` reproduces the archived RRs to <1e-9. |
| e | 24 of the 52 exposed months fall in the first 16 years of the 44-year record; the paper identifies a hail-reporting step in 1996–98 | CONFIRMED | §3.7 and S10: "24 of its 52 months (46.2 percent) fall in 1980 to 1995" (1980–1995 = the first 16 years); independently verified from `design_monthly.csv` (`validation.json`: aligned_in_early_era = 24). §2.2: "The reporting step of 1996 to 1998 is visible in the monthly hail series (Section 3.4)"; Figure 4 annotates the 1996–1998 step. |
| f | The 23-configuration envelope uses a different estimator than the primary model | CONFIRMED | §2.4: envelope = the configurations with at least 10 CDPE months, 23 of 36. Figure 3 caption: envelope intervals are "whole-year bootstrap intervals for the stratified ratio estimator". The primary estimand (§2.3) is the NB regression coefficient. The envelope never reports the NB specification — the gap Point 4 targets. |
| g | The paired same-month vs following-month comparison resamples individual outcome months, while the primary models cluster by year | CONFIRMED | §2.3: primary intervals are "cluster-robust by year"; the paired comparison is "a month-paired bootstrap that resamples outcome months". Code confirms: `code/42_paired_difference.py` draws `rng.integers(0, n, size=n)` over the 527 outcome months; `code/34_glm_models.py` uses `cov_type='cluster', groups=year`. |
| h | S11: only five or six of the 20 northern-edge dry poles stayed in the same grid cell when the domain was expanded | CONFIRMED | SI S11 table: "Dry pole stays in place (within 0.5 degrees)": 6 of 20 (domain to 53 N), 5 of 20 (to 55 N). SI text: "Only 5 to 6 of the 20 poles are stable at the same cell." |

Additional checks of the reviewer's secondary figures, all confirmed:
46 vs 52 exposed months sharing 32 (§3.1, S1); 34 months changing
classification = 14 Arm-A-only + 20 aligned-only (S1); the strata
control structure (1,993 control month instances, archived
`pole_relative_results.csv`).

---

## Item F (Point 1, on-disk part) — Were Storm Events segments joined?

No. Precisely as the code of record shows:

- The hazard series of record (`monthly_series_all.csv`, built by the
  companion hazards pipeline and validated in `code/32_prepare_inputs.py`)
  counts Storm Events **details-file records**. The independent
  recount in `code/35_pole_relative.py` reads the 44 yearly details
  files and increments the monthly count **once per record** (its
  assertion `n_tor == 54607` ties the two builds together). No step
  groups records by EVENT_ID, by county sequence, or by any track
  identifier, and no segment-joining rule appears anywhere in the
  code or the manuscript.
- A Storm Events details record is a county segment of an event, so
  the manuscript's 54,607 "tornado reports" are segment counts, and a
  tornado crossing county or state lines contributes multiple
  records. The manuscript's §2.2 wording ("monthly count of tornado
  reports") is accurate for what was counted; the abstract's framing
  ("whether CDPE months change the occurrence of severe weather") is
  where the occurrence interpretation the reviewer flags enters.
- Phase 2 (below) quantifies the practical importance: 49,991
  distinct tornadoes against 54,607 segment entries (segments inflate
  the count by 9.2%), and the primary RR moves from 1.09 to 1.14.

What the SPC rerun needed (now done in Phase 2): the SPC
one-row-per-track file, the same 1980–2023 window, the same
25–50 N / 125–66 W begin-coordinate domain rule, all F/EF ratings
counted including unknowns, and the primary NB specification refit
unchanged. Nothing else.

---

## Phase 1 results

### A (Point 4) — Primary NB specification on both baseline catalogs
File: `results/analysisA_catalog_primary_nb.csv`. Same outcome
series, sample period, and controls as the headline fits; only the
exposure column changes (aligned v2.11 52 months vs Arm A v2.10 46
months). NB rate ratios, year-clustered 95% CIs:

| Catalog | Timing | Tornadoes | Hail ≥ 1 in | Heat-wave cell-days |
|---|---|---|---|---|
| Aligned v2.11 (52) | Same-month | 1.09 (0.79–1.49) | 1.12 (0.89–1.41) | 0.91 (0.60–1.37) |
| Arm A v2.10 (46) | Same-month | 0.96 (0.77–1.19) | 1.25 (0.92–1.68) | 0.96 (0.68–1.35) |
| Aligned v2.11 (52) | Lagged | 1.00 (0.79–1.25) | 0.96 (0.79–1.17) | 1.14 (0.66–1.96) |
| Arm A v2.10 (46) | Lagged | 1.20 (0.98–1.46) | 1.16 (0.95–1.42) | 0.95 (0.52–1.72) |

Reading, stated plainly: under the primary specification, every
same-month interval includes 1 on both catalogs, and the two catalogs'
intervals overlap heavily for all three hazards. The tornado point
estimate is not numerically identical across releases — it moves from
1.09 to 0.96, crossing 1 — so the defensible claim is compatibility,
not invariance: 34 months changing classification move the tornado
estimate by about 0.13 on the log scale, well inside either interval.
Hail moves the other way (1.12 to 1.25). The lagged arm is less
stable across catalogs (tornadoes 1.00 vs 1.20) than the same-month
arm. This is the compact table the reviewer asked for; the response
letter should present it as interval-level stability and not
overstate it as coefficient identity.

### B (Point 5) — Reporting-era step and secondary tornado outcomes
Files: `results/analysisB_era_step.csv`,
`results/analysisB_secondary_tornado_outcomes.csv`.

Step definition (from the paper's own description): an indicator for
year ≥ 1996 added to the primary specification, which retains the
linear year term. 1996 is the paper's split-era boundary (§2.2, §3.4,
S4: eras 1980–1995 vs 1996–2023) and the start of the 1996–1998
hail-reporting step the paper identifies.

| Hazard | CDPE RR before | CDPE RR with era step | Step RR (post-1995) |
|---|---|---|---|
| Tornadoes | 1.09 (0.79–1.49) | 1.09 (0.81–1.46) | 1.33 (1.08–1.64) |
| Hail ≥ 1 in | 1.12 (0.89–1.41) | 1.16 (0.91–1.49) | 1.76 (1.31–2.36) |
| Heat-wave cell-days | 0.91 (0.60–1.37) | 0.89 (0.59–1.35) | 0.67 (0.33–1.37) |

The era step itself is large where the paper says reporting changed
(hail 1.76), but the CDPE coefficient barely moves for any hazard
(largest shift: hail 1.12 → 1.16). The reporting discontinuity does
not confound the headline estimates at any consequential size.

Prespecified secondary tornado outcomes under the primary
specification (same-month, aligned catalog):

| Outcome | Total | NB RR (95% CI) | Lagged RR (95% CI) |
|---|---|---|---|
| F/EF1+ | 25,533 | 1.12 (0.81–1.54) | 1.02 (0.76–1.36) |
| F/EF2+ | 7,958 | 1.03 (0.71–1.50) | 0.96 (0.66–1.40) |

Both sit beside the all-reports estimate (1.09) with the wider
intervals their smaller counts imply; nothing in the rated subsets
contradicts the headline.

### C (Point 6) — Wet-to-dry pole contrast, joint uncertainty
Files: `results/analysisC_pole_contrast.csv`,
`results/analysisC_nearwet_month_contributions.csv`,
`results/analysisC_nearwet_month_summary.csv`. Method: the submitted
bootstrap resamples CDPE months; the contrast log RR(wet) − log
RR(dry) is computed **within each replicate** from that replicate's
resampled month list, so both poles of a given month stay together
(the same resampling the paper already uses — no new machinery, the
contrast is simply evaluated per replicate instead of only marginally).

| Hazard | Variant | RR wet | RR dry | Contrast (95% CI) |
|---|---|---|---|---|
| Tornadoes | All 52 months | 2.52 | 0.56 | **4.54 (2.17–19.44)** |
| Tornadoes | Excl. Apr + May 2011 | 2.58 | 0.56 | **4.59 (2.18–17.50)** |
| Hail ≥ 1 in | All 52 months | 1.13 | 0.71 | 1.61 (0.99–4.07) |
| Hail ≥ 1 in | Excl. Apr + May 2011 | 1.16 | 0.71 | 1.64 (0.99–4.17) |

Two facts the reviewer asked for, both double-edged and reported
plainly:

- **The contrast is not a 2011 footprint.** April and May 2011
  supplied only 3 of the 447 near-wet tornado reports, and removing
  those months leaves the contrast unchanged (4.59 vs 4.54).
- **But the near-wet total is concentrated in few months.** Only
  **20 of the 52** CDPE months supplied any near-wet tornado reports.
  September 2004 alone supplied 162 of the 447 (36%); the top three
  months (2004-09: 162, 1998-04: 56, 2004-05: 48) supplied 266 (60%).
  The full per-month table is in
  `analysisC_nearwet_month_contributions.csv`. The contrast interval
  excludes 1 comfortably, but the result rests on a minority of
  months, dominated by one — the response letter should say both
  things, and the S11 pole-stability caution (Step 0h) stands as an
  additional reason for care with the near-dry stratum.

### D (Point 7) — Paired arm comparison under year-block resampling
File: `results/analysisD_paired_yearblock.csv`. Identical to the
submitted paired bootstrap (same frame of 527 outcome months, NB
alphas fixed at the full-frame estimates, both arms refit per
replicate) except the resampling unit is the **year block**: 44
outcome years resampled with replacement, all months of a sampled
year entering together, preserving each month's exposure–outcome
alignment. Differences are log IRR(same-month) − log IRR(lagged):

| Hazard | Difference | Year-block 95% CI | Original month-paired 95% CI |
|---|---|---|---|
| Tornadoes | 0.09 | −0.25 to 0.35 | −0.21 to 0.37 |
| Hail ≥ 1 in | 0.15 | −0.13 to 0.43 | −0.16 to 0.46 |
| Heat-wave cell-days | −0.22 | −0.65 to 0.32 | −0.85 to 0.47 |

Point differences are identical to the submitted values (same
full-frame fits). Every year-block interval still includes zero, and
the intervals are modestly narrower than the month-paired ones (the
heat-wave interval narrows most). The submitted conclusion — the two
arms are not distinguishable — is unchanged under the resampling the
reviewer requested.

### E (smaller point) — Poisson vs negative binomial, same inference
File: `results/analysisE_poisson_vs_nb.csv`. Same-month, aligned
catalog, year-clustered intervals for both families (values match the
archived `glm_results.csv`, which the manuscript's §2.3 references):

| Hazard | Poisson RR (95% CI) | NB RR (95% CI) | Pearson dispersion |
|---|---|---|---|
| Tornadoes | 1.16 (0.86–1.56) | 1.09 (0.79–1.49) | 44.9 |
| Hail ≥ 1 in | 1.02 (0.79–1.33) | 1.12 (0.89–1.41) | 100.7 |
| Heat-wave cell-days | 0.89 (0.57–1.40) | 0.91 (0.60–1.37) | 2043.4 |

The family choice moves point estimates by up to ~0.10 (hail) but no
interval changes side and none excludes 1 under either family; the
substantive conclusion does not depend on the NB choice, which is
what the reviewer wanted readers to be able to see.

---

## Phase 2 (Point 1) — SPC distinct-tornado rerun

### Provenance
- Source: NOAA/NWS Storm Prediction Center, Severe Weather Database
  (compiled from NWS Storm Data), via the SPC Maps, Graphics, and
  Data page (https://www.spc.noaa.gov/wcm/), "Severe Weather
  Database Files (1950-2025)".
- File: `1950-2025_actual_tornadoes.csv` — SPC's description:
  "Single tracks. No state segments or continuing county info
  (e.g. sg="1")". This is the one-row-per-tornado file. The companion
  `1950-2025_all_tornadoes.csv` ("Raw database dump includes all
  state and continuing county segments") was **not** used.
- URL: https://www.spc.noaa.gov/wcm/data/1950-2025_actual_tornadoes.csv
- Retrieved: 2026-11-29. Size: 9,023,445 bytes. MD5:
  `70155da9280c9a73cc84819ee74c6caf`. Local copy:
  `tac/revision-2026-11/data/1950-2025_actual_tornadoes.csv`.
  Machine-readable record: `results/phase2_provenance.json`.

### Build and cross-check
- File rows: 73,458 (1950–2025); 50,087 fall in 1980–2023. Every
  1980–2023 row has sg = 1 (single track), confirming one row per
  tornado; (yr, om) pairs are duplicated for only 3 of 50,087 rows,
  and rows were counted exactly as SPC publishes them.
- Domain and period mirror the manuscript: begin coordinates
  (slat/slon) inside 25–50 N, 125–66 W; begin month from yr/mo.
  All 1980–2023 rows carry begin coordinates (0 missing), so the
  manuscript's county-centroid fallback was never needed; 96 rows
  fall outside the box (the file now includes AK/HI/PR records).
  All F/EF ratings counted, including mag = −9 (unknown), matching
  the manuscript's all-reports primary metric. Two months have zero
  in-domain distinct tornadoes and enter as zeros.
- **Totals: 49,991 distinct tornadoes (SPC, 1980–2023, domain)
  against the manuscript's 54,607 Storm Events segment entries** —
  a ratio of 0.915; segmentation inflates the counted total by
  9.2%. Monthly series: `results/phase2_spc_monthly_distinct.csv`.

### Side-by-side refit (primary NB specification, unchanged)
File: `results/phase2_distinct_vs_segments.csv`.

| Outcome | Timing | NB RR (95% CI) |
|---|---|---|
| Storm Events entries (segments) | Same-month | 1.09 (0.79–1.49) |
| SPC distinct tornadoes | Same-month | **1.14 (0.85–1.53)** |
| Storm Events entries (segments) | Lagged | 1.00 (0.79–1.25) |
| SPC distinct tornadoes | Lagged | **0.98 (0.79–1.22)** |

The distinct-tornado estimate is, if anything, slightly larger than
the segment-count estimate, with a similar interval; the lagged
estimates agree to two decimals. Segment counting does not drive the
headline result in either direction — this settles Point 1's
practical question in the form the reviewer requested.

---

## File inventory (all in `tac/revision-2026-11/`)

Code: `code/common.py` (validated model replication),
`code/phase1_analyses.py` (A, B, D, E), `code/phase1_pole_contrast.py`
(C), `code/phase2_spc.py` (Phase 2). Rerun: `bash run_all.sh`.
Data: `data/1950-2025_actual_tornadoes.csv` (SPC, provenance above).

Results:
- `analysisA_catalog_primary_nb.csv` — both catalogs × both timings × 3 hazards
- `analysisB_era_step.csv` — era-step sensitivity
- `analysisB_secondary_tornado_outcomes.csv` — F/EF1+, F/EF2+ fits
- `analysisC_pole_contrast.csv` — wet-to-dry contrasts
- `analysisC_nearwet_month_contributions.csv` — per-month near-wet/near-dry reports
- `analysisC_nearwet_month_summary.csv` — distinct-month summary (20 months; total 447)
- `analysisD_paired_yearblock.csv` — year-block paired differences beside originals
- `analysisE_poisson_vs_nb.csv` — family comparison
- `phase2_spc_monthly_distinct.csv` — monthly distinct-tornado series (528 months)
- `phase2_distinct_vs_segments.csv` — side-by-side refits
- `phase2_provenance.json` — SPC provenance + build diagnostics

## Blockers and notes

- **No blockers.** Every requested on-disk analysis was reproduced
  and run; no fit had to be approximated.
- The raw Storm Events yearly details files are no longer on disk
  (`cdpe-hazards-aas/data/raw/` is absent), so `code/35` cannot be
  re-executed from raw today. This does not affect any result here:
  Phase 1 uses the frozen derived series (`design_monthly.csv`,
  `monthly_series_all.csv`, `monthly_cell_counts.csv`), whose totals
  assert exactly against the manuscript (54,607 / 229,650 / 379,430;
  25,533 / 7,958), and the pole-relative rebuild from the saved cell
  grid reproduces the archived Table 3 values to <1e-9.
- Remaining revision work outside this phase's scope: Point 2
  (Thom 1963; Elsner & Widen 2014 — citation/context additions, not
  yet verified for the reference list) and Point 3 / Point 7 wording
  (abstract and prose changes: report the intervals plainly, drop the
  "bound" framing, move the MDES/power statement to the supplement,
  replace "does not survive lagging"). The numbers those edits need
  are all in the tables above.
