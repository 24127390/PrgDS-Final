# LLM Usage Log

According to the course guidelines (Section 6 – Academic Integrity and Use of LLMs), AI assistants were used strictly as a **tutor and technical reference** to explain concepts, troubleshoot error messages, and suggest standard library APIs. All data interpretation, final code execution, statistical conclusions, and written analyses were verified and written by the team members.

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

## Member: Hưng — RQ1, RQ2 & Documentation
- *(Hưng bổ sung phần ghi chép sử dụng LLM và phần phản tư cá nhân của Hưng tại đây trước khi nộp bài.)*