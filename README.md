# AGP data and code package

Supporting material for "The agility-governance gap in software development methods: A multi-rater comparative assessment" (Journal of Systems and Software).

The Agility-Governance Positioning (AGP) framework is a comparative assessment framework for examining the delivery agility and IS audit and governance capabilities prescribed by software development methods. It comprises conceptual foundations, an assessment instrument, a scoring and positioning model, and an application protocol. It documents the AGP framework and its empirical application, including the AGP matrix.

The assessment instrument comprises ten criteria with anchored five-point rating scales and is administered through questionnaires supported by standardized evidence cards. Within the scoring and positioning model, the AGP matrix represents method positions and their quadrant classifications. To support comparative ranking, the Governance-Agility Balance Score (GABS) combines the two dimension scores into a composite indicator using their harmonic mean.

## Files

| File | Content |
|---|---|
| agp_method_results.csv | Per-method results at full precision: mean score on each of the ten criteria, X (agility), Y (governance), GABS, rank, bootstrap limits and quadrant for the 20 methods |
| agp_weight_sensitivity_aggregate.py | Random (10,000 Dirichlet draws, seed 2026) and extreme criterion-weight analysis from the public criterion means. Gives the same results as agp_weight_sensitivity.py on the restricted workbook |
| agp_verify_aggregate.py | Recomputes X, Y and GABS from the criterion means and the headline results (mean scores, gap, exact Wilcoxon test, Spearman correlation, quadrant counts, KIBO-exclusion sensitivity, exclusion of G1 and G4) from agp_method_results.csv, without rater-level data |
| VERIFICATION.md | Step-by-step check of the headline results from the public files only, with the expected output of each command |
| agp_reproduce.py | Reproduces X, Y, GABS, quadrants, ranks, the Wilcoxon test and the X-Y Spearman correlation from the restricted anonymized workbook (see Data access) |
| agp_verify.py | Independent Python bootstrap (5,000 resamples) that cross-checks the GABS, X and Y intervals and rank limits produced by Code.gs, and writes agp_quadrant_probabilities.csv |
| agp_reliability.py | Ordinal alpha, ICC(A,1) and ICC(A,k) with 95% confidence intervals, rater-pair agreement, split-half and leave-one-rater-out stability, from the restricted anonymized workbook (reproduces Table 5 and Supplementary Table S1). The intervals follow McGraw and Wong (1996a, Psychological Methods 1 (1), 30–46, https://doi.org/10.1037/1082-989X.1.1.30), case 2A, with the correction in McGraw and Wong (1996b, Psychological Methods 1 (4), 390, https://doi.org/10.1037/1082-989X.1.4.390). They agree with the pingouin implementation to machine precision; pingouin is not needed to run the script |
| Code.gs | Google Apps Script used in the rating workbook, kept as run in the study (its menu still uses the earlier name AGPM): bootstrap, split-half agreement, quadrant stability, sensitivity and bias tabs (seed 2026, 5,000 resamples) |
| agp_weight_sensitivity.py | Random-weight robustness analysis (10,000 Dirichlet draws, seed 2026) read from the restricted anonymized workbook |
| agp_caps_sensitivity.py | Optional-element cap scenarios (Supplementary Table S5), computed from the ratings and instruments/AGP_caps_classification.csv; writes agp_caps_scenarios.csv |
| agp_robustness.py | Median aggregation, exclusion of G1 and G4, and alternative quadrant thresholds (2.75, 2.5, 3.25, 3.5) with bootstrap stability; writes agp_robustness_scenarios.csv, agp_threshold_stability_python.csv and the Python rows of agp_threshold_stability_by_method.csv |
| agp_kibo_exclusion.py | Sensitivity analysis excluding KIBO (a method developed by the authors) from the comparative set, with the exact Wilcoxon test, the X-Y correlation, quadrant counts and ranking agreement; writes agp_kibo_exclusion.csv |
| agp_kibo_exclusion.csv | Output of agp_kibo_exclusion.py |
| agp_spearman_ci.py | 95% percentile intervals for Spearman's correlation between agility and governance: a rater-level bootstrap (5,000 resamples within groups, seed 2026) and an exploratory method-level bootstrap of the 20 paired scores (10,000 resamples). With agp_reproduced_results.csv as input it computes the method-level interval only; writes agp_spearman_ci.csv |
| agp_spearman_ci.csv | Output of agp_spearman_ci.py |
| AGP_literature_screening_records.csv | The 276 unique records from the structured literature search, with results as of its closing date of 31 October 2026 (317 refined records, 41 duplicates removed, 36 across databases and 5 within a database), with the outcome for each (excluded at title and abstract, not retrieved, excluded at full text, or included), the criterion code and a short note |
| AGP_citation_audit.xlsx | Citation audit of the manuscript against the 276 screened records: 74 included studies, all cited in the main text and listed in Supplementary Table S3, and 202 screened-out records absent from the reference list |
| AGP_deduplication_map.csv | The original records that were merged (41 removed), with database, title, year and DOI, keyed by record_no of the screening file |
| AGP_search_queries.md | The search expressions used in ACM, Scopus and IEEE Xplore, with initial and refined counts |
| AGP_prisma_counts.csv | The selection counts of the PRISMA flow in machine-readable form |
| agp_caps_scenarios.csv | Output of agp_caps_sensitivity.py |
| agp_threshold_stability_by_method.csv | Share of 5,000 bootstrap resamples in which each of the 20 methods keeps its quadrant at thresholds 2.5, 2.75, 3.0, 3.25 and 3.5, for two implementations kept separately. Code.gs rows are the exact shares from tab 4 of the rating workbook (seed 2026), which are the values reported in the manuscript. Python rows are unrounded too (agp_robustness.py, seed 2026) and serve as an independent cross-check. The two random generators differ, so individual shares can differ by up to about 1.5 percentage points, while the counts of methods at 90% or more agree at every threshold |
| agp_threshold_stability.csv | Summary per threshold from the Code.gs rows (the values reported in the manuscript): methods with at least 90 percent quadrant stability, number of Integrated Frontier methods and the lowest stability among them |
| agp_threshold_stability_python.csv | The same summary from the Python cross-check (agp_robustness.py, seed 2026) |
| AGP_academic_background_summary.csv | Aggregate frequencies of self-reported academic background by group (Supplementary Table S4). Not in the participant tab, to limit disclosure risk |
| Supplementary_Table_S1_criterion_level.csv | Criterion-level agreement statistics (Supplementary Table S1 of the manuscript), with 95% confidence intervals for ICC(A,1) and ICC(A,k). Output of agp_reliability.py |
| agp_reliability_panel_level.csv | Panel-level agreement and reliability (Table 5 of the manuscript), with 95% confidence intervals for ICC(A,1) and ICC(A,k). Alpha targets are the 55 method-criterion cells of a panel, ICC targets the 11 methods it rated. Output of agp_reliability.py |
| AGP_Table2_research_design.xlsx | Editable version of Table 2 (research design) |
| AGP_Fig1_framework.pptx, AGP_Fig1_framework.svg, AGP_Fig1_framework.png | Fig. 1 of the manuscript: the AGP framework architecture and the AGP matrix (editable PowerPoint source, vector and 600 dpi versions). Contains no data |
| AGP_Fig3_rater_profile.xlsx | Rater profile by questionnaire group (academic background, experience, role) with the native Excel chart behind Fig. 3. Aggregate counts only, as in Supplementary Table S4 |
| AGP_Fig4_positioning_matrix.xlsx, AGP_Fig5_GABS.xlsx, AGP_Fig6_heatmap.xlsx | Native Excel versions of the AGP matrix (Fig. 4), the GABS ranking figure (Fig. 5) and the criterion heatmap (Fig. 6), with the criterion means and formulas behind them (rater-level ratings removed) |
| AGP_Fig5_make_figure.py | Draws Fig. 5 (GABS rankings) from AGP_Fig5_GABS.xlsx and writes PNG (600 dpi), PDF and SVG at the size of the manuscript figure; reports the font used |
| instruments/ | Text of the four questionnaire forms (Groups A and B, sessions 1 and 2: consent, instructions, scales, item structure), the 200 evidence cards with sources (AGP_evidence_cards.csv) and the author classification of the 80 governance cells as prescribed, optional or tailorable (AGP_caps_classification.csv, with the basis and the card sources). Extracted from the Jotforms. No responses or emails |
| Agility_criteria_cards.pptx, Governance_criteria_cards.pptx | The anchored five-point rating scales of the ten criteria shown to raters. The 200 method-specific evidence cards are in instruments/AGP_evidence_cards.csv |

License: scripts under MIT (LICENSE), data and documentation under CC BY 4.0 (DATA_LICENSE.md).

## Data access

The questionnaire consent promised that findings would be presented in summary form. For this reason the rater-level ratings (AGP_dataset_anonymized.xlsx, including participant roles and experience) are not published in this repository. This package contains the code, the assessment instrument and questionnaires, the evidence cards, and the aggregate results. Requests for access to the restricted anonymized workbook may be considered subject to the original consent conditions and applicable institutional requirements.

Without the workbook, run `python agp_verify_aggregate.py` to recompute the headline results, the KIBO exclusion and the exclusions of G1, G4 and both from agp_method_results.csv, and `python agp_weight_sensitivity_aggregate.py` for the random and extreme criterion weights. `python agp_spearman_ci.py agp_reproduced_results.csv` reproduces the method-level interval for the agility-governance correlation. Reliability, bootstrap, split-half, leave-one-rater-out and cap analyses need the restricted anonymized workbook.

## Quick start (public data)

```
pip install -r requirements.txt
python agp_verify_aggregate.py
python agp_weight_sensitivity_aggregate.py
python agp_spearman_ci.py agp_reproduced_results.csv
```

These three commands need only the files in this repository. VERIFICATION.md lists the expected output.

## Run order

The scripts below use the restricted workbook AGP_dataset_anonymized.xlsx, which is not included in this repository.

```
pip install -r requirements.txt
python agp_reproduce.py AGP_dataset_anonymized.xlsx
python agp_verify.py AGP_dataset_anonymized.xlsx 2026
python agp_weight_sensitivity.py AGP_dataset_anonymized.xlsx
python agp_reliability.py AGP_dataset_anonymized.xlsx
python agp_caps_sensitivity.py AGP_dataset_anonymized.xlsx
python agp_robustness.py AGP_dataset_anonymized.xlsx
python agp_kibo_exclusion.py AGP_dataset_anonymized.xlsx
python agp_spearman_ci.py AGP_dataset_anonymized.xlsx
```

All scripts were run in a clean Python 3.13 virtual environment created with `pip install -r requirements.txt`, using the pinned library versions (pandas 3.0.5, numpy 2.5.3, scipy 1.18.1, openpyxl 3.1.5). The figure script (AGP_Fig5_make_figure.py) was tested with matplotlib 3.11.2 and openpyxl 3.1.5.

Expected primary results: mean X 3.4109, mean Y 2.6649, mean gap -0.7459 (convention: gap = Y - X, governance minus agility), Wilcoxon exact p = 0.00486 (W = 32), normal approximation p = 0.0064, Spearman rho = -0.0556 (p = 0.8158). SAFe ranks first (GABS 3.898), DevOps second, KIBO third. FDD (2.7777) ranks 10 and Kanban (2.7775) ranks 11, using unrounded GABS.

## Figure generation (separate from the statistical verification)

```
python AGP_Fig5_make_figure.py AGP_Fig5_GABS.xlsx AGP_Fig5_GABS --strict
```

Draws Fig. 5 from the data in AGP_Fig5_GABS.xlsx. The script prints the font it used. With --strict it stops unless that font is Times New Roman. It reproduces the figure and does not recompute any statistic.

## Notes

- Bootstrap intervals in the Results tab come from Code.gs (JavaScript random generator, seed 2026). agp_verify.py uses a different generator, so the limits differ slightly. With seed 2026 the largest absolute differences between the two implementations are 0.012 (lower) and 0.012 (upper) for X, 0.013 and 0.012 for Y, and 0.012 and 0.010 for GABS, and the lower percentile rank differs by one position for 2 methods (upper: none). The rank limits are the 2.5th and 97.5th percentiles of the bootstrap ranks.
- Rater identifiers are random. Emails, comments and free text are not included. Roles with fewer than three raters are shown as Other in the restricted workbook.
- The Apps Script reads a private tab (Form responses) that contains emails and is not part of this package. The restricted anonymized workbook contains the resulting practitioner ratings.
- Submitted scores were retained without imputing missing ratings. Where a rater submitted more than once for the same group and session, the latest valid submission was retained. Test responses were excluded.
- The relevant figure workbooks recalculate X, Y and GABS from the criterion means they contain, with rankings based on unrounded GABS. Bootstrap limits in them are inputs copied from Code.gs. The last column of the Fig. 4 workbook is the exact share of the 5,000 Code.gs resamples in which a method stays in its quadrant at the 3.0 threshold, as in tab 4 of the rating workbook. agp_verify.py reproduces these shares with a different random generator, so they can differ by about one percentage point (for example DevOps 99.3% against 99.5%).
- agp_reliability.py uses seed 2026 for the split-half splits. Its mean split-half rho (0.967) and fifth percentile (0.931) differ by 0.001 from the Code.gs values (0.966 and 0.932) because the generators differ. It also reports that the top three methods are unchanged in all 88 leave-one-rater-out runs.
- The rating scales, consent text and evidence cards shown to raters are in instruments/ and in the two criteria-card pptx files. The stored form responses contain emails and are not part of this package.

## Reproducibility coverage

Structured literature search: the result counts are in Fig. 2 of the manuscript, and the search expressions and the list of included studies are in the supplementary material (Section S2 and Supplementary Table S3). AGP_literature_screening_records.csv lists every unique record with its outcome: 276 records screened, 114 excluded at title and abstract, 162 reports sought for full-text retrieval, 66 not retrieved, 96 assessed, 22 excluded at full text (EC1 7, EC2 8, EC3 5, not in English 2) and 74 included. This list belongs to the structured literature search, with results as of its closing date of 31 October 2026. It is separate from the method-specific documentary sources of the evidence cards (instruments/AGP_evidence_cards.csv).

Reproduced from the restricted workbook with the scripts in this package (the headline results can also be checked from the public aggregate file): X, Y, GABS, ranks, quadrants, Wilcoxon and Spearman tests, panel-level and criterion-level alpha and ICC, pairwise agreement, bootstrap intervals and quadrant probabilities, split-half and leave-one-rater-out stability, random and extreme criterion weights, and the optional-element cap scenarios, median aggregation, the exclusion of G1 and G4, the alternative quadrant thresholds, and the exclusion of KIBO from the comparative set.
Still requiring the original rating workbook (Code.gs reads a private tab with emails): the exploratory governance-expertise comparison, which is not reproducible from the aggregate files because the participant attributes needed to identify the specialist subgroup are withheld to protect confidentiality.
Quadrant stability is classified on unrounded shares and rounded only for presentation. Code.gs stores the exact share of the 5,000 resamples (seed 2026). The counts of methods with at least 90 percent stability are 18, 18, 16, 15 and 16 at 3.0, 2.75, 2.5, 3.25 and 3.5 in both Code.gs and agp_robustness.py, as reported in the manuscript. At 3.25, PRINCE2 Agile is just below the line (89.98 percent in Code.gs, 89.76 percent in Python).

## Provenance

- Ratings were collected with four online forms (Jotform: Groups A and B, sessions 1 and 2) and exported to a Google Sheet. The authors cleaned the data, applied the sample rules described in Section 4.4 of the manuscript and removed emails and free text to create the restricted anonymized workbook.
- The original analysis was run in Google Apps Script (Code.gs). The Python scripts in this package recompute the reported results from the restricted anonymized workbook, and the authors ran them and compared the output with the manuscript.
- Generative AI tools (Claude) were used to help transfer the exports into the analysis workbook and to prepare scripts, figure files and this documentation, as declared in the manuscript. The authors ran and checked all outputs.
