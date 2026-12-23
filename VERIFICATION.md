# Verifying the headline results from the public files

The checks below use only the files in this package. They do not need the restricted anonymized workbook. Run every command from the top folder of the package. Outputs are written to the folder reproduced/ in the top folder of the package, so the published files in results/ stay unchanged. Rater-level ratings are not part of this package (see Data access in [README.md](README.md)).

## Setup

```
pip install -r requirements.txt
```

Statistical commands tested with Python 3.13, pandas 3.0.5, numpy 2.5.3, scipy 1.18.1 and openpyxl 3.1.5. The figure script (figures/AGP_Fig5_make_figure.py) was tested with matplotlib 3.11.2 and openpyxl 3.1.5.

## 1. Mean scores, gap, Wilcoxon test, correlation and quadrants

```
python code/agp_verify_aggregate.py
```

The script recomputes X, Y and GABS from the criterion means in results/agp_method_results.csv and checks them against the values stored in the file. Expected output:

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
python code/agp_weight_sensitivity_aggregate.py
```

Uses 10,000 Dirichlet weight draws (seed 2026). Expected key values:

- The mean gap is negative in every draw. Its largest (least negative) value is -0.339, the median is -0.724.
- The number of methods with lower governance than agility ranges from 11 to 20, with a median of 14.
- SAFe ranks first in 66.2% of draws.

## 3. Method-level interval for the agility-governance correlation

```
python code/agp_spearman_ci.py results/agp_reproduced_results.csv
```

Expected output: point estimate rho = -0.0556 (p = 0.8158), exploratory method-level bootstrap interval from -0.453 to 0.335 (10,000 resamples). The rater-level interval (-0.18 to 0.09) needs the restricted anonymized workbook.

## Figure generation (not a statistical check)

```
python figures/AGP_Fig5_make_figure.py figures/AGP_Fig5_GABS.xlsx reproduced/AGP_Fig5_GABS
```

Draws Fig. 5 from figures/AGP_Fig5_GABS.xlsx. It reads the plotted scores and intervals from the workbook and computes no statistic, so it is not one of the verification commands above.

## Rating cards (not a statistical check)

```
python instruments/rating_cards/source/check_text.py
```

Compares the text of the ten re-rendered rating cards with instruments/AGP_questionnaire.md. Expected output: 7 of 7 items match for each criterion, then "All items match". The instructions for redrawing the cards are in [instruments/rating_cards/README.md](instruments/rating_cards/README.md).

## What needs the restricted workbook

Reliability (alpha, ICC), the rater-level bootstrap, split-half and leave-one-rater-out stability, and the cap scenarios need the restricted anonymized workbook. Their outputs are included in results/ (see the File inventory in [README.md](README.md)).
