"""Phase 1 analysis C (Reviewer 1, Point 6): wet-to-dry pole contrast.

Rebuilds the per-CDPE-month stratum accounting of code/35 exactly,
from its saved traceability file monthly_cell_counts.csv and
pole_classification.csv (asserted against the archived
pole_relative_results.csv), then computes the contrast the reviewer
asked for:
  contrast = RR(near wet) / RR(near dry), with joint uncertainty from
  the SAME bootstrap that resamples CDPE months (B = 2000, seed
  20261102): each resampled month carries both of its pole strata and
  its own control set, so both poles of a given month stay together.
Also: the number of distinct CDPE months that supplied the near-wet
tornado reports, and the contrast with April and May 2011 omitted
(point estimate and bootstrap over the remaining 50 months).
Tornadoes are primary; severe hail is reported alongside.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUT, PKG, SEED

B = 2000
P3 = PKG / "results" / "phase3_2026-11-02"
ALIGN = PKG / "results" / "alignment_2026-11-02"
STRATA = ("near_dry", "near_wet", "elsewhere")


def stratum_of(clat, clon, dry, wet):
    d_dry = np.hypot(clat + 0.5 - dry[0], clon + 0.5 - dry[1])
    d_wet = np.hypot(clat + 0.5 - wet[0], clon + 0.5 - wet[1])
    near_d, near_w = d_dry <= 4.0, d_wet <= 4.0
    out = np.full(len(clat), "elsewhere", dtype=object)
    both = near_d & near_w
    out[near_d & ~near_w] = "near_dry"
    out[near_w & ~near_d] = "near_wet"
    out[both & (d_dry <= d_wet)] = "near_dry"
    out[both & (d_dry > d_wet)] = "near_wet"
    return out


def build_per_month():
    grid = pd.read_csv(P3 / "monthly_cell_counts.csv")
    poles = pd.read_csv(ALIGN / "pole_classification.csv")
    pc = poles[poles["set"] == "companion_v211"].copy()
    cdpe_months = sorted(pc["month"])
    assert len(cdpe_months) == 52
    pole_map = {r.month: ((r.dry_lat, r.dry_lon), (r.wet_lat, r.wet_lon))
                for r in pc.itertuples()}
    all_months = sorted(grid["month"].unique())
    cdpe_set = set(cdpe_months)
    per_m = {}
    for m in cdpe_months:
        dry, wet = pole_map[m]
        cal = m[5:7]
        controls = [x for x in all_months
                    if x[5:7] == cal and x not in cdpe_set]
        gm = grid[grid["month"] == m]
        gc = grid[grid["month"].isin(controls)]
        sm = stratum_of(gm["clat"].values, gm["clon"].values, dry, wet)
        sc = stratum_of(gc["clat"].values, gc["clon"].values, dry, wet)
        d = {}
        for s in STRATA:
            d[s] = (float(gm.loc[sm == s, "tornado"].sum()),
                    float(gm.loc[sm == s, "hail_ge1in"].sum()),
                    float(gc.loc[sc == s, "tornado"].sum()),
                    float(gc.loc[sc == s, "hail_ge1in"].sum()),
                    len(controls))
        per_m[m] = d
    return per_m, cdpe_months


def rr(per_m, month_list, stratum, haz_idx):
    e = sum(per_m[m][stratum][haz_idx] for m in month_list)
    c = sum(per_m[m][stratum][haz_idx + 2] for m in month_list)
    nc = sum(per_m[m][stratum][4] for m in month_list)
    if c == 0 or nc == 0 or len(month_list) == 0:
        return np.nan
    return (e / len(month_list)) / (c / nc)


def contrast_boot(per_m, months, haz_idx, rng):
    point_w = rr(per_m, months, "near_wet", haz_idx)
    point_d = rr(per_m, months, "near_dry", haz_idx)
    reps = []
    n = len(months)
    for _ in range(B):
        sample = list(rng.choice(months, size=n, replace=True))
        rw = rr(per_m, sample, "near_wet", haz_idx)
        rd = rr(per_m, sample, "near_dry", haz_idx)
        if np.isfinite(rw) and np.isfinite(rd) and rd > 0:
            reps.append(np.log(rw) - np.log(rd))
    reps = np.array(reps)
    return {"rr_wet": point_w, "rr_dry": point_d,
            "contrast_ratio": point_w / point_d,
            "contrast_log": float(np.log(point_w) - np.log(point_d)),
            "ci_lo": float(np.exp(np.percentile(reps, 2.5))),
            "ci_hi": float(np.exp(np.percentile(reps, 97.5))),
            "bootstrap_finite": int(len(reps))}


def main() -> int:
    per_m, cdpe_months = build_per_month()

    # --- verification against the archived pole-relative results ---
    arch = pd.read_csv(P3 / "pole_relative_results.csv")
    for _, row in arch.iterrows():
        mine = rr(per_m, cdpe_months, row["stratum"],
                  0 if row["hazard"] == "tornado_all" else 1)
        assert abs(mine - row["rr"]) < 1e-9, (row["stratum"], mine,
                                              row["rr"])
    print("pole-relative point estimates reproduce archived values")

    rows = []
    rng = np.random.default_rng(SEED)
    for haz_idx, haz, hlabel in ((0, "tornado_all", "Tornadoes"),
                                 (1, "hail_ge1in", "Hail >= 1 in")):
        full = contrast_boot(per_m, cdpe_months, haz_idx, rng)
        rows.append({"hazard": haz, "hazard_label": hlabel,
                     "variant": "all 52 CDPE months", **full})
        sub = [m for m in cdpe_months
               if m not in ("2011-04", "2011-05")]
        assert len(sub) == 50
        ex = contrast_boot(per_m, sub, haz_idx, rng)
        rows.append({"hazard": haz, "hazard_label": hlabel,
                     "variant": "excluding 2011-04 and 2011-05", **ex})
        print(hlabel, "contrast", round(full["contrast_ratio"], 3),
              "CI", round(full["ci_lo"], 3), round(full["ci_hi"], 3),
              "| excl 2011:", round(ex["contrast_ratio"], 3),
              "CI", round(ex["ci_lo"], 3), round(ex["ci_hi"], 3),
              flush=True)
    pd.DataFrame(rows).to_csv(OUT / "analysisC_pole_contrast.csv",
                              index=False)

    # --- distinct months supplying the near-wet tornado reports ---
    contrib = []
    for m in cdpe_months:
        contrib.append({"month": m,
                        "near_wet_tornado_reports":
                            int(per_m[m]["near_wet"][0]),
                        "near_dry_tornado_reports":
                            int(per_m[m]["near_dry"][0])})
    cdf = pd.DataFrame(contrib).sort_values(
        "near_wet_tornado_reports", ascending=False)
    cdf.to_csv(OUT / "analysisC_nearwet_month_contributions.csv",
               index=False)
    nz = cdf[cdf["near_wet_tornado_reports"] > 0]
    total = int(cdf["near_wet_tornado_reports"].sum())
    assert total == 447, total
    summary = {
        "near_wet_tornado_reports_total": total,
        "distinct_months_with_near_wet_reports": int(len(nz)),
        "months_2011_04_05_near_wet_reports":
            int(cdf.loc[cdf["month"].isin(["2011-04", "2011-05"]),
                        "near_wet_tornado_reports"].sum()),
        "top_month": str(cdf.iloc[0]["month"]),
        "top_month_reports": int(cdf.iloc[0]["near_wet_tornado_reports"]),
    }
    pd.DataFrame([summary]).to_csv(
        OUT / "analysisC_nearwet_month_summary.csv", index=False)
    print(summary)
    print("Phase 1 C done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
