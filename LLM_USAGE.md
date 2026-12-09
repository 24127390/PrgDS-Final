# LLM Usage Log

This log records significant uses of AI assistants during the project, including explanations, troubleshooting, review, and the targeted changes described below. The team is responsible for reviewing, verifying, and understanding all submitted code and conclusions.

---

## Member: Thạch Cao Phong (24127101) — Data Preparation, RQ3 & RQ4

### 1. Project Setup & Git Workflow
- **Tool:** Gemini
- **What was asked:** How to structure the repository folders (`data/raw`, `data/processed`, `src`, `notebooks`), configure `.gitignore` to exclude large CSV files, export a clean `environment.yml` from Conda, and resolve Git branch/merge workflows on macOS.
- **How the output was used / modified:** Used the suggested shell commands to initialize the directory layout and branch workflow, and adapted paths to match `PrgDS-Final`.

### 2. Data Exploration & Encoding Troubleshooting (`01_collection_exploration.ipynb`, `src/data_cleaning.py`)
- **Tool:** Gemini
- **What was asked:** Why `pd.read_csv()` raised `UnicodeDecodeError` / `KeyError` on the first column (`ï»¿Restaurant ID`) and corrupted currency symbols in `Zomato Restaurant Dataset.csv`, and how to structure reusable cleaning functions.
- **How the output was used / modified:** Understood UTF-8 BOM (`utf-8-sig`) handling; wrote and verified `load_raw_data()` and `clean_zomato_data()` in `src/data_cleaning.py` after inspecting actual column names, row counts, `Country Code` × `Currency` mismatches, and zero/missing value anomalies.

### 3. Statistical Analysis & Robustness Checks for RQ3 (`04_rq3_cost_and_ratings.ipynb`, `src/feature_engineering.py`)
- **Tool:** Gemini
- **What was asked:** How to compare restaurant cost across different currencies without direct currency conversion, how to compute non-parametric tests (Spearman rank correlation, Kruskal-Wallis) and bootstrap confidence intervals in Python/SciPy, and how to test for confounding variables (`Price range`, `City`).
- **How the output was used / modified:** Implemented within-market percentile ranking (`cost_pct_rank`), subgroup `pivot_table` heatmaps, and multi-threshold sensitivity checks (`min_market_size`, `Votes >= 10`). Refined the interpretation to distinguish observational correlation from causation and documented the Simpson's Paradox pattern across `Price range` tiers.

### 4. Leakage-Free Machine Learning Pipeline for RQ4 (`05_rq4_ml_rating_prediction.ipynb`)
- **Tool:** Gemini
- **What was asked:** How to prevent target and distributional data leakage when predicting pre-launch restaurant ratings, how to avoid brand overlap across train/test splits using `GroupShuffleSplit` and `GroupKFold`, and how to implement a custom scikit-learn transformer inside a `Pipeline`.
- **How the output was used / modified:** Excluded post-launch/target-derived features (`Rating color`, `Rating text`, `Votes`, venue IDs) and raw cross-currency cost, implemented `WithinCountryCostTransformer` inside `ColumnTransformer` so cost percentiles are fitted strictly on training folds, tuned models with `GridSearchCV`, evaluated once on the test set, and verified all reported metrics directly against the executed notebook outputs.

---

## Member: Hưng (Nguyen Huu Ngoc Hung, 24127390) — RQ1, RQ2 & Project Documentation

### 1. Project Setup, Dataset Preparation & Requirements Review
- **Tool:** GitHub Copilot
- **What was asked:** How to organize the project repository, identify the dataset source and license information to document, configure the `progds` Conda environment, and verify the downloaded CSV before analysis. I also asked Copilot to compare the collection-exploration notebook versions and later review the project against the assignment requirements
- **How the output was used / modified:** I selected the v2 collection notebook, documented the dataset download instructions in `README.md`, and used the environment and schema checks in the exploration notebook. Copilot reviewed the README and pointed out requirement coverage and omissions; I wrote the README content, verified the reported figures against the notebook outputs, and remained responsible for checking all factual claims. I also asked Copilot to put this usage log into the same numbered format as Phong's entries

### 2. RQ1 — Cuisine Diversity and Ratings (`02_rq1_cuisine_diversity.ipynb`)
- **Tool:** GitHub Copilot
- **What was asked:** Why missing `Cuisines` records should not be counted as one cuisine, how to interpret the observed correlations, and whether the written conclusions matched the notebook outputs.
- **How the output was used / modified:** I excluded the nine records with missing cuisine values from cuisine-count analysis and checked the reported Spearman correlations (`ρ = 0.118` overall and `ρ = 0.104` after limiting cuisine counts to 1–5). I used Copilot's explanations to review the interpretation and describe the result as an association rather than a causal effect

### 3. RQ2 — Restaurant Services and Ratings (`03_rq2_restaurant_services.ipynb`)
- **Tool:** GitHub Copilot
- **What was asked:** How to interpret differences between pooled results, the large-city subset, and the Ridge model's reference-profile predictions, and how to explain the row-count change after the city filter
- **How the output was used / modified:** I checked that the large-city filter retained 5,785 of 7,403 rated restaurants and kept the estimates distinct: the overall online-delivery difference (`−0.086`), the large-city raw difference (`+0.090`), and the Ridge reference-profile estimate (`+0.066`). The notebook describes these as different observational summaries, not causal effects

### 4. Targeted RQ3/RQ4 Review and Environment Troubleshooting
- **Tool:** GitHub Copilot
- **What was asked:** In a later review, I asked Copilot to check RQ3 and RQ4, help fix issues in those notebooks, and diagnose why statistical and machine-learning operations failed in the existing `progds` environment.
- **How the output was used / modified:** Copilot made targeted changes rather than creating the complete notebooks: it clarified that the RQ3 subgroup results are stratified summaries rather than a fully adjusted model, documented the country-code/currency-label anomaly, revised the RQ4 unseen-country cost fallback, and aligned some RQ4 result text with saved outputs. It identified the BLAS runtime as an environment issue and added an OpenBLAS requirement to `environment.yml`. After updating the environment, Copilot ran the existing five notebooks in `progds`, checked that the cells completed without notebook errors, and saved the resulting outputs. I am responsible for reviewing these targeted edits and understanding the analysis before submission
