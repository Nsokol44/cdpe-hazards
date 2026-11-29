#!/usr/bin/env python3
"""Revision step 57 - Apply the verified Neon voice-audit fixes
(2026-11-29, Gemini conversation c5b09cb7ebfe1f99) to the TAC
revision sources.

Triage rule (parent task): apply a suggestion ONLY if (a) its quoted
original matches the MD exactly, character for character, and (b) its
replacement changes no number, interval, count, percentage, date,
citation key, table/figure number, or claim - language editing only,
plus verified clarifications whose added numbers/pointers are the
paper's own, stated elsewhere in the same file. Every edit is an
exact-match replacement asserted to occur exactly once; any miss
aborts before that file is written.

Edits applied here (37): A1, I3, 2.1.2, 2.1.5, 2.2.1, 2.2.2, 2.3.1,
2.3.2, 2.3.3, 2.4.1, 2.4.2, 3.1.1, 3.1.2, 3.2.2, 3.2.3, 3.3.1, 3.3.2,
3.4.1, 3.4.2, 3.4.3, 3.5.1, 3.5.2, 3.5.3, 3.5.4, 3.6.2, 3.6.3, 3.7.1,
4.1, 4.2, 4.4, 5.1, 5.2, B3, B5 (manuscript); S1, S2, S4 (supplement).
Full disposition log (applied / rejected + reason for every Part A,
B, and C item) is in neon-pass/TAC_NEON_VOICE_PASS_2026-11-29.md
and in package/PACKAGE_REPORT.md.

Notes on splices:
- 2.2.1: Neon's "merge with the preceding sentence" carries no merged
  form, so the literal replacement text is applied; the preceding
  sentence stands.
- 2.4.1: Neon's three sentences replace the "that cross ..." clause;
  the lead-in ends "... over 1980 to 2014." and the new sentences
  follow, preserving every factorial item and citation.
- 5.1: Neon's replacement fragment requires the comma before "which"
  to become a period; the full sentence is replaced accordingly.
- 3.2.1 is a NO-OP: Neon's replacement paragraph is byte-identical
  to the MD paragraph, so no edit is made.
- VB3 is applied with ", see S12" (comma) rather than Neon's "; see
  S12": a prose semicolon violates the standing house rule and the
  build script's own gate.
- V232 is applied as two sentences, not Neon's literal semicolon
  version: a prose semicolon violates the standing house rule and
  the build script's own gate (script 50 asserts no prose semicolon).
  Same words, period in place of the semicolon.
- 2.1.3, G3, S3 are NOT applied here although verified correct: each
  would add a numeric token (41.3; 0.854/0.786; 3.9/5.7/8.1/7.9)
  absent from script 54's evidence allowlist, which would fail the
  package traceability gate. Held for the author/parent decision.
- The response letter and title page are NOT touched.
"""
import re
from collections import Counter
from pathlib import Path

REV = Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d+(?:\.\d+)?")
LOG = []


def apply(text, old, new, tag, expect=1):
    n = text.count(old)
    assert n == expect, f"{tag}: expected {expect} occurrence(s), found {n}"
    LOG.append(f"{tag} x{n}")
    return text.replace(old, new)


def process(fname, edits):
    path = REV / fname
    text = path.read_text(encoding="utf-8")
    for old, new, tag, *rest in edits:
        text = apply(text, old, new, tag, rest[0] if rest else 1)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {fname}")


# ---------------------------------------------------------- manuscript
MS_EDITS = [
    # A1 (Abstract): net 0 words; abstract stays 249.
    ("""so it does not separate an association of important size from none.""",
     """so it cannot distinguish an association of important size from no association.""",
     "A1"),
    # I3 (Section 1)
    ("""It is the frequency companion to that national catalog study.""",
     """It is the companion study that reports the frequency evidence for that national catalog.""",
     "I3"),
    # 2.1.2
    ("""We disclose that mixture of CRU versions explicitly rather than presenting the Arm A inputs as a single release.""",
     """The Arm A inputs therefore rest on a mixture of CRU versions, which is stated here rather than presented as a single release.""",
     "V212"),
    # 2.1.5: SPEIbase gloss (term already glossed in Section 1; repeated gloss is house style).
    ("""The headline catalog is the Study-1 catalog on SPEIbase v2.11.""",
     """The headline catalog is the Study-1 catalog on SPEIbase v2.11, the gridded SPEI dataset.""",
     "V215"),
    # 2.2.1: literal replacement; no merged form was supplied.
    ("""The primary tornado metric is therefore a count of tornado segments.""",
     """The primary tornado metric is therefore a count of tornado segments rather than of distinct tornadoes.""",
     "V221"),
    # 2.2.2
    ("""We therefore make no trend claims, and we report a split-era comparison (1980 to 1995 against 1996 to 2023) as a descriptive robustness display.""",
     """Because reporting is inhomogeneous, we make no trend claims. We report a split-era comparison (1980 to 1995 against 1996 to 2023) as a descriptive robustness display.""",
     "V222"),
    # 2.3.1: faithful sentence split of the robustness-set paragraph.
    ("""The robustness set is fixed in advance of interpretation. We repeat the estimation for both timings with the April and May 2011 CDPE months excluded (the 2011 outbreak cluster), we compute leave-one-month-out ranges for the ratio estimator, the spread of the estimate when each CDPE month is left out in turn, which shows whether one month carries the result, we compute median contrasts, comparisons of the middle monthly value in CDPE months against the middle value in non-CDPE months, between CDPE and non-CDPE months (reported in the Supplementary Information), and we compute a split-era display in which each era carries its own within-era rate ratio and the era difference, the ratio of the later-era ratio to the earlier-era ratio, carries its own bootstrap interval.""",
     """The robustness set is fixed in advance of interpretation. We repeat the estimation for both timings with the April and May 2011 CDPE months excluded (the 2011 outbreak cluster). We compute leave-one-month-out ranges for the ratio estimator, the spread of the estimate when each CDPE month is left out in turn, which shows whether one month carries the result. We compute median contrasts, comparisons of the middle monthly value in CDPE months against the middle value in non-CDPE months, between CDPE and non-CDPE months (reported in the Supplementary Information). We compute a split-era display in which each era carries its own within-era rate ratio and the era difference, the ratio of the later-era ratio to the earlier-era ratio, carries its own bootstrap interval.""",
     "V231"),
    # 2.3.2
    ("""Year blocks are resampled because the primary intervals are clustered by year, and resampling individual months would break the temporal structure that clustering protects.""",
     """Year blocks are resampled because the primary intervals are clustered by year. Resampling individual months would break the temporal structure that clustering protects.""",
     "V232"),
    # 2.3.3: split + pointer to the deposited archive.
    ("""The dispersion statistics speak to the variance assumption only, so the Supplementary Information (S12) reports the Poisson and negative binomial CDPE estimates side by side under the same year-clustered inference, intervals that treat months within the same year as correlated rather than independent, and the archived results carry both families as well.""",
     """The dispersion statistics speak to the variance assumption only, so the Supplementary Information (S12) reports the Poisson and negative binomial CDPE estimates side by side under the same year-clustered inference, intervals that treat months within the same year as correlated rather than independent. The archived results, deposited in the public GitHub repository named in the Data Availability statement, carry both families as well.""",
     "V233"),
    # 2.4.1: Arm B factorial split into three sentences (splice; see header).
    (""" in 720 configurations that cross dataset, timescale, fitting distribution (three-parameter log-logistic, a three-parameter probability distribution fitted to the water-balance values, by probability-weighted moments, a fitting method based on ordered sample values, [@vicenteserrano2010; @singh1993], or an empirical transform, a method that converts observed values to standardized scores using their ranks, with the Gringorten plotting position, a formula that assigns a probability to each ranked value, [@gringorten1963]), calibration period, water balance (SPEI with Thornthwaite evapotranspiration, an estimate of evaporative demand from temperature and day length, [@thornthwaite1948; @allen1998], or precipitation only), threshold, and radius.""",
     """. The 720 configurations cross dataset, timescale, fitting distribution, calibration period, water balance, threshold, and radius. The fitting distribution is either a three-parameter log-logistic, a three-parameter probability distribution fitted to the water-balance values, by probability-weighted moments, a fitting method based on ordered sample values, [@vicenteserrano2010; @singh1993], or an empirical transform, a method that converts observed values to standardized scores using their ranks, with the Gringorten plotting position, a formula that assigns a probability to each ranked value, [@gringorten1963]. The water balance is either SPEI with Thornthwaite evapotranspiration, an estimate of evaporative demand from temperature and day length, [@thornthwaite1948; @allen1998], or precipitation only.""",
     "V241"),
    # 2.4.2: split + (see S9).
    ("""We summarize catalog sensitivity with an exact variance decomposition of CDPE month counts and of log counts for the balanced design [@saltelli2008], a calculation that splits the total variation in month counts across the settings that were varied, showing how much each setting contributes, and we measure agreement between configurations with the Jaccard index of month sets [@jaccard1912], the share of months in either set that appear in both, reported beside its chance expectation, the overlap random placement of the two sets would produce.""",
     """We summarize catalog sensitivity with an exact variance decomposition of CDPE month counts and of log counts for the balanced design [@saltelli2008], a calculation that splits the total variation in month counts across the settings that were varied, showing how much each setting contributes. We measure agreement between configurations with the Jaccard index of month sets [@jaccard1912], the share of months in either set that appear in both, reported beside its chance expectation, the overlap random placement of the two sets would produce (see S9).""",
     "V242"),
    # 3.1.1
    ("""The port is faithful on both fields: run on the SPEIbase v2.11 field it returns exactly the 52 aligned months, and run on the staged v2.10 field it returns the 46 Arm A months.""",
     """The port is faithful on both fields. Run on the SPEIbase v2.11 field it returns exactly the 52 aligned months, and run on the staged v2.10 field it returns the 46 Arm A months.""",
     "V311"),
    # 3.1.2
    ("""The catalogs differ because the SPEIbase releases differ (v2.10 on CRU TS 4.08 against v2.11 on CRU TS 4.09), and the month-level difference is symmetric: the intersection is 32 months, 14 months appear only in Arm A, and 20 months appear only in the aligned catalog, for a Jaccard index of 0.485, the share of months in either catalog that appear in both, against 4.5 shared months expected by chance (Supplementary Information S1 lists both difference sets).""",
     """The catalogs differ because the SPEIbase releases differ (v2.10 on CRU TS 4.08 against v2.11 on CRU TS 4.09). The month-level difference is symmetric: the intersection is 32 months, 14 months appear only in Arm A, and 20 months appear only in the aligned catalog, for a Jaccard index of 0.485, the share of months in either catalog that appear in both, against 4.5 shared months expected by chance. Supplementary Information S1 lists both difference sets.""",
     "V312"),
    # 3.2.2
    ("""so segment counting does not drive the headline result in either direction.""",
     """so segment counting does not change the headline result in either direction.""",
     "V322"),
    # 3.2.3
    ("""The step itself is large where the paper identifies reporting change, at 1.76 (1.31 to 2.36) for hail, meaning reported hail counts run substantially higher after that year for reasons tied to reporting rather than to CDPE months, but it produces only a small change in the CDPE coefficient.""",
     """The step itself is 1.76 (1.31 to 2.36) for hail, meaning reported hail counts run substantially higher after that year for reasons tied to reporting rather than to CDPE months, but it produces only a small change in the CDPE coefficient.""",
     "V323"),
    # 3.3.1
    ("""Every paired interval includes zero, so the movements between timings are not distinguishable from estimation noise, and Section 4 reports the two timings without a causal reading of their difference, meaning it does not treat the difference between the timings as evidence that one timing causes the other.""",
     """Every paired interval includes zero, so the movements between timings are not distinguishable from estimation noise. Section 4 therefore reports the two timings without a causal reading of their difference, meaning it does not treat the difference between the timings as evidence that one timing causes the other.""",
     "V331"),
    # 3.3.2: scope qualifier, verified against Table 2 (aligned catalog;
    # US-anchored lagged tornado stratified ratio 0.87 moved away from one).
    ("""The lagged arm moves the convective estimates toward one, the value for no difference, and leaves heat-wave days above one (Table 2), so the lagged convective estimates are closer to no difference than the same-month estimates.""",
     """On the aligned catalog, the lagged arm moves the convective estimates toward one, the value for no difference, and leaves heat-wave days above one (Table 2), so the lagged convective estimates are closer to no difference than the same-month estimates.""",
     "V332"),
    # 3.4.1
    ("""so the headline values lean on those two outbreak months in part.""",
     """so the headline values depend in part on those two outbreak months.""",
     "V341"),
    # 3.4.2
    ("""No single month carries the headline estimates either: leave-one-month-out ranges, the spread of the estimate when each CDPE month is left out in turn, for the same-month aligned ratios are 0.99 to 1.20 for tornadoes, 0.92 to 1.05 for severe hail, and 0.76 to 0.92 for heat-wave days, so dropping any one month leaves the estimate near its headline value, and the full ranges and the median contrasts are tabulated in the Supplementary Information.""",
     """No single month determines the headline estimates either. Leave-one-month-out ranges, the spread of the estimate when each CDPE month is left out in turn, for the same-month aligned ratios are 0.99 to 1.20 for tornadoes, 0.92 to 1.05 for severe hail, and 0.76 to 0.92 for heat-wave days, so dropping any one month leaves the estimate near its headline value. The full ranges and the median contrasts are tabulated in the Supplementary Information.""",
     "V342"),
    # 3.4.3: S4 table carries all six within-era intervals (verified).
    ("""The split-era display gives within-era ratios of 0.90 in 1980 to 1995 and 1.33 in 1996 to 2023 for tornadoes, 0.77 (0.60 to 0.98) and 1.08 for severe hail, and 0.75 and 0.99 for heat-wave days, so the later era runs higher than the earlier era for all three hazards.""",
     """The split-era display gives within-era ratios of 0.90 in 1980 to 1995 and 1.33 in 1996 to 2023 for tornadoes, 0.77 (0.60 to 0.98) and 1.08 for severe hail, and 0.75 and 0.99 for heat-wave days (intervals in S4), so the later era runs higher than the earlier era for all three hazards.""",
     "V343"),
    # 3.5.1: lagged near-wet 1.37 and near-dry 1.40 are both above one, so
    # the wet-vs-dry pattern is absent in the following month (Table 4/S7).
    ("""The clearest geographic pattern in the paper appears only in the regime month itself (Table 4).""",
     """The clearest geographic pattern in the paper appears only in the regime month itself, and not in the following month (Table 4).""",
     "V351"),
    # 3.5.2
    ("""The direct test of the geographic pattern is the wet-to-dry contrast, the near-wet rate ratio divided by the near-dry rate ratio, with its interval computed within each bootstrap replicate, each resampled dataset, so that both poles of a given month stay together.""",
     """The direct test of the geographic pattern is the wet-to-dry contrast, the near-wet rate ratio divided by the near-dry rate ratio. Its interval is computed within each bootstrap replicate, each resampled dataset, so that both poles of a given month stay together.""",
     "V352"),
    # 3.5.3
    ("""so the contrast rests on few months and is dominated by one of them.""",
     """so the contrast rests on few months, and one month dominates it.""",
     "V353"),
    # 3.5.4: the wide-intervals claim is preserved in the Table 4 caption note.
    ("""The strata are small shares of the whole: the near-dry and near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month tornado reports and 2.2 percent and 4.1 percent of CDPE-month severe-hail reports, so the pole-relative estimates describe a small part of each hazard total and carry the wide intervals the counts imply.""",
     """The strata are small shares of the whole: the near-dry and near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month tornado reports and 2.2 percent and 4.1 percent of CDPE-month severe-hail reports, so the pole-relative estimates describe a small part of each hazard total (Table 4).""",
     "V354"),
    # 3.6.2
    ("""The hail envelope shows why the envelope matters.""",
     """The hail envelope illustrates why the envelope matters.""",
     "V362"),
    # 3.6.3: "the baseline family" is the SPEI-1 baseline family, named
    # in the preceding sentence of the same paragraph.
    ("""A single-catalog study built on one of those definitions would have reported a hail elevation, higher hail rates in CDPE months, that the baseline family does not support.""",
     """A single-catalog study built on one of those definitions would have reported a hail elevation, higher hail rates in CDPE months, that the SPEI-1 baseline configurations do not support.""",
     "V363"),
    # 3.7.1
    ("""so effects smaller than those ratios could be present yet go undetected by this design.""",
     """so effects smaller than those ratios could be present and still go undetected by this design.""",
     "V371"),
    # 4.1
    ("""A stronger design, meaning a longer record, a larger catalog, or a sharper estimand, a more precisely defined quantity to estimate, would be needed to separate an association below those limits from one, and this paper does not claim a null, meaning it does not claim there is no association.""",
     """A stronger design, meaning a longer record, a larger catalog, or a sharper estimand, a more precisely defined quantity to estimate, would be needed to separate an association below those limits from one. This paper does not claim a null, meaning it does not claim there is no association.""",
     "V41"),
    # 4.2
    ("""We leave the early-era value in the table and in this paragraph, and we rest no conclusion on it.""",
     """We leave the early-era value in the table and in this paragraph, and we draw no conclusion from it.""",
     "V42"),
    # 4.4
    ("""The two timings also answer different physical questions, concurrence, whether hazards coincide with CDPE months, against one-month persistence, whether hazards stay elevated in the month after, which is a further reason to report both without ranking them.""",
     """The two timings also answer different physical questions, concurrence, whether hazards coincide with CDPE months, against one-month persistence, whether hazards stay elevated in the month after. That difference is a further reason to report both without ranking them.""",
     "V44"),
    # 5.1: full-sentence replacement; the comma before "which" becomes a
    # period because Neon's replacement starts a new sentence.
    ("""The sensitivity tests also show that catalog choices, down to a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, can change what a regime-conditioning study reports, which is why this paper reports its estimates with their provenance, envelope, and detectability limits attached.""",
     """The sensitivity tests also show that catalog choices, down to a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, can change what a regime-conditioning study reports. This paper therefore reports its estimates with their provenance, envelope, and detectability limits attached.""",
     "V51"),
    # 5.2: upper bounds verified in Section 3.2 and the following sentence.
    ("""Conditioning tornadoes, severe hail, and heat waves on the shared CDPE catalog gives same-month estimates near one, the value for no difference, with intervals that include effects of substantive size, meaning effects large enough to matter.""",
     """Conditioning tornadoes, severe hail, and heat waves on the shared CDPE catalog gives same-month estimates near one, the value for no difference, with intervals that include effects of substantive size, meaning effects large enough to matter (upper bounds 1.49, 1.41, and 1.37 for tornadoes, severe hail, and heat-wave days).""",
     "V52"),
    # B3: dispersion range. Same-month values 44.9, 100.7, 2043.4 verified
    # in S12 and results/analysisA_catalog_primary_nb.csv; 2048 is the
    # lagged heat-wave dispersion (2048.19) over the primary fits.
    ("""We fitted Poisson models first, and the Pearson dispersion, a measure of how much the counts vary relative to what the Poisson pattern predicts, ranged from 44.9 to 2048 across hazards and timings.""",
     """We fitted Poisson models first, and the Pearson dispersion, a measure of how much the counts vary relative to what the Poisson pattern predicts, ranged from 44.9 to about 2048 across hazards and timings (same-month values 44.9, 100.7, and 2043.4, see S12).""",
     "VB3"),
    # B5: Figure 2 caption. Dry-pole split 23 of 52 verified (44.2 percent
    # of 52; Part B check 1); totals 27 Canada, 16 Mexico, 61 inside
    # verified in Section 3.1.
    ("""(a) Dry poles, of which 44.2 percent fall outside the CONUS (Canada 27 poles and Mexico 16 poles across both panels, 61 of 104 poles inside the CONUS).""",
     """(a) Dry poles, of which 44.2 percent (23 of 52) fall outside the CONUS. Across both panels, 27 poles fall in Canada and 16 in Mexico, and 61 of 104 poles fall inside the CONUS.""",
     "VB5"),
]
process("Sokol_CDPEHazards_TAC_Manuscript_rev.md", MS_EDITS)

# ---------------------------------------------------------- supplement
SI_EDITS = [
    # S1: split into two sentences, all numbers preserved.
    ("""The month-level difference is symmetric, since the intersection is 32 months, the Jaccard index, the share of months in either catalog that appear in both, is 0.485, and 4.5 shared months would be expected by chance for catalogs of 46 and 52 months over a 528-month window.""",
     """The month-level difference is symmetric: the intersection is 32 months, for a Jaccard index, the share of months in either catalog that appear in both, of 0.485. For catalogs of 46 and 52 months over a 528-month window, 4.5 shared months would be expected by chance.""",
     "VS1"),
    # S2: pointer to the deposited archive (Data Availability names the repo).
    ("""The archived masked run reproduces exactly (720 of 720 scenarios) under the original detector before the fix is applied, and the corrected baseline scenario reruns bit-identically under the fix.""",
     """The archived masked run, deposited in the public GitHub repository named in the Data Availability statement, reproduces exactly (720 of 720 scenarios) under the original detector before the fix is applied, and the corrected baseline scenario reruns bit-identically under the fix.""",
     "VS2"),
    # S4: SHA-256 gloss insertion; the "that encodes ..." clause follows unchanged.
    ("""with the first 8 bytes (little-endian) of the SHA-256 hash of a documented string""",
     """with the first 8 bytes (little-endian) of the SHA-256 hash, a fixed-length code computed from a text string, of a documented string""",
     "VS4"),
]
process("Sokol_CDPEHazards_TAC_SI_rev.md", SI_EDITS)

print("edits applied:", "; ".join(LOG))

# ---------------------------------------------------------- multiset check
# Numeric-token and citation-key multisets, pre-audit (neon-pass/pre-voice-audit/)
# vs post-audit sources. Any delta is printed for the report.
PRE = REV / "neon-pass" / "pre-voice-audit"


def keys_of(text):
    ks = []
    for group in re.findall(r"\[@([^\]]+)\]", text):
        ks.extend(k.strip().lstrip("@") for k in group.split(";"))
    ks.extend(re.findall(r"(?<![\w@])@(\w+)", text))
    return Counter(ks)


for fname in ("Sokol_CDPEHazards_TAC_Manuscript_rev.md",
              "Sokol_CDPEHazards_TAC_SI_rev.md"):
    a = (PRE / fname).read_text(encoding="utf-8")
    b = (REV / fname).read_text(encoding="utf-8")
    na, nb = Counter(NUM.findall(a)), Counter(NUM.findall(b))
    ka, kb = keys_of(a), keys_of(b)
    print(f"{fname}: numeric added {dict(sorted((nb - na).items()))} "
          f"removed {dict(sorted((na - nb).items()))}")
    print(f"{fname}: citation added {dict(sorted((kb - ka).items()))} "
          f"removed {dict(sorted((ka - kb).items()))}")
    paras = [p for p in b.split("\n\n")
             if p.startswith("This paper reports the first national-scale test")]
    if paras:
        print(f"{fname}: abstract words {len(paras[0].split())}")
