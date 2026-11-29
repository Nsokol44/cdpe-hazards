"""Shared model code for the TAC revision analyses (Phases 1-2).

Replicates the primary specification of the submitted paper
(code/34_glm_models.py) exactly:
  monthly count ~ const + CDPE indicator + calendar-month fixed effects
  (11 dummies, January dropped) + linear year term (year - 2001.5) + ONI.
  * Poisson GLM first; Pearson dispersion = chi2 / df_resid.
  * Negative binomial: alpha estimated by maximum likelihood with
    statsmodels' discrete NegativeBinomial, then a GLM with the
    NegativeBinomial family at that alpha (NB2).
  * Primary intervals: cluster-robust by year (cov_type='cluster',
    groups=year).
Deterministic. Deps: numpy, pandas, statsmodels.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.discrete.discrete_model import NegativeBinomial

REV = Path(__file__).resolve().parents[1]
PKG = REV.parents[1]
P3 = PKG / "results" / "phase3_2026-11-02"
AAS_RES = PKG.parent / "cdpe-hazards-aas" / "results"
OUT = REV / "results"
SEED = 20261102


def load_design():
    """The Phase 3 design table (528 months) plus the prespecified
    secondary tornado outcome series from monthly_series_all.csv."""
    df = pd.read_csv(P3 / "design_monthly.csv")
    ms = pd.read_csv(AAS_RES / "monthly_series_all.csv")
    extra = ms[["month", "tornado_ef1plus", "tornado_ef2plus"]]
    df = df.merge(extra, on="month", how="left", validate="one_to_one")
    assert len(df) == 528
    assert int(df["tornado_ef1plus"].sum()) == 25533
    assert int(df["tornado_ef2plus"].sum()) == 7958
    assert int(df["tornado_all"].sum()) == 54607
    # lagged exposure for the Arm A (v2.10, 46-month) catalog, built the
    # same way code/32 built exp_lag52: label of month t attaches to t+1
    lab = np.zeros(len(df), dtype=int)
    idx = {m: i for i, m in enumerate(df["month"])}
    for t in df.loc[df["exp_armA46"] == 1, "month"]:
        i = idx[t]
        if i + 1 < len(df):
            lab[i + 1] = 1
    df["exp_lag46"] = lab
    return df


def design(frame, expcol, extra=None):
    X = pd.get_dummies(frame["cal"], prefix="m", drop_first=True
                       ).astype(float)
    X.insert(0, "cdpe", frame[expcol].values.astype(float))
    X.insert(0, "const", 1.0)
    X["year_c"] = frame["year"].values - 2001.5
    X["oni"] = frame["oni"].values
    if extra:
        for name, values in extra.items():
            X[name] = np.asarray(values, dtype=float)
    return X


def cluster_fit(y, X, family_name, alpha, groups):
    fam = (sm.families.Poisson() if family_name == "poisson"
           else sm.families.NegativeBinomial(alpha=alpha))
    return sm.GLM(y, X, family=fam).fit(
        cov_type="cluster", cov_kwds={"groups": groups})


def fit_primary(frame, expcol, ycol, extra=None):
    """Fit Poisson and (if triggered) NB exactly as code/34 does.
    Returns dict with dispersion, alpha, and per-family cluster-robust
    CDPE results."""
    X = design(frame, expcol, extra=extra)
    y = frame[ycol].values.astype(float)
    groups = frame["year"].values
    pois = sm.GLM(y, X, family=sm.families.Poisson()).fit()
    disp = float(pois.pearson_chi2 / pois.df_resid)
    out = {"dispersion_poisson": disp, "alpha_negbin": None,
           "primary_family": "poisson", "families": {}}
    rc = cluster_fit(y, X, "poisson", None, groups)
    ci = np.exp(rc.conf_int().loc["cdpe"].values)
    out["families"]["poisson"] = {
        "irr": float(np.exp(rc.params["cdpe"])),
        "cluster_se": float(rc.bse["cdpe"]),
        "ci_lo": float(ci[0]), "ci_hi": float(ci[1]),
        "p": float(rc.pvalues["cdpe"])}
    if disp > 1.5:
        nb_ml = NegativeBinomial(y, X).fit(disp=0)
        alpha = float(nb_ml.params.iloc[-1])
        rc = cluster_fit(y, X, "negbin", alpha, groups)
        ci = np.exp(rc.conf_int().loc["cdpe"].values)
        out["families"]["negbin"] = {
            "irr": float(np.exp(rc.params["cdpe"])),
            "cluster_se": float(rc.bse["cdpe"]),
            "ci_lo": float(ci[0]), "ci_hi": float(ci[1]),
            "p": float(rc.pvalues["cdpe"])}
        out["alpha_negbin"] = alpha
        out["primary_family"] = "negbin"
    return out


def nb_alpha(y, X):
    nb_ml = NegativeBinomial(y, X).fit(disp=0)
    return float(nb_ml.params.iloc[-1])


def fit_logirr_nb(y, X, alpha):
    fam = sm.families.NegativeBinomial(alpha=alpha)
    return float(sm.GLM(y, X, family=fam).fit().params["cdpe"])
