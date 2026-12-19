# Verifying the headline results from the public files

The checks below use only the files in this repository. They do not need the restricted anonymized workbook. Rater-level ratings are not part of this package (see Data access in README.md).

## Setup

```
pip install -r requirements.txt
```

Statistical commands tested with Python 3.13, pandas 3.0.5, numpy 2.5.3, scipy 1.18.1 and openpyxl 3.1.5. The figure script (AGP_Fig5_make_figure.py) was tested with matplotlib 3.11.2 and openpyxl 3.1.5.

## 1. Mean scores, gap, Wilcoxon test, correlation and quadrants

```
python agp_verify_aggregate.py
```

The script recomputes X, Y and GABS from the criterion means in agp_method_results.csv and checks them against the values stored in the file. Expected output:

```
All methods: n=20 X=3.4109 Y=2.6649 gap=-0.7459 Wilcoxon W=32 exact p=0.00486 lower on governance=14/20 Spearman=-0.056 (p=0.8158)
  quadrants: {'Integrated Frontier': 5, 'Agile-First': 11, 'Governance-Heavy': 1, 'Baseline': 3}
  largest difference from the file: X 6.00e-10, Y 6.00e-10, GABS 5.90e-10
Excluding KIBO: n=19 X=3.3914 Y=2.6256 gap=-0.7657 Wilcoxon W=30 exact p=0.00714 lower on governance=13/19 Spearman=-0.077 (p=0.7534)
  quadrants: {'Integrated Frontier': 4, 'Agile-First': 11, 'Governance-Heavy': 1, 'Baseline': 3}
Quadrant changes when excluding G1: 1 | G4: 1 | G1 and G4: 2
```

The gap is Y minus X (governance minus agility).

## 2. Criterion-weight sensitivity

```
python agp_weight_sensitivity_aggregate.py
```

Uses 10,000 Dirichlet weight draws (seed 2026). Expected key values:

- The mean gap is negative in every draw. Its largest (least negative) value is -0.339, the median is -0.724.
- The number of methods with lower governance than agility ranges from 11 to 20, with a median of 14.
- SAFe ranks first in 66.2% of draws.

## 3. Method-level interval for the agility-governance correlation

```
python agp_spearman_ci.py agp_reproduced_results.csv
```

Expected output: point estimate rho = -0.0556 (p = 0.8158), exploratory method-level bootstrap interval from -0.453 to 0.335 (10,000 resamples). The rater-level interval (-0.18 to 0.09) needs the restricted anonymized workbook.

## Figure generation (not a statistical check)

```
python AGP_Fig5_make_figure.py AGP_Fig5_GABS.xlsx AGP_Fig5_GABS
```

Draws Fig. 5 from AGP_Fig5_GABS.xlsx. It reads the plotted scores and intervals from the workbook and computes no statistic, so it is not one of the verification commands above.

## What needs the restricted workbook

Reliability (alpha, ICC), the rater-level bootstrap, split-half and leave-one-rater-out stability, and the cap scenarios need the restricted anonymized workbook. Their outputs are included as CSV files (see the Files table in README.md).
