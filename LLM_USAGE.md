# LLM Usage Log

According to the course guidelines (Section 6 – Academic Integrity and Use of LLMs), AI assistants were used strictly as a **tutor and technical reference** to explain concepts, troubleshoot error messages, and suggest standard library APIs. All data interpretation, final code verification, statistical conclusions, and written analyses were reviewed, executed, and validated by the team members.

---

## Member: Thạch Cao Phong (24127101) — Data Preparation, RQ3 & RQ4

### 1. Project Setup & Git Workflow
- **Tool:** Gemini
- **What was asked:** How to structure the repository folders (`data/raw`, `data/processed`, `src`, `notebooks`), configure `.gitignore` to exclude large CSV files, export a clean `environment.yml` from Conda, and resolve Git SSH/HTTPS remote authentication issues on macOS.
- **How the output was used / modified:** Used the suggested shell commands to initialize the directory layout and branch workflow, and adapted the remote URL and paths to match the team's repository (`PrgDS-Final`).

### 2. Data Exploration & Encoding Troubleshooting (`01_collection_exploration.ipynb`, `src/data_cleaning.py`)
- **Tool:** Gemini
- **What was asked:** Why `pd.read_csv()` raised `UnicodeDecodeError` / `KeyError` on the first column (`ï»¿Restaurant ID`) and corrupted currency symbols in `Zomato Restaurant Dataset.csv`, and how to structure reusable cleaning functions.
- **How the output was used / modified:** Understood the UTF-8 BOM (`utf-8-sig`) and special byte issues; wrote and verified `load_raw_data()` and `clean_zomato_data()` in `src/data_cleaning.py` after inspecting the actual column names, row counts, `Country Code` × `Currency` mismatches, and zero/missing value anomalies on the dataset.

### 3. Statistical Analysis & Robustness Checks for RQ3 (`04_rq3_cost_and_ratings.ipynb`, `src/feature_engineering.py`)
- **Tool:** Gemini
- **What was asked:** How to compare restaurant cost across different currencies without direct currency conversion, how to compute non-parametric tests (Spearman rank correlation, Kruskal-Wallis) and bootstrap confidence intervals in Python/SciPy, and how to test for confounding variables (`Price range`, `City`).
- **How the output was used / modified:** Implemented within-market percentile ranking (`cost_pct_rank`), subgroup `pivot_table` heatmaps, and multi-threshold sensitivity checks (`min_market_size`, `Votes >= 10`). Independently interpreted the resulting Simpson's Paradox pattern (positive overall correlation $\rho = 0.2978$ vs. negative within-tier correlation across `Price range` 1–4) from our executed outputs.

### 4. Machine Learning Pipeline & Evaluation for RQ4 (`05_rq4_ml_rating_prediction.ipynb`)
- **Tool:** Gemini
- **What was asked:** How to prevent data leakage when predicting pre-launch restaurant ratings, how to avoid brand overlap across train/test splits using `GroupShuffleSplit` and `GroupKFold`, and how to combine `ColumnTransformer`, `Pipeline`, `GridSearchCV`, and `permutation_importance` in `scikit-learn`.
- **How the output was used / modified:** Selected pre-launch features (excluding `Rating color`, `Rating text`, `Votes`, and venue IDs), ran hyperparameter tuning strictly on the training set, evaluated once on the held-out test set (`HistGradientBoosting` Test RMSE = `0.3825`, MAE = `0.3000`, $R^2 = 0.5308$), and wrote our own error analysis on specific mispredicted restaurants (`KFC`, `Indian Accent - The Manor`).