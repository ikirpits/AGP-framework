#!/usr/bin/env python3
"""95% percentile intervals for Spearman's rho between agility (X) and governance (Y) across the 20 methods.

(1) Rater-level bootstrap: 5,000 resamples of raters with replacement within their questionnaire group, the same scheme
    and seed as agp_robustness.py. Each rater's agility and governance ratings stay together. Agility-only raters
    contribute to X only. Methods rated by both groups take the mean of the two group means. All values are unrounded.
(2) Method-level bootstrap (exploratory): 10,000 resamples of the 20 paired method-level scores.
Resamples with an undefined correlation (all resampled values tied) are counted and excluded.

Usage:
  python code/agp_spearman_ci.py AGP_dataset_anonymized.xlsx [seed]   both intervals (rating file available on request)
  python code/agp_spearman_ci.py results/agp_reproduced_results.csv [seed]    method-level interval only, from public aggregate scores
"""
import sys
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

# Paths (package folder layout): inputs default to the package folders, outputs go to ./reproduced
# (or the folder named in the AGP_OUTPUT environment variable), so the published files in results/ stay unchanged.
import os as _os
from pathlib import Path as _Path
ROOT = _Path(__file__).resolve().parent.parent
OUTDIR = _Path(_os.environ.get('AGP_OUTPUT', ROOT / 'reproduced')); OUTDIR.mkdir(parents=True, exist_ok=True)

SRC = sys.argv[1] if len(sys.argv) > 1 else 'AGP_dataset_anonymized.xlsx'
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
A = [f'A{i}' for i in range(1, 6)]
rows = []

if SRC.endswith('.csv'):
    P = pd.read_csv(SRC).sort_values('method')
    methods, x0, y0 = list(P.method), P.X.to_numpy(float), P.Y.to_numpy(float)
else:
    L = pd.read_excel(SRC, 'Ratings_long')
    methods = sorted(L.method.unique()); mi = {m: i for i, m in enumerate(methods)}; n_m = len(methods)
    grp = {}
    for g, d in L.groupby('group'):
        rs = sorted(d.rater_id.unique()); ri = {r: i for i, r in enumerate(rs)}
        S = {k: np.zeros((len(rs), n_m)) for k in ('sx', 'cx', 'sy', 'cy')}
        for r, m, c, v in zip(d.rater_id, d.method, d.criterion, d.score):
            i, j = ri[r], mi[m]
            if c in A: S['sx'][i, j] += v; S['cx'][i, j] += 1
            else: S['sy'][i, j] += v; S['cy'][i, j] += 1
        grp[g] = S
    groups = sorted(grp)

    def xy(weights):
        xs = np.full((len(groups), n_m), np.nan); ys = np.full((len(groups), n_m), np.nan)
        for k, g in enumerate(groups):
            S, w = grp[g], weights[k]
            with np.errstate(invalid='ignore', divide='ignore'):
                xs[k] = (w @ S['sx']) / (w @ S['cx']); ys[k] = (w @ S['sy']) / (w @ S['cy'])
        return np.nanmean(xs, 0), np.nanmean(ys, 0)

    x0, y0 = xy([np.ones(grp[g]['sx'].shape[0]) for g in groups])
    rng = np.random.default_rng(SEED); rb = []; undefined = 0
    for _ in range(5000):
        w = [np.bincount(rng.integers(0, grp[g]['sx'].shape[0], grp[g]['sx'].shape[0]),
                         minlength=grp[g]['sx'].shape[0]).astype(float) for g in groups]
        r = spearmanr(*xy(w))[0]
        if np.isnan(r): undefined += 1
        else: rb.append(r)
    rb = np.array(rb)
    rows.append(dict(analysis='rater-level bootstrap', resamples=5000, undefined=undefined,
                     ci_low=round(np.percentile(rb, 2.5), 3), ci_high=round(np.percentile(rb, 97.5), 3),
                     median=round(np.median(rb), 3)))

rho0, p0 = spearmanr(x0, y0)
rows.insert(0, dict(analysis='point estimate', rho=round(rho0, 4), p_two_sided=round(p0, 4), n_methods=len(x0)))
rng2 = np.random.default_rng(SEED); mb = []; undefined = 0
for _ in range(10000):
    i = rng2.integers(0, len(x0), len(x0)); r = spearmanr(x0[i], y0[i])[0]
    if np.isnan(r): undefined += 1
    else: mb.append(r)
mb = np.array(mb)
rows.append(dict(analysis='method-level bootstrap (exploratory)', resamples=10000, undefined=undefined,
                 ci_low=round(np.percentile(mb, 2.5), 3), ci_high=round(np.percentile(mb, 97.5), 3),
                 median=round(np.median(mb), 3)))
out = pd.DataFrame(rows)
print(out.to_string(index=False))
if not SRC.endswith('.csv'):
    out.to_csv(OUTDIR / 'agp_spearman_ci.csv', index=False)
