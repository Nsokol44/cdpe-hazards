"""Phase 2 (Reviewer 1, Point 1): SPC distinct-tornado rerun.

Source: NOAA/NWS Storm Prediction Center, Severe Weather Database,
file 1950-2025_actual_tornadoes.csv ("Single tracks. No state
segments or continuing county info"), downloaded 2026-11-29 from
https://www.spc.noaa.gov/wcm/data/1950-2025_actual_tornadoes.csv
into tac/revision-2026-11/data/. Provenance (size, MD5) is computed
from the file on disk and written to the outputs.

Build (documented to mirror the manuscript's outcome definition):
  * one row per tornado track in this file (sg == 1 throughout;
    the companion _all_tornadoes.csv is the segment-level dump and
    was NOT used);
  * sample period January 1980 to December 2023 (yr/mo columns,
    the tornado's begin month, as in Storm Events BEGIN_YEARMONTH);
  * study domain by BEGIN coordinates (slat/slon): 25-50 N,
    125-66 W, the manuscript's box. Every 1980-2023 row carries
    begin coordinates, so the manuscript's county-centroid fallback
    is never needed; off-CONUS records present in the file (AK, HI,
    PR) fall outside the box and are excluded, as in the paper;
  * all F/EF ratings counted, including mag = -9 (unknown), exactly
    as the manuscript's primary metric counts all tornado reports.
Refit: the primary NB specification (code/common.py, replicating
code/34) on the distinct-tornado monthly counts, same-month and
lagged, beside the segment-count fits on the same frames.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import OUT, REV, fit_primary, load_design

DATA = REV / "data" / "1950-2025_actual_tornadoes.csv"
LAT_MIN, LAT_MAX, LON_MIN, LON_MAX = 25.0, 50.0, -125.0, -66.0


def main() -> int:
    raw_bytes = DATA.read_bytes()
    prov = {"source_url": "https://www.spc.noaa.gov/wcm/data/"
                          "1950-2025_actual_tornadoes.csv",
            "source_page": "https://www.spc.noaa.gov/wcm/ (Severe "
                           "Weather Database Files, 1950-2025)",
            "file_name": DATA.name,
            "retrieval_date": "2026-11-29",
            "size_bytes": len(raw_bytes),
            "md5": hashlib.md5(raw_bytes).hexdigest()}
    spc = pd.read_csv(DATA, low_memory=False)
    diag = {"file_rows_total": int(len(spc))}
    sub = spc[(spc["yr"] >= 1980) & (spc["yr"] <= 2023)].copy()
    diag["rows_1980_2023"] = int(len(sub))
    diag["sg_values"] = {str(k): int(v) for k, v in
                         sub["sg"].value_counts().items()}
    diag["dup_yr_om_pairs"] = int(sub.duplicated(subset=["yr", "om"])
                                  .sum())
    diag["rows_missing_begin_coords"] = int(
        ((sub["slat"] == 0) | (sub["slon"] == 0)).sum())
    in_box = sub[(sub["slat"] >= LAT_MIN) & (sub["slat"] <= LAT_MAX)
                 & (sub["slon"] >= LON_MIN) & (sub["slon"] <= LON_MAX)]
    diag["rows_in_domain_box"] = int(len(in_box))
    diag["rows_outside_box"] = int(len(sub) - len(in_box))
    in_box = in_box.assign(
        month=in_box["yr"].astype(str) + "-"
        + in_box["mo"].astype(str).str.zfill(2))
    monthly = in_box.groupby("month").size().rename(
        "tornado_distinct_spc").reset_index()
    distinct_total = int(monthly["tornado_distinct_spc"].sum())
    diag["distinct_tornado_total_1980_2023_domain"] = distinct_total

    df = load_design()
    # months with no in-domain SPC tornado are absent from the
    # groupby; reindex onto the 528 design months with zero fill
    monthly = monthly.set_index("month").reindex(
        df["month"]).fillna(0).reset_index()
    monthly["tornado_distinct_spc"] = (
        monthly["tornado_distinct_spc"].astype(int))
    diag["months_with_zero_distinct"] = int(
        (monthly["tornado_distinct_spc"] == 0).sum())
    monthly.to_csv(OUT / "phase2_spc_monthly_distinct.csv", index=False)
    seg_total = int(df["tornado_all"].sum())
    diag["segment_series_total_manuscript"] = seg_total
    diag["distinct_to_segment_ratio"] = distinct_total / seg_total
    df = df.merge(monthly, on="month", how="left", validate="one_to_one")
    assert df["tornado_distinct_spc"].notna().all()
    df["tornado_distinct_spc"] = df["tornado_distinct_spc"].astype(int)
    lag = df.iloc[1:].copy()

    rows = []
    for outcome, olabel in (("tornado_all", "Storm Events entries "
                                            "(segments)"),
                            ("tornado_distinct_spc",
                             "SPC distinct tornadoes")):
        for timing, frame, col in (("same-month", df, "exp_same52"),
                                   ("lagged", lag, "exp_lag52")):
            f = fit_primary(frame, col, outcome)
            r = f["families"][f["primary_family"]]
            rows.append({"outcome": olabel, "timing": timing,
                         "family": f["primary_family"],
                         "dispersion_poisson": f["dispersion_poisson"],
                         "alpha_negbin": f["alpha_negbin"], **r})
            print(olabel, timing, f["primary_family"],
                  round(r["irr"], 4), round(r["ci_lo"], 3),
                  round(r["ci_hi"], 3), flush=True)
    pd.DataFrame(rows).to_csv(OUT / "phase2_distinct_vs_segments.csv",
                              index=False)
    out = {"provenance": prov, "diagnostics": diag}
    (OUT / "phase2_provenance.json").write_text(json.dumps(out,
                                                          indent=2))
    print(json.dumps(out, indent=2))
    print("Phase 2 done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
