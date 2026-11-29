29 November 2026

Dear Dr. Flocas,

Re: Revised manuscript, "Do tornadoes, hail, and heat waves occur differently during concurrent drought-pluvial months? A count-model analysis over the contiguous United States," submitted to Theoretical and Applied Climatology

Thank you for the major revision decision and for Reviewer 1's careful reading. The reviewer checked the paper's numbers against its own tables and supplement, and every point raised has led to a change or a new analysis. This letter answers your three general instructions first and then takes the reviewer's points in order. All new analyses were run for this revision, and the revision code and results are deposited in the paper's public GitHub repository alongside the original analysis.

## The editor's general instructions

On accurate reporting, every number the reviewer questioned was re-derived from the underlying records rather than defended from the text, and the new results below come from those re-derivations. On overstated conclusions, the paper no longer describes its frequency result as a bound, in the abstract or anywhere else, and the abstract now reports the regression estimates and their intervals plainly. On limitations, the limitations passage in the Discussion has been rewritten and now covers nine items in plain language, including the four the review brought forward: segment counting, catalog-release sensitivity, the concentration of the pole result in a few months, and reporting inhomogeneity.

## Reviewer 1, Point 1: segments counted, not joined

The reviewer is right, and the paper now says so plainly. Section 2.2 states that Storm Events entries are county segments of a tornado track, that a tornado crossing county lines contributes one entry per county segment, and that the entries were counted as recorded and not joined into distinct tornadoes. To test what that choice does to the result, we rebuilt the tornado count from the Storm Prediction Center severe weather database, which carries one row per tornado track. Over the paper's domain and window the file holds 49,991 distinct tornadoes against 54,607 Storm Events segment records, so segmentation raises the counted total by 9.2 percent. Refitting the primary model to the distinct-tornado count gives a same-month rate ratio of 1.14 (0.85 to 1.53) and a following-month ratio of 0.98 (0.79 to 1.22), against 1.09 (0.79 to 1.49) and 1.00 (0.79 to 1.25) for the segment count. The change appears in Sections 2.2 and 3.2, in the new Table 3, and in the supplement (S13), where the distinct-tornado build is described. Segment counting does not drive the headline result in either direction, and the limitations now state the count basis explicitly.

## Reviewer 1, Point 2: the count-model literature

Section 2.3 now places the count model in its tornado literature. Thom (1963) documented a negative binomial distribution for annual tornado counts in Iowa, and Elsner and Widen (2014) used negative binomial regression to relate seasonal tornado counts in the central Great Plains to climate predictors. Both references are now in the reference list with their DOIs, and a sentence in Section 2.3 states what each contributes here, rather than listing them as decoration.

## Reviewer 1, Point 3: the bound, and the power statement

We have rewritten this throughout, and we are grateful for the correction. The abstract now reports the same-month tornado rate ratio of 1.09 with its 95 percent interval of 0.79 to 1.49, and the following-month estimate of 1.00 (0.79 to 1.25) as the persistence estimate, with no power content. The description of the result as a bound, and every equivalent phrase, has been removed from the abstract, the Introduction, Section 3.7, the Discussion, and the Conclusions. What the fitted model excludes is now read from its intervals, which is the finding the intervals support. The minimum detectable ratio of 1.67 no longer appears in the abstract. It is reported in the detectability section (Section 3.7) and in full in the supplement (S10), in both places as a design quantity for the stratified ratio-of-means estimator, with a sentence explaining that it answers a different question from the regression intervals the paper reports and by itself excludes nothing.

## Reviewer 1, Point 4: the primary model on both catalogs

The primary negative binomial specification has now been fitted to the definition-envelope catalog (46 months, SPEIbase v2.10) as well as to the aligned catalog, holding the outcome series, the sample period, and the controls fixed. The same-month estimates on the definition envelope are 0.96 (0.77 to 1.19) for tornadoes, 1.25 (0.92 to 1.68) for severe hail, and 0.96 (0.68 to 1.35) for heat-wave days. The results appear in Section 3.2 and in the new Table 3. We want to be candid about what they show. The intervals overlap heavily across the two catalogs and every one of them includes 1, but the point estimates are not identical across releases. The tornado estimate moves from 1.09 to 0.96, and the hail estimate moves the other way, from 1.12 to 1.25. The paper therefore claims compatibility of the adjusted estimates across releases, not invariance to them, and the limitations now state that a single-catalog version of this study would have reported a different point estimate. The lagged timing is less stable across catalogs than the same-month timing, with lagged tornado estimates of 1.00 and 1.20, and that is reported as well.

## Reviewer 1, Point 5: the era step and the stronger-tornado outcomes

Both are now in the paper. Adding a reporting-era step at 1996 to the headline model leaves the CDPE estimates nearly unchanged, at 1.09 (0.81 to 1.46) for tornadoes, 1.16 (0.91 to 1.49) for severe hail, and 0.89 (0.59 to 1.35) for heat-wave days. The step itself is large where the paper identifies reporting change, at 1.76 (1.31 to 2.36) for hail, but it produces only a small change in the CDPE coefficient. The prespecified secondary outcomes give same-month rate ratios of 1.12 (0.81 to 1.54) for tornadoes rated F/EF1 or stronger and 1.03 (0.71 to 1.50) for tornadoes rated F/EF2 or stronger. The main-text summary and the rate ratios are in Section 3.2 and Table 3, and the full results, including the step terms and the following-month secondary estimates, are in S13.

## Reviewer 1, Point 6: the wet-to-dry contrast and its concentration

The contrast is now computed directly, with both poles of a given month kept together inside each bootstrap replicate. For tornadoes it is 4.54 (2.17 to 19.44), and for severe hail it is 1.61 (0.99 to 4.07). Excluding April and May 2011 leaves the tornado contrast at 4.59 (2.18 to 17.50), and those two months supplied only 3 of the 447 near-wet reports, so the contrast is not a footprint of the 2011 outbreaks. We are equally candid about the other side of that result. The 447 near-wet reports came from only 20 of the 52 months, September 2004 alone supplied 162 of them (36 percent), and the three largest months supplied 266 (60 percent). The contrast therefore rests on few months and is dominated by one of them, and the paper now says so in Section 3.5, in the Discussion, and in the limitations. The supplement (S7) carries the contrast table and the full list of the 20 contributing months. The dry-pole caution from S11, that a month can stay in the catalog while the reports classified as near dry change, is now also stated in the main text beside the contrast.

## Reviewer 1, Point 7: the year-block paired comparison

The paired comparison has been recomputed with whole years as the resampling unit, so the serial structure of adjacent months is no longer broken. The point differences are unchanged, because the full-frame fits are unchanged, at 0.09 for tornadoes, 0.15 for severe hail, and -0.22 for heat-wave days in log rate ratio. The intervals are now -0.25 to 0.35, -0.13 to 0.43, and -0.65 to 0.32, and they replace the month-paired intervals in Section 3.3, in the Discussion, and in S13. The wording has changed with the analysis. The paper no longer says the pole pattern does not survive lagging. The abstract and the Conclusions now say that in the following month the near-wet estimate was smaller and its interval included one, and Section 3.5 reports the lagged strata without the earlier wording.

## Reviewer 1, smaller point: Poisson beside negative binomial

The supplement now carries the side-by-side comparison the reviewer asked for (S12). Both families are fitted to the same-month aligned design with the same year-clustered inference. The Poisson estimates are 1.16 (0.86 to 1.56) for tornadoes, 1.02 (0.79 to 1.33) for severe hail, and 0.89 (0.57 to 1.40) for heat-wave days, against the negative binomial estimates of 1.09, 1.12, and 0.91. The point estimates differ by at most 0.10, no interval excludes 1 under either family, and the conclusion does not depend on the family choice. A sentence in Section 2.3 points to the comparison, and the dispersion statistics no longer carry the model choice on their own.

Thank you again to you and to Reviewer 1. The paper is clearer and more honest for this round of review, in particular on the two points where the new analyses qualify the original text rather than confirm it, the movement of the tornado point estimate across catalog releases and the concentration of the pole result in a few months.

Sincerely,

Nicholas J. Sokol
Teaching Assistant Professor, Department of Geography and Sustainability, University of Tennessee, Knoxville, TN, USA
E-mail: nsokol@utk.edu
ORCID: 0000-0002-4798-0056
