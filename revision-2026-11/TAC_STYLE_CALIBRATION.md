# TAC Style Calibration — CDPE Hazards Revision

**Date:** 2026-11-29
**Manuscript judged:** `Sokol_CDPEHazards_TAC_Manuscript_rev.md`, post-Discussion-enrichment state.
Manuscript DOCX MD5 `5aac720ac0859d22f37944e9b21aa75c`; §4 carries 10 citation instances; references 40; abstract 249 words.
**Status: calibration + proposal ONLY.** No manuscript, SI, letter, title-page, or bib file was edited in this pass.
Nothing goes to SNAPP; nothing is submitted anywhere. Nick approves adjustments before any are applied.

**Comparators (all *Theoretical and Applied Climatology*, open full text, read in full):**

1. Argentina heatwaves — "Assessing Argentina's heatwave dynamics (1950–2022)", DOI 10.1007/s00704-024-04915-9 (Springer full text, 690 lines).
2. Zittis et al. (2023) — "Emerging extreme heat conditions as part of the new climate normal", DOI 10.1007/s00704-023-04605-y (full PDF, 1036 lines). Note: no separate Discussion section; its §4 is "Summary and conclusions".
3. Potopová et al. (2021) — "The compound nature of soil temperature anomalies at various depths in the Czech Republic", DOI 10.1007/s00704-021-03787-7 (ResearchGate page: abstract + start of Introduction only; Discussion/Results not retrievable — see §7).

Moore et al. 2024 TAC (DOI 10.1007/s00704-024-04960-4) was NOT used: paywalled on Springer, abstract + references only.

**Method.** Our manuscript measured with `code/60_style_measure.py` (sentence splitter protects abbreviations U.S./et al./Fig./etc.; `[@...]` citations stripped before word counts). Comparators measured the same way where full text was available. Projected effect of the proposed adjustments computed by `code/61_simulate_style_adjustments.py`, which applies the exact before/after wordings of Adjustments 1–5 and 8 to a copy (written to `/tmp` only) and re-measures. All 38 simulated replacements matched exactly once. Quotes in this report are verbatim from the files/pages as read on 2026-11-29.

**How to use this report.** §1 is the numbers. §2 is the divergences, each with a quoted example from our manuscript and the comparator. §3 is what already fits. §4 is the numbered adjustment list with exact before/after wording — this is the only part that becomes edits, and only after Nick approves. §5 is the projected effect. §6 is what not to change. §7 is incidental findings and what could not be measured.

---

## 1. Measured stats, side by side

### 1.1 Sentence length (script 60 counts; see note)

| | Ours | Argentina Intro | Argentina Disc. | Zittis §4 | Zittis abstract | Potopová abstract |
|---|---|---|---|---|---|---|
| Sentences | 356 | 87 | 73 | 21 | 8 | 11 |
| Words | 10,966 | 2,218 | 1,780 | 561 | 182 | 243 |
| Mean words/sentence | **30.8** | 25.5 | **24.4** | **26.7** | 22.8 | 22.1 |
| Median | 28 | ~25 | ~25 | 25 | — | 18 |
| 90th percentile | 56 | — | ~34 | — | — | — |
| Max | 96 | 58 | 58 | 60 | 37 | 39 |
| Sentences > 40 words | **92 (26%)** | 5 (5.7%) | 2 (2.7%) | 2 (9.5%) | 0 | 0 |

Note: script 60 counts figure/table captions and table notes as sentences, which pulls our means *down* (captions are short). The prose-only figures are worse: body-prose mean **34.2**, p90 58, >40-word share **31.3%**, 21 sentences over 60 words. See §5 for the prose-only projection.

Per-section (ours, script 60):

| Section | Sentences | Words | Mean | Median | p90 | Max | > 40 w |
|---|---|---|---|---|---|---|---|
| §1 Introduction | 35 | 1,009 | 28.8 | 27 | 51 | 96 | 4 (11%) |
| §2 Data and methods | 89 | 3,014 | 33.9 | 31 | 58 | 93 | 29 (33%) |
| §3 Results | 134 | 4,174 | 31.1 | 27.5 | 56 | 95 | 38 (28%) |
| §4 Discussion | 63 | 2,005 | 31.8 | 29 | 55 | 88 | 16 (25%) |
| §5 Conclusions | 6 | 235 | 39.2 | 38.5 | — | 67 | 3 (50%) |
| Abstract | 10 | 249 | 24.9 | — | — | 38 | 0 |

### 1.2 Paragraph architecture

| | Ours §4 | Argentina Disc. | Zittis §4 |
|---|---|---|---|
| Paragraphs | 8 | 15 | 6 |
| Mean sentences/paragraph | **7.88** | 4.87 | 3.5 |
| Mean words/paragraph | 251 | 119 | 94 |
| Longest paragraph | **431 words / 11 sents (P4)** | 176 words | ~140 words |
| Paragraphs with 0 citations | 2 of 8 (P6, P8) | 4 of 15 | 2 of 6 |

Our §4 paragraphs (words, citations stripped): P1 221, P2 305, P3 257, P4 431, P5 278, P6 162, P7 153, P8 198.
Our §5: 1 paragraph, 235 words, 6 sentences. Argentina §5 Conclusions: 5 paragraphs, 16 sentences, ~330 words, mean ~20 words/sentence.

### 1.3 Hedging (narrow list: suggest/may/might/likely/probably/possibly/perhaps/appear/seem/could/indicate/imply/consistent with/plausible)

| | Ours §1 | Ours §2 | Ours §3 | Ours §4 | Ours §5 | Argentina Disc. | Zittis §4 |
|---|---|---|---|---|---|---|---|
| Hedges per 1,000 words | 2.0 | 2.3 | 3.4 | **0.5** | 0 | 3.9 | 8.9 |

Our §4 contains exactly one narrow-list hedge in 2,005 words ("could not be obtained", §4 P6, a statement about missing files, not a scientific hedge).

### 1.4 First person

| | Ours total | Ours §2 | Ours §4 | Argentina Disc. | Zittis §4 |
|---|---|---|---|---|---|
| "we" | 30 | 20 | 5 | ~15 tokens | ~8 tokens |
| per 1,000 words | 2.7 | 6.6 | 2.5 | ~8.4 | 14.3 |
| "our" | 2 | 0 | 0 | — | — |
| "I" | 0 | 0 | 0 | 0 | 0 |

Our "us" count of 10 is an artifact: all ten are the abbreviation "US". Sentence-initial "We" is a drumbeat in our Methods (~20 instances).

### 1.5 Discussion citation density and framing

| | Ours §4 | Argentina Disc. | Zittis §4 |
|---|---|---|---|
| Citation groups | 10 | ~28 | 4 |
| Groups per paragraph | 1.25 | 1.87 | 0.67 |
| Agreement verbs (agree/consistent/align/concur) in the section | **0** | 6+ | 3 |
| Narrative citations ("Author et al. (year) show…") | 0 in §4 (12 in the whole manuscript, all outside §4) | routine | routine |

### 1.6 Colons

| | Ours §§1–5 | Argentina | Zittis |
|---|---|---|---|
| Prose claim-colon sentences ("Claim: restatement") | **19** | 0 | ~0 |
| List-introducing colons ("three phases: El Niño, La Niña, and a neutral phase") | 0 | 2 (both in the Introduction) | 0 |

### 1.7 Abstract

| | Ours | Zittis | Potopová |
|---|---|---|---|
| Words / sentences | 249 / 10 | 182 / 8 | 243 / 11 |
| Mean words/sentence | 24.9 | 22.8 | 22.1 |
| Max sentence | 38 | 37 | 39 |
| Structure | context → study → results (6 numeric results with intervals) | context → "In the present study, we…" → methods → results | context → methods → results |

Argentina's abstract was not rendered in the Springer HTML fetch (unmeasured — do not claim anything about it).

---

## 2. Divergences

### D1. Body sentences run ~5 words longer than the comparators', with a heavy long tail

Ours: mean 30.8 (prose-only 34.2), p90 56, 26% of sentences over 40 words, 21 sentences over 60 words, max 96.
Comparators: Discussion/closing-section means 24.4–26.7, p90 ~34, 2.7–9.5% over 40 words, max 58–60.

The gap is concentrated in the body, not the abstract (ours 24.9 vs 22.1–22.8 — a match). It is also not evenly spread: §2 Methods is the longest section (mean 33.9, 33% over 40 words) and §5 Conclusions the longest per sentence (mean 39.2).

Ours, §1 (96 words, the longest sentence in the paper):

> "What the analysis does depend on is the catalog, and every CDPE catalog is the output of a chain of analyst choices, including the index product and its release, the accumulation timescale, the number of months the index sums over, the fitting distribution, the calibration period, the years used to fit the standardized distribution, the treatment of evaporative demand, the detection threshold and buffer radius, the SPEI value a cell must pass and the size of the circle drawn around each pole, and whether computed fields are masked to land, that is, restricted to land cells."

Argentina, Introduction (a list sentence of the same kind, 31 words):

> "In general, El Niño episodes reverse the Walker Circulation and reach its maximum intensity during the period from November to January to decline in the first half of the following year."

Cause: the length is largely the price of Nick's own in-line jargon-gloss rule — every technical term carries an appositive gloss ("the SPEI value a cell must pass and the size of the circle drawn around each pole", "the scale of the logarithm of the counts", "the rule that picks one pole when several cells tie for driest or wettest"). The comparators define a term once (parenthetical or appositive at first use) and then use the short form. The fix is to split sentences at gloss boundaries, never to drop glosses (see §6).

Fix: Adjustments 1–4 and 8 (§5).

### D2. The claim–colon–restate construction: 19 instances in ours, ~0 in the comparators

Ours uses the colon to join a claim to its restatement or elaboration, 19 times across §§1–5 (verified by scan of the current file). The comparators use colons only to introduce lists.

Ours, §2:

> "The negative binomial is the established distribution for tornado counts: @thom1963 documented a negative binomial distribution for annual tornado counts in Iowa, and @elsnerwiden2014 used negative binomial regression to relate seasonal tornado counts in the central Great Plains to climate predictors."

Ours, §3:

> "What the fitted model excludes is read from its intervals: the 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded."

Argentina, Introduction (its only colon uses — both list-introducing):

> "ENSO consists of three phases: El Niño, La Niña, and a neutral phase."
> "…who conducted a study on climate extreme indices over South America using two different periods: 1950–2010 and 1969–2009."

This is the same construction the Physical Geography calibration flagged (its Adjustment 7, approved by Nick). The fix is mechanical: full stop in place of the colon, with a subject supplied from the first clause where the second clause needs one.

Fix: Adjustment 5 (18 instances) plus Adjustment 4 (the §4 lagged sentence, whose split removes its colon).

### D3. The Discussion states findings against the literature but never says so — no agreement framing, and citations are parenthetical only

Our §4 now carries 10 citation groups (density 1.25/paragraph — fine; Argentina 1.87, Zittis 0.67), but it contains **zero** genuine instances of "agree", "consistent", "align", or "concur" (verified by grep on the current file; the only hits are "concurrence" as a noun and "aligned" as part of "aligned catalog"). The citations sit as factual statements with parenthetical references. The comparators frame the same move explicitly, with the authors as subjects:

Argentina, Discussion:

> "This is consistent with other authors who have noted intense warming in the arid diagonal (Skansi et al. 2013; Balmaceda-Huarte et al. 2021)."
> "Similar to our findings, several authors have detected reductions in temperatures in the Central region of Argentina."
> "This aligns with Rusticucci et al. (2017), who showed that El Niño events impact extreme temperatures, favoring warmer nights during winter in the Centre and north of the country."
> "Our findings confirm this and shows difference in these impacts related to the different regions of the country."

Zittis, §4:

> "These findings agree with previous model-based studies that have used different approaches and more distant baseline periods (e.g., pre-industrial) (King et al. 2015; Mahlstein et al. 2011)."
> "Nevertheless, we agree with previous studies that the benefits of adopting effective mitigation policies become more evident in the second half of the century…"
> "Despite the different datasets and methodologies, this corroborates previous estimates that such emergence occurs several decades sooner in low latitudes than in mid-latitudes, particularly in the spring and summer seasons (Hawkins and Sutton 2012)."

Ours, §4 P1 (the same move, unframed):

> "The El Niño-Southern Oscillation modulates tornado and hail frequency in the United States [@allentippett2015], and teleconnections, large-scale circulation patterns that link weather in distant regions, and their interactions predict the odds of an active tornado period in the Southeast, with the predictive set differing across annual, seasonal, and monthly scales [@moore2024]. The near-one ratios here are therefore the CDPE association after that known modulation is accounted for, not before it."

Two things to note. First, the manuscript already uses narrative citations elsewhere — 12 bare `@key` instances (§2 Thom and Elsner & Widen; §1 Zscheischler; §2 Beguería, Harris) — so converting §4 citations to narrative form extends an existing in-house pattern rather than importing a new one. Second, the hedging gap (§1.3: ours §4 0.5/1k vs 3.9–8.9/1k) is **not** proposed for fixing: our §4 states null results through intervals ("the intervals exclude…", "the two timings cannot be told apart"), and hedging those statements ("the ratios may be near one") would blur exactly what the intervals say. The comparators hedge substantive claims ("Our analysis suggests that…", "We expect that…", "could become life-threatening"); ours has few claims of that kind to hedge.

Fix: Adjustment 6 (narrative citations + first-person ownership in §4).

### D4. Discussion paragraphs are long: P4 is 431 words / 11 sentences

Our §4 mean is 7.88 sentences per paragraph and 251 words per paragraph. Argentina's Discussion averages 4.87 sentences and 119 words per paragraph (longest 176 words); Zittis §4 averages 3.5 sentences and 94 words per paragraph.

Ours, §4 P4 (431 words, 11 sentences — the pattern, the reverse-causation argument, the exploratory verdict, the physical-test remark, the pairing precedent, the compound-event typology, the small shares, and the month concentration, all in one paragraph):

> "The pole-relative pattern is the clearest geographic result in the paper, and the lagged timing guides how it should be read, though lagging alone cannot separate the precipitation circularity of the same-month classification, the problem that storms contribute precipitation to their own classification, from a genuine circulation pattern that dissipates within a month. Same-month, tornado reports concentrate near the wet pole at 2.52 times the matched rate and thin near the dry pole at 0.56, meaning reports run above the matched rate near the wet pole and below it near the dry pole. A wet pole is by construction where the month's precipitation was heaviest, convective storms are precipitation producers, and a dry pole is where little precipitation fell, so reverse causation predicts this geometry on its own, with no circulation mechanism required. When reports are counted in the following month, with the poles fixed by the regime month, the near-wet tornado estimate is smaller and its interval includes one, at 1.37 (0.83 to 1.92), and the near-dry estimate is 1.40 (0.91 to 2.17). We therefore report the same-month pattern as exploratory, a description of how reports and index poles coincide within a month, and not as evidence that CDPE months steer storms toward the wet pole. A physical test of that idea has to compare the environments of events directly rather than their coincidence with index poles. Dry and wet occurring together is itself a documented pattern. In the Great Plains, a significant pluvial year follows a significant drought year about a quarter of the time in the southern and northern parts of the region [@christian2015], though that dipole is a year-to-year transition at one place while ours pairs dry and wet across space in the same month, so the precedent is for the pairing, not for hazards following the poles. In the typology of compound events, a CDPE month is a spatially compounding event, dry and wet conditions in connected locations at once [@zscheischler2020], which makes the pole-relative analysis the natural geographic test, and the test returns an exploratory verdict because the spatial structure is in the index and the hazards do not clearly follow it. The strata also hold small shares of each hazard total (1.4 percent near the dry pole and 6.3 percent near the wet pole, of CDPE-month tornado reports), so even as description the pattern covers a small part of the hazard burden. The near-wet reports also come from few months: 20 of the 52 months supplied any, and September 2004 supplied 162 of the 447, so the pattern is not a uniform feature of CDPE months."

Argentina, Discussion (a typical paragraph — one point, three sentences, two citation groups):

> "Similar to our findings, several authors have detected reductions in temperatures in the Central region of Argentina. Of particular note is the reduction in trends (not always significant) related to daytime maximum temperatures (Tx90) (Skansi et al. 2013; Rusticucci et al. 2017; Olmo et al. 2020). Additionally, Suli et al. (2023) identified isolated trends in the frequency of local heatwaves (days with heatwaves) during the warm season in the southern and central areas of the province of Buenos Aires, although these trends were not statistically significant."

P2 (305 words) and P5 (278 words) are also above Argentina's longest Discussion paragraph (176 words), but P4 is the outlier by a factor of 2.4.

Fix: Adjustment 7.

### D5. Conclusions is one 235-word paragraph, and it states the interval bounds twice inside it

Ours §5: 1 paragraph, 6 sentences, mean 39.2 words/sentence. Argentina §5: 5 paragraphs, 16 sentences, mean ~20. Zittis §4 (its closing section): 6 paragraphs, 21 sentences, mean 26.7.

Ours §5, sentences 1 and 3 (the same bounds, twice, four sentences apart):

> "Conditioning tornadoes, severe hail, and heat waves on the shared CDPE catalog gives same-month estimates near one, the value for no difference, with intervals that include effects of substantive size, meaning effects large enough to matter (upper bounds 1.49, 1.41, and 1.37 for tornadoes, severe hail, and heat-wave days). … The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded."

Restating headline numbers across sections is normal — Argentina restates its trend findings in Results, Discussion, and Conclusions, and Zittis restates the emergence finding in §4. Restating them twice *inside one paragraph* is the divergence.

Argentina, Conclusions (opening — one claim per paragraph, authors as subjects):

> "Using ERA5-LAND data (Tx and Tn), our study has demonstrated how heatwaves have increased across most regions of Argentina during the 1950–2022 period. This finding aligns with previous research that has also reported increases in heatwave metrics in Argentina."

Fix: Adjustment 8.

---

## 3. What already matches (do not "fix" these)

**M1. Headings.** TAC uses numbered headings in all three comparators ("1 Introduction", "2 Data and methodology", "3 Results", "4 Discussion", "5 Conclusions"; Zittis numbers subsections "2.1 Data", "2.2 Methodology"). Our decimal numbering ("1. Introduction", "2.1 …", "3.7 …") matches. The Physical Geography calibration's proposal to remove heading numbering does NOT transfer to TAC.

**M2. Results reporting.** Numbers embedded in prose with figure/table references, in all three comparators and ours. Zittis, Results: "For extended areas in the Middle East and North Africa, tropical South America, and parts of the USA, models suggest that we are already experiencing prevailing conditions which are comparable to the recent-past historical extremes." Ours does the same throughout §3.

**M3. Abstract shape.** Context → study → results in all three. Ours is longer (249 vs 182/243 words) only because it carries six numeric results with intervals; its sentence lengths (mean 24.9, max 38) sit inside the comparators' range (22.1–22.8, max 37–39).

**M4. First person in Methods.** Our 20 "we" in §2 matches Argentina's ~17 in §2, including sentence-initial "We" as a procedure marker. Argentina, Introduction close: "To fulfill our goal, we evaluate the number (E), duration (D) and, mean and maximum intensity (MnI, MxI) of heatwaves…" Our §4 is sparser (2.5/1k vs 8.4–14.3/1k), which is addressed by Adjustment 6, not by adding "we" elsewhere.

**M5. Nick's standing voice constraints are already honored — and the comparators break them.** The manuscript has zero punchy 4–5-word prose sentences (the ≤6-word items the splitter catches are subsection headings, not prose), no First/Second/Third enumeration, and no aphoristic mic-drop closers. Potopová's abstract uses First/Second/Third/Finally enumeration — a pattern Nick's rules forbid, so it is not copied. Argentina's Discussion contains errors we do not copy: the sentence "These findings align with the climatological process detailed before (see Introduction)." appears twice verbatim in adjacent paragraphs; the Introduction has typos ("alrger", "challangedue", "TThe", "the the season", "ER5", "ERA-INTERIM, likely due…" as a sentence fragment) and a citation-orphan fragment ("(Garreaud et al. 2013)." standing alone). The comparators set the register and structure, not the polish bar.

**M6. Discussion citation density.** Ours 1.25 citation groups per paragraph sits between Zittis (0.67) and Argentina (1.87). The gap is framing (D3), not density — no additional citations are proposed.

**A note on "robust".** The preflight voice-style check flagged "robust" as a stock word in our manuscript (8 STOCK-WORDS flags). The comparators use it freely — Zittis §2: "…we use a more recent baseline period, which, however, ensures a more robust modeling of the historical climate conditions…"; Argentina Discussion: "Birkel et al. (2022) emphasized ERA5's robust depiction of temperature and precipitation in the Andes region." The flag is weak evidence on its own; no "robust" removal is proposed.

---

## 4. Proposed adjustments

Each adjustment gives exact before/after wording. Wording only: no numeric value, citation, or claim is changed anywhere. Instances that carry numbers are flagged **⚠ NUMBERS** (tokens rearranged, never changed); instances that change citation form are flagged **⚠ CITATION-FORM** (reference entries unchanged; the citation-closure gate must be re-run after applying). No adjustment touches a Reviewer 1 commitment: no result, interval, or response-letter claim is altered.

### Adjustment 1 — Split the two longest §1 sentences

**1a. Catalog-chain sentence (96 words → 56 + 40).**

Before:
> "What the analysis does depend on is the catalog, and every CDPE catalog is the output of a chain of analyst choices, including the index product and its release, the accumulation timescale, the number of months the index sums over, the fitting distribution, the calibration period, the years used to fit the standardized distribution, the treatment of evaporative demand, the detection threshold and buffer radius, the SPEI value a cell must pass and the size of the circle drawn around each pole, and whether computed fields are masked to land, that is, restricted to land cells."

After:
> "What the analysis does depend on is the catalog, and every CDPE catalog is the output of a chain of analyst choices, including the index product and its release, the accumulation timescale, the number of months the index sums over, the fitting distribution, the calibration period, the years used to fit the standardized distribution, and the treatment of evaporative demand. The detection threshold and buffer radius, the SPEI value a cell must pass and the size of the circle drawn around each pole, and whether computed fields are masked to land, that is, restricted to land cells, are further choices in that chain."

**1b. Heat-waves sentence (66 words → 29 + 38).**

Before:
> "Heat waves, whose measurement conventions are themselves a methodological literature [@perkins2013; @domeisen2023], are the natural hazard of the dry side of the dipole, the dry end of the month's dry-wet pattern, and work on land-atmosphere coupling in the 2022 compound drought-heatwave events over the contiguous United States (CONUS), the states outside Alaska and Hawaii, shows one route by which dry conditions and heat reinforce each other [@yoon2024]."

After:
> "Heat waves, whose measurement conventions are themselves a methodological literature [@perkins2013; @domeisen2023], are the natural hazard of the dry side of the dipole, the dry end of the month's dry-wet pattern. Work on land-atmosphere coupling in the 2022 compound drought-heatwave events over the contiguous United States (CONUS), the states outside Alaska and Hawaii, shows one route by which dry conditions and heat reinforce each other [@yoon2024]."

### Adjustment 2 — Split the five longest §2 sentences

**2a. Detector sentence (93 words → 29 + 14 + 45).** Note: the (1)(2)(3) step numerals go; the three-sentence sequence carries the order.

Before:
> "For each month and standardized index field over the CONUS bounding box, the rectangular study domain (25 to 50 N, 125 to 66 W), the detector (1) locates the driest and wettest cells, (2) draws a circular buffer, a circular area of radius r, around each, and (3) qualifies a buffer when fewer than a fraction q of its cells are missing and at least a fraction f of its non-missing cells pass the threshold theta, the SPEI value a cell must pass to count as dry or wet, in the appropriate direction."

After:
> "For each month and standardized index field over the CONUS bounding box, the rectangular study domain (25 to 50 N, 125 to 66 W), the detector locates the driest and wettest cells. It draws a circular buffer, a circular area of radius r, around each. It qualifies a buffer when fewer than a fraction q of its cells are missing and at least a fraction f of its non-missing cells pass the threshold theta, the SPEI value a cell must pass to count as dry or wet, in the appropriate direction."

**2b. Event-assignment sentence (85 words → 32 + 44).** ⚠ NUMBERS — the parenthetical becomes its own sentence; every count token is unchanged.

Before:
> "We assign events to the study domain (25 to 50 N, 125 to 66 W) by their begin coordinates, with county centroids, the center points of counties, from the Census Bureau gazetteer as the fallback for records lacking coordinates (of 434,420 tornado and hail records processed, 413,052 carried usable begin coordinates, we placed 21,178 by county centroid, 190 could not be located and were excluded, and 193 located records fell outside the domain, so only a small share of records was lost at this step)."

After:
> "We assign events to the study domain (25 to 50 N, 125 to 66 W) by their begin coordinates, with county centroids, the center points of counties, from the Census Bureau gazetteer as the fallback for records lacking coordinates. Of 434,420 tornado and hail records processed, 413,052 carried usable begin coordinates, we placed 21,178 by county centroid, 190 could not be located and were excluded, and 193 located records fell outside the domain, so only a small share of records was lost at this step."

**2c. MDES sentence (87 words → 33 + 20 + 34).**

Before:
> "Detectability is summarized by an analytic minimum detectable effect size (MDES), the smallest rate ratio detectable at 80 percent power, meaning the design would detect an effect of that size in four of five repeats, in a two-sided test at alpha = 0.05, meaning a five percent false-positive rate, under the ratio-of-means design, computed from the observed group means and delta-method log-count variances, an approximation to the variance of log counts, with the protective-side MDES, the corresponding limit for a decrease rather than an increase, the reciprocal."

After:
> "Detectability is summarized by an analytic minimum detectable effect size (MDES), the smallest rate ratio detectable at 80 percent power, meaning the design would detect an effect of that size in four of five repeats. The test is two-sided at alpha = 0.05, meaning a five percent false-positive rate, under the ratio-of-means design. It is computed from the observed group means and delta-method log-count variances, an approximation to the variance of log counts, with the protective-side MDES, the corresponding limit for a decrease rather than an increase, the reciprocal."

**2d. SPI-1 sentence (69 words → 53 + 16).**

Before:
> "The SPI-1 sets of the definition envelope (Section 2.4) were computed from CRU TS 4.09 precipitation, CRU TS being the Climatic Research Unit gridded climate dataset, [@harris2020] with the climate_indices package [@adams2017] under a gamma fit, a gamma probability distribution fitted to the precipitation values, and a 1981 to 2010 calibration, the years used to fit that distribution, while the definition-envelope SPEI fields rest on CRU TS 4.08 through SPEIbase v2.10."

After:
> "The SPI-1 sets of the definition envelope (Section 2.4) were computed from CRU TS 4.09 precipitation, CRU TS being the Climatic Research Unit gridded climate dataset, [@harris2020] with the climate_indices package [@adams2017] under a gamma fit, a gamma probability distribution fitted to the precipitation values, and a 1981 to 2010 calibration, the years used to fit that distribution. The definition-envelope SPEI fields rest on CRU TS 4.08 through SPEIbase v2.10."

**2e. Definition-envelope sentence (69 words → 41 + 28).**

Before:
> "The definition envelope, the first sensitivity test, takes precomputed index products, SPEI at 1-, 3-, and 6-month timescales, the number of months each index value sums over, from SPEIbase v2.10 [@begueria2014; @harris2020] and the 1-month SPI described in Section 2.1, and varies only the detection threshold theta in {1.0, 1.5, 2.0} and the radius r in {3, 4, 5} degrees, giving 36 configurations over January 1980 to December 2023."

After:
> "The definition envelope, the first sensitivity test, takes precomputed index products, SPEI at 1-, 3-, and 6-month timescales, the number of months each index value sums over, from SPEIbase v2.10 [@begueria2014; @harris2020] and the 1-month SPI described in Section 2.1. It varies only the detection threshold theta in {1.0, 1.5, 2.0} and the radius r in {3, 4, 5} degrees, giving 36 configurations over January 1980 to December 2023."

### Adjustment 3 — Split the six longest §3 sentences

**3a. Envelope variance sentence (95 words → 13 + 41 + 30 + 15).** ⚠ NUMBERS — shares 0.854/0.786/0.076/0.120 unchanged.

Before:
> "The counts behind the envelope vary steeply with the detector settings (Figure 5), and the corrected variance decomposition, a calculation that splits the total variation in month counts across the settings that were varied, puts the detection threshold first in both sensitivity tests on the log-count scale, the scale of the logarithm of the counts, with shares of 0.854 in the definition envelope and 0.786 in the reanalysis test, and the radius second, with shares of 0.076 and 0.120 (Figure 6), so the threshold setting matters most for how many CDPE months a definition finds."

After:
> "The counts behind the envelope vary steeply with the detector settings (Figure 5). The corrected variance decomposition, a calculation that splits the total variation in month counts across the settings that were varied, puts the detection threshold first in both sensitivity tests on the log-count scale, the scale of the logarithm of the counts. Its shares are 0.854 in the definition envelope and 0.786 in the reanalysis test, and the radius is second, with shares of 0.076 and 0.120 (Figure 6). The threshold setting therefore matters most for how many CDPE months a definition finds."

**3b. Tie-break sentence (88 words → 17 + 52 + 13).** ⚠ NUMBERS — all counts and shares unchanged.

Before:
> "With the deterministic tie-break of the Supplementary Information, a fixed rule that picks one tied cell reproducibly, in place, the number of zero-count scenarios falls from 272 of 720 to 58 of 720, the masked NARR SPEI-6 empirical baseline count is 68 months rather than 6, and the fitting-distribution share of log-count variance in the reanalysis test collapses from 0.345 before the fix to 0.0003 after it (on raw counts, from 0.188 to 0.005), so the apparent sensitivity to the fitting distribution nearly disappears once ties are handled."

After:
> "With the deterministic tie-break of the Supplementary Information, a fixed rule that picks one tied cell reproducibly, in place. The number of zero-count scenarios falls from 272 of 720 to 58 of 720, the masked NARR SPEI-6 empirical baseline count is 68 months rather than 6, and the fitting-distribution share of log-count variance in the reanalysis test collapses from 0.345 before the fix to 0.0003 after it (on raw counts, from 0.188 to 0.005). The apparent sensitivity to the fitting distribution therefore nearly disappears once ties are handled."

**3c. Pole-family sentence (84 words → 27 + 30 + 24).**

Before:
> "The pole-relative family comprises 12 stratum-hazard estimates, six per timing, with no multiplicity adjustment, a correction for testing many estimates at once, which this paper does not apply, and the same-month pattern carries the circularity of Section 2.3 in geographic form, since a wet pole is located where the month's rain was heaviest and convective storms produce rain, while a dry pole is located where little rain fell, so few same-month storms near a dry pole is close to a restatement of the classification."

After:
> "The pole-relative family comprises 12 stratum-hazard estimates, six per timing, with no multiplicity adjustment, a correction for testing many estimates at once, which this paper does not apply. The same-month pattern carries the circularity of Section 2.3 in geographic form, since a wet pole is located where the month's rain was heaviest and convective storms produce rain. A dry pole is located where little rain fell, so few same-month storms near a dry pole is close to a restatement of the classification."

**3d. Paired-comparison sentence (78 words → 30 + 48).** ⚠ NUMBERS — paired differences 0.09/0.15/−0.22 and intervals unchanged.

Before:
> "The paired comparison of the two timings, a paired bootstrap that resamples whole years and refits both count models on the same resampled years so that their difference can be measured directly, gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings, of 0.09 (-0.25 to 0.35) for tornadoes, 0.15 (-0.13 to 0.43) for severe hail, and -0.22 (-0.65 to 0.32) for heat-wave days on the aligned catalog."

After:
> "The paired comparison of the two timings is a paired bootstrap that resamples whole years and refits both count models on the same resampled years so that their difference can be measured directly. It gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings, of 0.09 (-0.25 to 0.35) for tornadoes, 0.15 (-0.13 to 0.43) for severe hail, and -0.22 (-0.65 to 0.32) for heat-wave days on the aligned catalog."

**3e. US-anchored sentence (82 words → 42 + 28).** ⚠ NUMBERS — ratios and intervals unchanged.

Before:
> "On the US-anchored subset the stratified ratios are 0.99, 1.00, and 0.93, and the NB estimates are 1.04 (0.53 to 2.02), 0.98 (0.74 to 1.29), and 1.05 (0.59 to 1.89), with the wider intervals the 15-month subset implies, so the smaller subset leaves more uncertainty, and every headline interval includes one, the value for no difference, so no headline estimate separates a real change from none."

After:
> "On the US-anchored subset the stratified ratios are 0.99, 1.00, and 0.93, and the NB estimates are 1.04 (0.53 to 2.02), 0.98 (0.74 to 1.29), and 1.05 (0.59 to 1.89), with wider intervals, as the 15-month subset implies. The smaller subset therefore leaves more uncertainty, and every headline interval includes one, the value for no difference, so no headline estimate separates a real change from none."

**3f. Poles sentence (61 words → 36 + 25).** ⚠ NUMBERS — pole counts and shares unchanged.

Before:
> "The 52 months carry 104 poles, two per month, of which 61 poles (58.7 percent) fall inside the CONUS land area, 27 (26.0 percent) in Canada, and 16 (15.4 percent) in Mexico, so 41.3 percent of the catalog poles are anchored outside the United States, meaning the dipole often has at least one end beyond the country whose hazards are counted."

After:
> "The 52 months carry 104 poles, two per month, of which 61 poles (58.7 percent) fall inside the CONUS land area, 27 (26.0 percent) in Canada, and 16 (15.4 percent) in Mexico. That leaves 41.3 percent of the catalog poles anchored outside the United States, meaning the dipole often has at least one end beyond the country whose hazards are counted."

### Adjustment 4 — Split the five longest §4 sentences

**4a. Lagged sentence (88 words → 30 + 37 + 20).** ⚠ NUMBERS — paired differences and intervals unchanged. This split also removes the §4 colon (D2).

Before:
> "The lagged NB estimates differ from the same-month estimates (tornadoes 1.00 against 1.09, severe hail 0.96 against 1.12, heat-wave days 1.14 against 0.91), but the paired differences are small against their intervals: the year-block paired bootstrap of Section 3.3, a resampling method that refits both models on the same resampled years, gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings, of 0.09 (-0.25 to 0.35), 0.15 (-0.13 to 0.43), and -0.22 (-0.65 to 0.32), all including zero."

After:
> "The lagged NB estimates differ from the same-month estimates (tornadoes 1.00 against 1.09, severe hail 0.96 against 1.12, heat-wave days 1.14 against 0.91), but the paired differences are small against their intervals. The year-block paired bootstrap of Section 3.3, a resampling method that refits both models on the same resampled years, gives differences in log incidence rate ratio, differences on the log scale where zero means no difference between the timings. They are 0.09 (-0.25 to 0.35), 0.15 (-0.13 to 0.43), and -0.22 (-0.65 to 0.32), all including zero."

**4b. Reporting-standard sentence (75 words → 27 + 10 + 38).**

Before:
> "Reporting the envelope, the provenance, the origin and version history, of each analysis set, and the detectability limits beside the headline estimate is the minimum standard these results support, and it is the standard this paper applies to itself, including in the corrected reanalysis test, where a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, not a climate property, produced most of the original distribution sensitivity."

After:
> "Reporting the envelope, the provenance, the origin and version history, of each analysis set, and the detectability limits beside the headline estimate is the minimum standard these results support. It is the standard this paper applies to itself. In the corrected reanalysis test, a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, not a climate property, produced most of the original distribution sensitivity."

**4c. Domain-extension sentence (79 words → 41 + 38).** ⚠ NUMBERS — 11 of 16 to 17 cases unchanged.

Before:
> "When the domain is extended 3 to 5 degrees farther north on the same SPEIbase v2.11 field, the dry pole moves north in 11 of the 16 to 17 cases in which the month still qualifies, and never moves south (Supplementary Information), so in those months the dipole's dry end is anchored in Canada, beyond the stated domain, and the northern dry-pole positions in Figure 2 should be read as at-or-beyond-boundary locations, meaning at the boundary or beyond it."

After:
> "When the domain is extended 3 to 5 degrees farther north on the same SPEIbase v2.11 field, the dry pole moves north in 11 of the 16 to 17 cases in which the month still qualifies, and never moves south (Supplementary Information). In those months the dipole's dry end is anchored in Canada, beyond the stated domain, and the northern dry-pole positions in Figure 2 should be read as at-or-beyond-boundary locations, meaning at the boundary or beyond it."

**4d. Intervals sentence (63 words → 40 + 23).** ⚠ NUMBERS — interval bounds unchanged.

Before:
> "The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded, and the tornado interval runs from a 21 percent decrease to a 49 percent increase, either of which would matter climatologically."

After:
> "The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded. The tornado interval runs from a 21 percent decrease to a 49 percent increase, either of which would matter climatologically."

**4e. Great Plains sentence (64 words → 30 + 34).**

Before:
> "In the Great Plains, a significant pluvial year follows a significant drought year about a quarter of the time in the southern and northern parts of the region [@christian2015], though that dipole is a year-to-year transition at one place while ours pairs dry and wet across space in the same month, so the precedent is for the pairing, not for hazards following the poles."

After (plain split — see Adjustment 6, instance N3, for the version that additionally makes the citation narrative; apply the Adjustment 6 version, not both):
> "In the Great Plains, a significant pluvial year follows a significant drought year about a quarter of the time in the southern and northern parts of the region [@christian2015]. That dipole is a year-to-year transition at one place, while ours pairs dry and wet across space in the same month, so the precedent is for the pairing, not for hazards following the poles."

### Adjustment 5 — Replace the 18 remaining claim-colons with full stops

The §4 lagged colon is already removed by Adjustment 4a, leaving 18. Each instance below is the full sentence; the change is the colon → full stop (plus a subject word where the second clause needs one). Instances carrying numbers are flagged ⚠ NUMBERS.

**5a. §1, division of labor.**
Before: "The division of labor between the two studies is deliberate: the catalog study defines and validates the catalog, and this paper tests whether hazards occur differently in its months."
After: "The division of labor between the two studies is deliberate. The catalog study defines and validates the catalog, and this paper tests whether hazards occur differently in its months."

**5b. §2, Storm Events record.**
Before: "A Storm Events record is a county segment of a tornado rather than the tornado itself: NOAA segments a tornado record at county and state lines, so a long-track tornado contributes several records to a monthly total, and the records are counted here as they appear in the details files, with no joining of segments into distinct tornadoes."
After: "A Storm Events record is a county segment of a tornado rather than the tornado itself. NOAA segments a tornado record at county and state lines, so a long-track tornado contributes several records to a monthly total, and the records are counted here as they appear in the details files, with no joining of segments into distinct tornadoes."

**5c. §2, reporting inhomogeneity.**
Before: "Storm Events reporting is known to be inhomogeneous, meaning reporting practices changed over time so that counts from different years are not directly comparable: counts rose with population, spotter networks, and the deployment of the NEXRAD radar network, the national weather radar network, weak-tornado reporting is the least homogeneous component [@verbout2006], and hail report characteristics changed over the record [@allentippett2021]."
After: "Storm Events reporting is known to be inhomogeneous, meaning reporting practices changed over time so that counts from different years are not directly comparable. Counts rose with population, spotter networks, and the deployment of the NEXRAD radar network, the national weather radar network, weak-tornado reporting is the least homogeneous component [@verbout2006], and hail report characteristics changed over the record [@allentippett2021]."

**5d. §2, negative binomial.**
Before: "The negative binomial is the established distribution for tornado counts: @thom1963 documented a negative binomial distribution for annual tornado counts in Iowa, and @elsnerwiden2014 used negative binomial regression to relate seasonal tornado counts in the central Great Plains to climate predictors."
After: "The negative binomial is the established distribution for tornado counts. @thom1963 documented a negative binomial distribution for annual tornado counts in Iowa, and @elsnerwiden2014 used negative binomial regression to relate seasonal tornado counts in the central Great Plains to climate predictors."

**5e. §2, lagged timing.**
Before: "The lagged timing repeats both estimators with the exposure shifted one month: the antecedent-month CDPE sets, the CDPE sets of the preceding month, are the aligned catalog and its US-anchored subset shifted by one month, and the outcomes are hazard counts in the following month, over February 1980 to December 2023."
After: "The lagged timing repeats both estimators with the exposure shifted one month. The antecedent-month CDPE sets, the CDPE sets of the preceding month, are the aligned catalog and its US-anchored subset shifted by one month, and the outcomes are hazard counts in the following month, over February 1980 to December 2023."

**5f. §2, pole-relative classification.**
Before: "The pole-relative analysis classifies each 1-degree report cell of each CDPE month by its distance to that month's poles: cells within 4.0 degrees of a pole form the near-dry and near-wet strata, groups of cells near each pole, cells within 4.0 degrees of both poles are assigned to the nearer pole, and all remaining cells form the elsewhere stratum."
After: "The pole-relative analysis classifies each 1-degree report cell of each CDPE month by its distance to that month's poles. Cells within 4.0 degrees of a pole form the near-dry and near-wet strata, groups of cells near each pole. Cells within 4.0 degrees of both poles are assigned to the nearer pole, and all remaining cells form the elsewhere stratum."

**5g. §2, pole-relative lagged.**
Before: "The pole-relative analysis is also run lagged: the following month's reports are classified by the regime month's poles, with controls drawn from the following months of matched non-CDPE regime months."
After: "The pole-relative analysis is also run lagged. The following month's reports are classified by the regime month's poles, with controls drawn from the following months of matched non-CDPE regime months."

**5h. §3, month-level difference.** ⚠ NUMBERS
Before: "The month-level difference is symmetric: the intersection is 32 months, 14 months appear only in the definition envelope, and 20 months appear only in the aligned catalog, for a Jaccard index of 0.485, the share of months in either catalog that appear in both, against 4.5 shared months expected by chance."
After: "The month-level difference is symmetric. The intersection is 32 months, 14 months appear only in the definition envelope, and 20 months appear only in the aligned catalog. The Jaccard index is 0.485, the share of months in either catalog that appear in both, against 4.5 shared months expected by chance."

**5i. §3, point estimates.** ⚠ NUMBERS
Before: "The point estimates are not identical across releases: the tornado estimate moves from 1.09 to 0.96, and the hail estimate moves the other way, from 1.12 to 1.25."
After: "The point estimates are not identical across releases. The tornado estimate moves from 1.09 to 0.96, and the hail estimate moves the other way, from 1.12 to 1.25."

**5j. §3, NB analogues.** ⚠ NUMBERS
Before: "The NB analogues, the corresponding negative binomial estimates, move the same way: same-month estimates of 1.01 (0.72 to 1.41), 1.08 (0.85 to 1.36), and 0.80 (0.54 to 1.20), and lagged estimates of 0.92 (0.76 to 1.11), 0.92 (0.78 to 1.08), and 1.02 (0.63 to 1.68)."
After: "The NB analogues, the corresponding negative binomial estimates, move the same way. Same-month estimates are 1.01 (0.72 to 1.41), 1.08 (0.85 to 1.36), and 0.80 (0.54 to 1.20), and lagged estimates are 0.92 (0.76 to 1.11), 0.92 (0.78 to 1.08), and 1.02 (0.63 to 1.68)."

**5k. §3, strata.** ⚠ NUMBERS
Before: "The strata are small shares of the whole: the near-dry and near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month tornado reports and 2.2 percent and 4.1 percent of CDPE-month severe-hail reports, so the pole-relative estimates describe a small part of each hazard total (Table 4)."
After: "The strata are small shares of the whole. The near-dry and near-wet strata hold 1.4 percent and 6.3 percent of CDPE-month tornado reports and 2.2 percent and 4.1 percent of CDPE-month severe-hail reports, so the pole-relative estimates describe a small part of each hazard total (Table 4)."

**5l. §3, near-dry caution.** ⚠ NUMBERS
Before: "A further caution attaches to the near-dry stratum: when the detection domain was extended north, only five or six of the 20 northern-edge dry poles stayed in the same grid cell (Supplementary Information S11), so a month can remain in the catalog while the reports classified as near dry change."
After: "A further caution attaches to the near-dry stratum. When the detection domain was extended north, only five or six of the 20 northern-edge dry poles stayed in the same grid cell (Supplementary Information S11), so a month can remain in the catalog while the reports classified as near dry change."

**5m. §3, land-mask caution.** ⚠ NUMBERS
Before: "The land-mask comparison, the comparison of catalogs built with and without a land mask, is a caution in the same spirit: applying a land mask to computed fields changes the field the detector sees, including removing the northern-edge dry cells that the unmasked fields can anchor on, and in the original run it reduced the NARR and ERA5 baseline counts from 175 and 217 months to 44 and 69."
After: "The land-mask comparison, the comparison of catalogs built with and without a land mask, is a caution in the same spirit. Applying a land mask to computed fields changes the field the detector sees, including removing the northern-edge dry cells that the unmasked fields can anchor on. In the original run it reduced the NARR and ERA5 baseline counts from 175 and 217 months to 44 and 69."

**5n. §3, fitted-model intervals.** ⚠ NUMBERS
Before: "What the fitted model excludes is read from its intervals: the 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded."
After: "What the fitted model excludes is read from its intervals. The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded."

**5o. §3, annual correlations.** ⚠ NUMBERS
Before: "Annual CDPE month counts are essentially uncorrelated with annual hazard totals: Spearman correlations, rank-based measures of association between two yearly series, of -0.14 (p = 0.38) for tornadoes, -0.20 (p = 0.19) for severe hail, and 0.02 (p = 0.91) for heat-wave days over the 44 years, so years with more CDPE months did not have clearly more or fewer hazards."
After: "Annual CDPE month counts are essentially uncorrelated with annual hazard totals. Spearman correlations, rank-based measures of association between two yearly series, are -0.14 (p = 0.38) for tornadoes, -0.20 (p = 0.19) for severe hail, and 0.02 (p = 0.91) for heat-wave days over the 44 years, so years with more CDPE months did not have clearly more or fewer hazards."

**5p. §3, early skew.** ⚠ NUMBERS
Before: "The aligned catalog also skews early: 24 of its 52 months (46.2 percent) fall in 1980 to 1995, against that era share of 36.4 percent of the window, so early years contribute more CDPE months than their share of the window, a skew the era stratification of Figure 1 (panel b) and the split-era display of Section 3.4 are built to absorb."
After: "The aligned catalog also skews early. Twenty-four of its 52 months (46.2 percent) fall in 1980 to 1995, against that era share of 36.4 percent of the window, so early years contribute more CDPE months than their share of the window, a skew the era stratification of Figure 1 (panel b) and the split-era display of Section 3.4 are built to absorb."

**5q. §4, near-wet concentration.** ⚠ NUMBERS
Before: "The near-wet reports also come from few months: 20 of the 52 months supplied any, and September 2004 supplied 162 of the 447, so the pattern is not a uniform feature of CDPE months."
After: "The near-wet reports also come from few months. Twenty of the 52 months supplied any, and September 2004 supplied 162 of the 447, so the pattern is not a uniform feature of CDPE months."

**5r. §4, month qualification.**
Before: "The qualification of the months themselves is more robust: 16 to 17 of the 20 affected months remain CDPE months under the expanded domains."
After: "The qualification of the months themselves is more robust, with 16 to 17 of the 20 affected months remaining CDPE months under the expanded domains."

### Adjustment 6 — Narrative citations in §4 (agreement framing)

⚠ CITATION-FORM — each instance changes a parenthetical `[@key]` to a narrative `@key` (rendering "Author et al. (year)"). Reference entries are unchanged, and no citation is added or removed. The citation-closure gate (script 54) must be re-run after applying. Wording is shown in source form, exactly as it appears in the `.md`.

No "Our findings are consistent with…" boilerplate sentence is proposed: the manuscript's findings are mostly nulls stated through intervals, and inserting agreement formulas where the claim is about what the model already controls would add vacuous sentences. The narrative form does the agreement work — the authors become the subjects of the sentences that report what they found.

**6a. §4 P1 — Allen & Tippett, Moore et al.** Renders as "Allen et al. (2015) show that…" (three authors: Allen, Tippett, Sobel) and "Moore et al. (2024) show that…" (Moore, DeBoer, Fricker). The second sentence gains first-person ownership ("Our" for "The").

Before:
> "The El Niño-Southern Oscillation modulates tornado and hail frequency in the United States [@allentippett2015], and teleconnections, large-scale circulation patterns that link weather in distant regions, and their interactions predict the odds of an active tornado period in the Southeast, with the predictive set differing across annual, seasonal, and monthly scales [@moore2024]. The near-one ratios here are therefore the CDPE association after that known modulation is accounted for, not before it."

After:
> "@allentippett2015 show that the El Niño-Southern Oscillation modulates tornado and hail frequency in the United States, and @moore2024 show that teleconnections, large-scale circulation patterns that link weather in distant regions, and their interactions predict the odds of an active tornado period in the Southeast, with the predictive set differing across annual, seasonal, and monthly scales. Our near-one ratios are therefore the CDPE association after that known modulation is accounted for, not before it."

**6b. §4 P3 — He & Sheffield.** Renders as "He and Sheffield (2020) find that…" (two authors).

Before:
> "At the seasonal scale, globally about one drought in nine is followed by a pluvial in the following season [@hesheffield2020]."

After:
> "At the seasonal scale, @hesheffield2020 find that, globally, about one drought in nine is followed by a pluvial in the following season."

**6c. §4 P4 — Christian et al.** Renders as "Christian et al. (2015) find that…" (three authors: Christian, Christian, Basara). This is the same sentence as split 4e — apply this version, not both.

Before:
> "In the Great Plains, a significant pluvial year follows a significant drought year about a quarter of the time in the southern and northern parts of the region [@christian2015], though that dipole is a year-to-year transition at one place while ours pairs dry and wet across space in the same month, so the precedent is for the pairing, not for hazards following the poles."

After:
> "In the Great Plains, @christian2015 find that a significant pluvial year follows a significant drought year about a quarter of the time in the southern and northern parts of the region. That dipole is a year-to-year transition at one place, while ours pairs dry and wet across space in the same month, so the precedent is for the pairing, not for hazards following the poles."

**6d. §4 P5 — Stagge et al., Beguería et al.** Renders as "Stagge et al. (2015) show that…" (five authors) and "Beguería et al. (2014) show that…" (four authors).

Before:
> "A poorly chosen distribution exaggerates or minimizes drought severity [@stagge2015], and the equation used to calculate reference evapotranspiration, the evaporative demand of the atmosphere, can have a significant effect on SPEI in some regions [@begueria2014], so the reanalysis test varies the fitting distribution and the water-balance treatment for documented reasons."

After:
> "@stagge2015 show that a poorly chosen distribution exaggerates or minimizes drought severity, and @begueria2014 show that the equation used to calculate reference evapotranspiration, the evaporative demand of the atmosphere, can have a significant effect on SPEI in some regions, so the reanalysis test varies the fitting distribution and the water-balance treatment for documented reasons."

**6e. §4 P5 — Sheffield et al.** Renders as "Sheffield et al. (2012) show that…" (three authors: Sheffield, Wood, Roderick).

Before:
> "The reported increase in global drought was overestimated because the index behind it used a simplified model of evaporative demand that responds only to temperature, while more realistic calculations show little change in global drought over sixty years [@sheffield2012], so a headline that depends on the index choice is not a hypothetical risk."

After:
> "@sheffield2012 show that the reported increase in global drought was overestimated because the index behind it used a simplified model of evaporative demand that responds only to temperature, while more realistic calculations show little change in global drought over sixty years, so a headline that depends on the index choice is not a hypothetical risk."

**6f. §4 P7 — Verbout et al.** Renders as "Verbout et al. (2006) show that…" (four authors: Verbout, Brooks, Leslie, Schultz).

Before:
> "The United States tornado database evolved as reporting practices changed [@verbout2006], so the era-step fit controls for a documented feature of the data."

After:
> "@verbout2006 show that the United States tornado database evolved as reporting practices changed, so the era-step fit controls for a documented feature of the data."

Not converted, deliberately: §4 P4's Zscheischler citation ("In the typology of compound events, a CDPE month is a spatially compounding event… [@zscheischler2020]") — the sentence is about the event type, not about what the authors found, so the parenthetical form fits. §4 P2's Allen & Tippett hail citation is not converted because its bib key (`allentippett2021`) renders as a 2015 reference (see §7) and the key/year mismatch should be resolved before the citation is touched.

### Adjustment 7 — Split the three longest §4 paragraphs (no word changes)

Insert a paragraph break at the stated boundary. No words are added, removed, or reordered.

**7a. P4 (431 words → 241 + 190).** Break after the physical-test sentence; the first new paragraph carries the pattern, the reverse-causation argument, and the exploratory verdict; the second carries the pairing precedent, the typology, the small shares, and the month concentration.

Last sentence of the first new paragraph:
> "A physical test of that idea has to compare the environments of events directly rather than their coincidence with index poles."

First sentence of the second new paragraph:
> "Dry and wet occurring together is itself a documented pattern."

**7b. P2 (305 words → 168 + 137).** Break after the third consideration; the first new paragraph carries the hail-deficit statement and the three considerations; the second carries the documentation of the hail record's weakness and the closing line.

Last sentence of the first new paragraph:
> "And hail is the least stationary of the three series, the series whose reporting changed most over time, since the early era predates the completed NEXRAD deployment and the mature spotter networks, and reporting inhomogeneity, changes in reporting practices over time, is the documented weak point of the hail record."

First sentence of the second new paragraph:
> "That weakness is documented directly in the hail record itself."

**7c. P5 (278 words → 158 + 120).** Break after the distribution-literature sentences; the first new paragraph carries the envelope conclusion and the drought-index literature; the second carries the corrected result and the stakes.

Last sentence of the first new paragraph:
> "A poorly chosen distribution exaggerates or minimizes drought severity [@stagge2015], and the equation used to calculate reference evapotranspiration, the evaporative demand of the atmosphere, can have a significant effect on SPEI in some regions [@begueria2014], so the reanalysis test varies the fitting distribution and the water-balance treatment for documented reasons."

First sentence of the second new paragraph:
> "The corrected result sharpens the point, because once the tie-break is fixed the distribution share of variance collapses, so the apparent sensitivity was the detector's, not the distribution's."

### Adjustment 8 — Restructure §5 Conclusions (merge + split + re-paragraph)

⚠ NUMBERS — the bounds tokens 1.49/1.41/1.37 are stated once instead of twice; every numeric token is unchanged.

Before (one paragraph, 6 sentences, 235 words):
> "Conditioning tornadoes, severe hail, and heat waves on the shared CDPE catalog gives same-month estimates near one, the value for no difference, with intervals that include effects of substantive size, meaning effects large enough to matter (upper bounds 1.49, 1.41, and 1.37 for tornadoes, severe hail, and heat-wave days). The lagged timing returns convective estimates of 1.00 and 0.96, with paired differences from the same-month estimates that include zero, so the two timings cannot be told apart. The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded. Beside that summary, tornado reports coincide geographically with the index poles within CDPE months, concentrated near the wet pole and reduced near the dry pole, but in the following month the near-wet estimate was smaller and its interval included one, the no-difference value, and the pattern is reported as exploratory, a description of where reports fell within the month rather than evidence that CDPE months steer storms. The sensitivity tests also show that catalog choices, down to a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, can change what a regime-conditioning study reports. This paper therefore reports its estimates with their provenance, envelope, and detectability limits attached."

After (three paragraphs, 7 sentences, 223 words):
> "Conditioning tornadoes, severe hail, and heat waves on the shared CDPE catalog gives same-month estimates near one, the value for no difference, with intervals that include effects of substantive size, meaning effects large enough to matter. The lagged timing returns convective estimates of 1.00 and 0.96, with paired differences from the same-month estimates that include zero, so the two timings cannot be told apart."
>
> "The 95 percent intervals of the primary negative binomial model exclude rate ratios above 1.49 for tornadoes, 1.41 for severe hail and 1.37 for heat-wave days, and below 0.79, 0.89 and 0.60, so effects smaller than those interval limits cannot be excluded. Beside that summary, tornado reports coincide geographically with the index poles within CDPE months, concentrated near the wet pole and reduced near the dry pole. In the following month the near-wet estimate was smaller and its interval included one, the no-difference value, and the pattern is reported as exploratory, a description of where reports fell within the month rather than evidence that CDPE months steer storms."
>
> "The sensitivity tests also show that catalog choices, down to a detector tie-breaking rule, the rule that picks one pole when several cells tie for driest or wettest, can change what a regime-conditioning study reports. This paper therefore reports its estimates with their provenance, envelope, and detectability limits attached."

The three changes inside it: (i) sentence 1 loses its parenthetical "(upper bounds 1.49, 1.41, and 1.37 for tornadoes, severe hail, and heat-wave days)" because sentence 3 states the same bounds plus the lower bounds; (ii) sentence 4 is split in two at "In the following month"; (iii) the paragraph is split into three — headline + lagged; bounds + pole pattern; sensitivity + closing.

---

## 5. Projected effect (simulated, Adjustments 1–5 and 8)

`code/61_simulate_style_adjustments.py` applied the exact wordings of Adjustments 1–5 and 8 (38 replacements, each matching exactly once) to a copy and re-measured. Prose-only basis (figure/table captions and table notes excluded, so the numbers below are the prose figures, not script 60's caption-inclusive ones).

| | Before | After | Comparators |
|---|---|---|---|
| Body sentences | 268 | 314 | — |
| Body words | 9,164 | 9,149 (−15: the §5 parenthetical) | — |
| Mean words/sentence | 34.2 | **29.1** | 24.4–26.7 |
| Median | 31 | 28.5 | ~25 |
| 90th percentile | 58 | **49** | ~34 |
| Max (body prose) | 96 | **60** | 58–60 |
| Sentences > 40 words | 31.3% | **21.7%** | 2.7–9.5% |
| Sentences > 60 words | 21 | **0** | 0 |
| Claim-colons (§§1–5) | 19 | **0** (the one remaining ": " is the Data Availability list colon) | ~0 |

Per section (mean / max / >60w): §1 28.8→26.7 / 96→60 / 2→0; §2 36.2→30.9 / 93→59 / 5→0; §3 36.0→29.0 / 95→60 / 8→0; §4 31.8→28.2 / 88→57 / 5→0; §5 39.2→31.6 / 67→42 / 1→0.
§4 paragraphs after Adjustment 7: 8 → 11 paragraphs; mean 7.88 → 6.45 sentences per paragraph; mean 251 → 182 words per paragraph (Argentina: 4.87 / 119).
§5 after Adjustment 8: 3 paragraphs, 7 sentences, mean 31.6 words/sentence.

**Reading the projection honestly.** The adjustments remove the extreme tail entirely (no body-prose sentence over 60 words; the longest remaining are two sentences at exactly 60 words) and cut the >40-word share by a third. They do not close the gap to the comparators: the mean stays ~29 vs 24.4–26.7, and the >40-word share stays 21.7% vs 2.7–9.5%. The residual is the gloss rule's cost — roughly 40 sentences sit in the 40–60-word band because each carries one or two appositive glosses, and each gloss adds ~4–8 words. Closing the rest would require splitting ~40 more sentences (churn) or dropping glosses (forbidden by Nick's standing rule). The proposed adjustments are the high-value set: they fix the tail, the colon construction, the framing, and the paragraph architecture, and leave the residual as the documented price of the gloss rule rather than a defect to chase.

The simulation does not cover Adjustments 6 and 7: narrative citations add ~7 citation tokens under script 60's counting (bare `@key` tokens are not stripped by its word counter — a measurement artifact, not real words), and paragraph splits change paragraph counts, not sentence lengths. Both are accounted for in the paragraph figures above.

---

## 6. What NOT to change and why

- **The in-line jargon glosses.** They are the main reason body sentences run long, but they are Nick's standing rule ("always explain jargon", ratified 2026-11-27) and the paper's plain-language commitment. Every split in §4 keeps every gloss; none is removed or shortened.
- **Numbered headings.** TAC uses them in all three comparators. The Physical Geography calibration's proposal to remove heading numbering does not transfer.
- **"We" in Methods.** 20 instances, matching Argentina's ~17, including sentence-initial "We" as a procedure marker. It is the TAC register, not a defect.
- **The abstract's length and density.** 249 words carrying six numeric results with intervals; sentence lengths (mean 24.9, max 38) sit inside the comparators' range. Do not trim results out of the abstract to chase a shorter mean.
- **"Three considerations argue against building on it." (§4 P2).** A count-noun signpost, not the forbidden First/Second/Third verbal enumeration. The comparators use the same device ("three critical thresholds", "three phases").
- **Restating headline numbers across sections.** §3.7, §4 P1, and §5 all state the interval bounds; Argentina and Zittis do the same with their headline findings. Only the *within-paragraph* repetition in §5 is fixed (Adjustment 8).
- **Adding hedges to §4.** The Discussion states null results through intervals; hedging those statements would blur what the intervals say. The measured hedging gap (0.5/1k vs 3.9–8.9/1k) is explained by the paper's register, not by missing caution.
- **The 61-word §2.4 fitting-distribution sentence** ("The fitting distribution is either a three-parameter log-logistic…") and the **58-word §3.7 MDES sentence** ("At 80 percent power, the minimum detectable rate ratios…"). Both sit at the line; splitting either would require moving citations or breaking a number list. Left alone.
- **The 82-word Table 2 note** ("Ratio is the calendar-stratified ratio of means…"). A table note defining two columns, not body prose. Left alone.
- **The comparators' errors.** Do not copy Argentina's duplicated sentence, its typos, its citation-orphan fragments, or its "Our findings confirm this and shows…" grammar slip; do not copy Potopová's First/Second/Third/Finally abstract enumeration. The comparators set the register, not the polish bar.

---

## 7. Incidental findings and what could not be measured

**Incidental finding (not a style adjustment): bib key `allentippett2021` renders as a 2015 reference.** The entry's year field is 2015 (Allen & Tippett, "The Characteristics of United States Hail Reports: 1955–2014", *E-Journal of Severe Storms Meteorology* 10(3), DOI 10.55599/ejssm.v10i3.60); only the key is misnamed. The rendered citation "(Allen and Tippett 2015)" is correct, but the key invites confusion and a mistaken "wrong year" flag from a reviewer. Renaming the key is mechanical (no citation text changes) and is flagged here rather than proposed as a style edit. Because of this, no narrative-citation conversion is proposed for that reference (Adjustment 6, note).

**Corrections to earlier session notes.** Two descriptions of §4 recorded earlier in this session do not match the current file and should not be repeated: (i) §4 contains zero genuine agreement verbs — the sentences "The pre-2010 pattern agrees with the expectation…" and "The pattern is consistent with the literature…" quoted in earlier notes do not exist in the post-enrichment manuscript (verified by grep on the current file); (ii) the claim-colon count is 19, and the "near-wet reports:" instance sits in §4 P4 (line 191), not P8, while the "qualification:" instance sits in §4 P8 (line 199). All figures and quotes in this report were re-verified against the current file on 2026-11-29.

**What could not be measured or verified.**

- Argentina's abstract: not rendered in the Springer HTML fetch.
- Potopová et al. (2021) Discussion and Results: the ResearchGate page gives only the abstract and the start of the Introduction; the rest of the page mixes in other papers' text. Its abstract (11 sentences, 243 words, mean 22.1, First/Second/Third/Finally enumeration) and the first 11 Introduction sentences (mean ~23.3, max 30) were measured; nothing beyond that.
- Moore et al. 2024 TAC: paywalled on Springer; abstract + references only; not used.
- Argentina Methods sentence-length distribution: Introduction and Discussion measured in full; Methods "we" counted (~17), sentence lengths not measured.
- Zittis Results sentence stats: §4 and the abstract measured in full; Results sampled only for the hedging example.
- The simulation's projected stats exclude Adjustments 6 and 7 (see §5).

**Files.** This report: `tac/revision-2026-11/TAC_STYLE_CALIBRATION.md`. Measurement: `tac/revision-2026-11/code/60_style_measure.py`. Simulation: `tac/revision-2026-11/code/61_simulate_style_adjustments.py` (simulated text written to `/tmp/sim_tac_manuscript.md` only; the real manuscript was not touched).
