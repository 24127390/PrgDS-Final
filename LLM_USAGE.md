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

---

## Member: Nguyen Huu Ngoc Hung (24127390) - Dataset Verification, RQ1, RQ2 & Project Documentation

### 1. Dataset Source and Related Work
- **Tool:** GitHub Copilot using Copilot SDK in VS Code
- **What was asked:** How to verify the Kaggle dataset page and record the author, dataset version, license, publication/update date, collection method and at least two public related projects in the project documentation.
- **How the output was used / modified:** Used the verified source information to prepare the dataset and source section in `README.md`, including the Shruti Mehta dataset page and CC0 license. Reviewed the suggested public project references and added MrBriit/FLASK-End-to-end-Zomato-Restaurant-Price-Prediction-and-Deployment and mohansaidinesh/Zomato-DataSet because they are directly related to Zomato rating or price analysis. Hưng is responsible for checking that these references are accurately described and for maintaining the final wording.

### 2. RQ1 - Cuisine Diversity and Ratings (`02_rq1_cuisine_diversity.ipynb`)
- **Tool:** GitHub Copilot using Copilot SDK in VS Code
- **What was asked:** How to structure RQ1 around cuisine count, aggregate rating, price range and city, and how to create at least two labeled charts with a simple controlled comparison and a robustness check.
- **How the output was used / modified:** Used standard pandas, seaborn, SciPy and scikit-learn patterns to build the notebook. The notebook derives `n_cuisines`, reports cuisine-count group means and confidence intervals, compares the pattern within price ranges, performs an unadjusted Spearman correlation and tests whether a 1-5-cuisine subset changes the result. Hưng reviewed and executed the notebook; the final interpretation must be based on the generated numerical output rather than only on the proposed code structure.

### 3. RQ2 - Restaurant Services and Ratings (`03_rq2_restaurant_services.ipynb`)
- **Tool:** GitHub Copilot using Copilot SDK in VS Code
- **What was asked:** How to analyze table booking and online delivery relative to aggregate rating while considering city and price range, and how to present bootstrap uncertainty and stratified results.
- **How the output was used / modified:** Used pandas and seaborn for service summaries and charts, bootstrap resampling for service mean differences, a simple Ridge model with city one-hot encoding, and a major-city robustness check. Hưng reviewed the code, ran the notebook and is responsible for interpreting the final associations as observational rather than causal.

### 4. Project README and Repository Documentation
- **Tool:** GitHub Copilot using Copilot SDK in VS Code
- **What was asked:** How to organize the README so it includes member and student-ID information, dataset source and license, related public work, the four RQs, cleaning decisions, repository layout and environment/run instructions.
- **How the output was used / modified:** Copilot suggested documentation structure and source wording; Hưng reviewed the actual repository, local data filename and notebook names before applying the final content. The final README records Hưng's responsibilities for RQ1, RQ2 and project documentation, while preserving the separate Phong responsibilities for RQ3, RQ4 and shared data preparation.