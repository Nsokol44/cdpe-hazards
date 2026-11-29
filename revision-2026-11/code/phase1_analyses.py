"""Phase 1 analyses A, B, D, E for Reviewer 1 (TAC major revision).

A (Point 4): primary NB specification on BOTH baseline catalogs
   (aligned v2.11 52-month and Arm A v2.10 46-month), same outcome
   series, sample period, and controls. Same-month (headline) and
   lagged arms.
B (Point 5): (i) reporting-era step sensitivity - the primary model
   plus a step indicator for the post-1995 era (the paper's split-era
   boundary; manuscript Section 2.2 dates the visible hail reporting
   step to 1996-1998 and the era display splits at 1996);
   (ii) primary specification fit to the prespecified secondary
   tornado outcomes F/EF1+ and F/EF2+.
D (Point 7): paired same-month vs following-month difference with the
   resampling changed from individual outcome months (submitted
   version, code/42) to common YEAR blocks for both fits.
E (smaller point): Poisson vs negative binomial CDPE estimates with
   the same year-clustered inference (the A same-month aligned fits).

All fits replicate code/34 via code/common.py. Seed 20261102, B = 2000.
Outputs: results/analysisA_*.csv, analysisB_*.csv, analysisD_*.csv,
analysisE_*.csv.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (OUT, PKG, SEED, cluster_fit, design, fit_logirr_nb,
                    fit_primary, load_design, nb_alpha)
import statsmodels.api as sm

B = 2000
HAZARDS = [("tornado_all", "Tornadoes"),
           ("hail_ge1in", "Hail >= 1 in"),
           ("heatwave_cell_days", "Heat-wave cell-days")]


def nb_row(fit, **keys):
    r = fit["families"][fit["primary_family"]]
    return {**keys, "family": fit["primary_family"],
            "dispersion_poisson": fit["dispersion_poisson"],
            "alpha_negbin": fit["alpha_negbin"], **r}


def main() -> int:
    df = load_design()
    lag = df.iloc[1:].copy()

    # ---------- A: both catalogs, primary NB spec ----------
    a_rows = []
    fits = {}
    for cat, same_col, lag_col in (("aligned_v211_52", "exp_same52",
                                    "exp_lag52"),
                                   ("armA_v210_46", "exp_armA46",
                                    "exp_lag46")):
        for ycol, hlabel in HAZARDS:
            f_same = fit_primary(df, same_col, ycol)
            fits[(cat, "same", ycol)] = f_same
            a_rows.append(nb_row(
                f_same, analysis="A", catalog=cat, timing="same-month",
                hazard=ycol, hazard_label=hlabel,
                n_exposed=int(df[same_col].sum())))
            f_lag = fit_primary(lag, lag_col, ycol)
            fits[(cat, "lagged", ycol)] = f_lag
            a_rows.append(nb_row(
                f_lag, analysis="A", catalog=cat, timing="lagged",
                hazard=ycol, hazard_label=hlabel,
                n_exposed=int(lag[lag_col].sum())))
            print("A", cat, ycol, "same",
                  round(f_same["families"]["negbin"]["irr"], 4),
                  "lag", round(f_lag["families"]["negbin"]["irr"], 4),
                  flush=True)
    pd.DataFrame(a_rows).to_csv(OUT / "analysisA_catalog_primary_nb.csv",
                                index=False)

    # ---------- E: Poisson vs NB, same-month aligned ----------
    e_rows = []
    for ycol, hlabel in HAZARDS:
        f = fits[("aligned_v211_52", "same", ycol)]
        for fam in ("poisson", "negbin"):
            r = f["families"][fam]
            e_rows.append({"hazard": ycol, "hazard_label": hlabel,
                           "family": fam, **r,
                           "dispersion_poisson": f["dispersion_poisson"],
                           "alpha_negbin": f["alpha_negbin"]})
    pd.DataFrame(e_rows).to_csv(OUT / "analysisE_poisson_vs_nb.csv",
                                index=False)

    # ---------- B(i): reporting-era step ----------
    b_rows = []
    step = (df["year"].values >= 1996).astype(float)
    for ycol, hlabel in HAZARDS:
        base = fits[("aligned_v211_52", "same", ycol)]
        rb = base["families"]["negbin"]
        X = design(df, "exp_same52", extra={"era_step_post1995": step})
        y = df[ycol].values.astype(float)
        alpha = nb_alpha(y, X)
        rc = cluster_fit(y, X, "negbin", alpha, df["year"].values)
        ci = np.exp(rc.conf_int().loc["cdpe"].values)
        cis = np.exp(rc.conf_int().loc["era_step_post1995"].values)
        b_rows.append({
            "hazard": ycol, "hazard_label": hlabel,
            "spec": "primary + era step (year >= 1996)",
            "irr_before": rb["irr"], "ci_lo_before": rb["ci_lo"],
            "ci_hi_before": rb["ci_hi"],
            "irr_after": float(np.exp(rc.params["cdpe"])),
            "ci_lo_after": float(ci[0]), "ci_hi_after": float(ci[1]),
            "p_after": float(rc.pvalues["cdpe"]),
            "step_irr": float(np.exp(rc.params["era_step_post1995"])),
            "step_ci_lo": float(cis[0]), "step_ci_hi": float(cis[1]),
            "step_p": float(rc.pvalues["era_step_post1995"]),
            "alpha_step_model": alpha})
        print("B-step", ycol, "before", round(rb["irr"], 4), "after",
              round(float(np.exp(rc.params["cdpe"])), 4), flush=True)
    pd.DataFrame(b_rows).to_csv(OUT / "analysisB_era_step.csv",
                                index=False)

    # ---------- B(ii): secondary tornado outcomes ----------
    s_rows = []
    for ycol, hlabel in (("tornado_ef1plus", "Tornadoes F/EF1+"),
                         ("tornado_ef2plus", "Tornadoes F/EF2+")):
        for timing, frame, col in (("same-month", df, "exp_same52"),
                                   ("lagged", lag, "exp_lag52")):
            f = fit_primary(frame, col, ycol)
            s_rows.append(nb_row(
                f, analysis="B", timing=timing, hazard=ycol,
                hazard_label=hlabel,
                n_exposed=int(frame[col].sum()),
                total_outcome=int(df[ycol].sum())))
            print("B-sec", ycol, timing,
                  round(f["families"]["negbin"]["irr"], 4), flush=True)
    pd.DataFrame(s_rows).to_csv(
        OUT / "analysisB_secondary_tornado_outcomes.csv", index=False)

    # ---------- D: paired difference, year-block resampling ----------
    frame = lag  # outcome months Feb 1980 - Dec 2023 (527)
    assert len(frame) == 527
    years = np.array(sorted(frame["year"].unique()))
    yr = frame["year"].values
    archived = pd.read_csv(
        PKG / "results" / "fixround2_2026-11-02"
        / "paired_difference.csv").set_index("hazard")
    d_rows = []
    for ycol, hlabel in HAZARDS:
        y = frame[ycol].values.astype(float)
        Xs, alphas, point = {}, {}, {}
        for arm, col in (("same", "exp_same52"),
                         ("lagged", "exp_lag52")):
            Xs[arm] = design(frame, col)
            alphas[arm] = nb_alpha(y, Xs[arm])
            point[arm] = fit_logirr_nb(y, Xs[arm], alphas[arm])
        rng = np.random.default_rng(SEED)
        diffs = []
        for _ in range(B):
            sampled = rng.choice(years, size=len(years), replace=True)
            idx = np.concatenate([np.where(yr == yy)[0]
                                  for yy in sampled])
            yb = y[idx]
            try:
                ls = fit_logirr_nb(yb, Xs["same"].iloc[idx],
                                   alphas["same"])
                ll = fit_logirr_nb(yb, Xs["lagged"].iloc[idx],
                                   alphas["lagged"])
                diffs.append(ls - ll)
            except Exception:
                continue
        diffs = np.array([d for d in diffs if np.isfinite(d)])
        d_point = point["same"] - point["lagged"]
        a = archived.loc[ycol]
        d_rows.append({
            "hazard": ycol, "hazard_label": hlabel,
            "irr_same": float(np.exp(point["same"])),
            "irr_lagged": float(np.exp(point["lagged"])),
            "paired_diff_log_irr": float(d_point),
            "yearblock_ci_lo": float(np.percentile(diffs, 2.5)),
            "yearblock_ci_hi": float(np.percentile(diffs, 97.5)),
            "orig_monthpaired_ci_lo": float(a["paired_diff_ci_lo"]),
            "orig_monthpaired_ci_hi": float(a["paired_diff_ci_hi"]),
            "orig_paired_diff_log_irr": float(a["paired_diff_log_irr"]),
            "alpha_same": alphas["same"],
            "alpha_lagged": alphas["lagged"],
            "bootstrap_finite": int(len(diffs))})
        print("D", ycol, "diff", round(float(d_point), 4),
              "yearblock CI", round(float(np.percentile(diffs, 2.5)), 3),
              round(float(np.percentile(diffs, 97.5)), 3),
              "finite", len(diffs), flush=True)
    pd.DataFrame(d_rows).to_csv(OUT / "analysisD_paired_yearblock.csv",
                                index=False)
    print("Phase 1 A/B/D/E done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
