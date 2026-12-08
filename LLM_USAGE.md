# LLM Usage Log

This is an in-progress record of significant LLM use for the project. Each member's final record should state the tool used, what they asked, and how they used or changed the response. Do not treat this draft as complete until both members have reviewed and finalized their entries.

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
## Member: Hưng — Project Setup and Targeted RQ1/RQ2 Updates

### 1. Project Requirements, Environment Setup, and Dataset Preparation

**Tool:** GitHub Copilot

During the initial setup, I used GitHub Copilot to help review the project against the assignment requirements and clarify some details about the environment and dataset preparation. I also asked for guidance on using `progds` as the Conda environment name and checking whether the necessary packages and dataset were available before starting the EDA notebook.

Based on these discussions, I updated the README to explain how to download the dataset and place it at `data/raw/ZomatoRestaurantDataset.csv`, since the file was intentionally excluded from GitHub. I also updated the environment instructions to use `progds`.

Initially, I had a separate validation script, but I later decided that these checks would be more convenient inside the notebook itself. Following this change, the validation code was moved to the first code cell of `01_collection_exploration.ipynb`. It checks the active environment, required packages, and basic dataset information, including its shape, schema, and unique restaurant IDs.

A few implementation issues also came up during setup. The notebook initially relied on a specific working directory, so I asked for help making its file paths work whether it was launched from the repository root or the `notebooks` directory. I also encountered a VS Code issue where an outdated notebook buffer was displayed. Closing and reopening the correct file helped load the saved version.

### 2. Targeted Review and Updates for RQ1 and RQ2

**Tool:** GitHub Copilot

While working on RQ1 and RQ2, I used GitHub Copilot mainly to clarify statistical results, review specific interpretations, and troubleshoot issues that I identified in the notebooks. I provided the relevant findings and explanations and asked for help checking whether the conclusions were consistent with the results.

For **RQ1**, one issue identified during the review was that nine records with missing `Cuisines` values were being counted as restaurants offering one cuisine. I discussed this issue with Copilot and adjusted the analysis to exclude those records from the cuisine-count calculations. The reported Spearman correlations were then updated to `ρ = 0.118` and `ρ = 0.104` after excluding restaurants with more than five cuisines. I also asked for clarification on how to interpret the correlation results and their statistical meaning.

For **RQ2**, I asked Copilot to help explain some differences between the overall results and those obtained from the large-city subset. In particular, the notebook was updated to report the reduction in the number of records after filtering, from `7,403` to `5,785`. The interpretation was also clarified to distinguish the negative overall unadjusted association between online delivery and ratings (`−0.086`) from the positive association in the selected large-city subset (`+0.090`). The positive Ridge regression estimate (`+0.066`) for the reference condition was also discussed separately, rather than treating these values as the same type of result.

These discussions helped me refine the explanations and avoid overstating the findings. In particular, the results were described as associations rather than evidence of causal relationships.

The conclusions and brief key findings added to the notebooks were based on my own supplied interpretations and findings, with Copilot helping to review and refine the wording. Its role was limited to these targeted requests; it did not independently carry out or write the complete RQ1 and RQ2 analyses.

### 3. Verification and Other Issues

After making the relevant updates, the affected notebooks were rerun to check that the changes did not introduce execution errors. Notebook validity and `git diff --check` were successfully verified.

During the review, some additional issues related to RQ3 and RQ4 were noticed, including citation placeholders, inconsistencies in reported metrics, and the timing of a percentile feature. However, these issues were outside the scope of the RQ1/RQ2 updates described above and were not included as completed changes in this section.
:::
