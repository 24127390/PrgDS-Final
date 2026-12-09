# Programming for Data Science - Final Project

## Team and Task Breakdown

| Member | Student ID | Question Ownership | Detailed Responsibilities and Deliverables |
|---|---:|---|---|
| Nguyen Huu Ngoc Hung | 24127390 | **RQ1 & RQ2** | Dataset/source verification, `01_collection_exploration.ipynb`, RQ1 (`02_rq1_cuisine_diversity.ipynb`: cuisine count, 1–5 cuisine filter, Ridge reference prediction), RQ2 (`03_rq2_restaurant_services.ipynb`: table booking & online delivery CIs, major-city & Ridge reference checks), project documentation (`README.md`). |
| Thach Cao Phong | 24127101 | **RQ3 & RQ4** | Data preparation & shared modules (`src/data_cleaning.py`, `src/feature_engineering.py`, `src/visualization.py`), environment setup (`environment.yml`), RQ3 (`04_rq3_cost_and_ratings.ipynb`: within-market percentile rank `cost_pct_rank`, Q1–Q4 quartiles, stratified `Price range` analysis, robustness checks), RQ4 (`05_rq4_ml_rating_prediction.ipynb`: leakage-free rating prediction) |

This repository analyzes the Zomato restaurant dataset to answer four business questions about cuisine diversity, restaurant services, relative market cost, and rating prediction

## Dataset and source

- **Dataset:** Zomato Restaurants Data
- **Source:** [Kaggle - Zomato Restaurants Data](https://www.kaggle.com/datasets/shrutimehta/zomato-restaurants-data)
- **Author/owner:** Shruti Mehta (`shrutimehta`)
- **Dataset version:** 2
- **License:** [CC0: Public Domain 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
- **Publication/update:** 13 March 2018
- **Collection method:** Records were retrieved from the Zomato API and stored in CSV format. The local copy contains 9,551 rows and 21 columns
- **Local file:** `data/raw/ZomatoRestaurantDataset.csv`

The collection description attributes collection to Zomato API responses. The repository does not separately reproduce Zomato application data or currency exchange rates. The local CSV stores the United Kingdom currency label as `Pounds()` with replacement characters in place of the pound symbol (and country code `162` exhibits anomalous currency labeling). Because intended display symbols cannot be recovered reliably from this local copy, analyses rely on `Country Code` identifiers and within-country relative metrics rather than raw currency strings

## Related public work

1. [MrBriit - Zomato Restaurant Price Prediction and Deployment](https://github.com/MrBriit/FLASK-End-to-end-Zomato-Restaurant-Price-Prediction-and-Deployment) deploys an end-to-end prediction application. Our project instead performs a controlled cross-market statistical analysis and one-time test-set model evaluation.
2. [mohansaidinesh - Zomato DataSet](https://github.com/mohansaidinesh/Zomato-DataSet) explores broad factors associated with aggregate ratings. Our RQ1 and RQ2 add cuisine-count, service, and city/price controls; RQ3 uses within-country percentile prices to avoid mixing currencies

These are contextual references, not copied solutions

## Research questions

1. **RQ1:** Does cuisine diversity relate to ratings after controlling for price range and city?
2. **RQ2:** Are table booking and online delivery associated with higher ratings after controlling for city and price range?
3. **RQ3:** How does a restaurant's relative cost position within its local country market relate to aggregate rating across countries?
4. **RQ4:** Can location, cuisine, price range and available services predict aggregate rating without post-launch leakage features?

## Key findings

- **RQ1 (Cuisine diversity):** Cuisine-count analysis excludes records with missing `Cuisines` because an unknown cuisine list cannot be interpreted as one cuisine. After filtering, 7,394 rated records remain, showing a weak positive association with aggregate rating (Spearman's rho = 0.118, p < 0.001) that remains positive after excluding restaurants listing more than five cuisines (rho = 0.104). At the New Delhi / Price Range 2 reference profile, the Ridge model predicts only a 0.055-point difference between one and five cuisines, indicating a small practical difference
- **RQ2 (Restaurant services):** Unadjusted service associations point in opposite directions: table booking is associated with a +0.174-point higher mean rating (95% CI: [0.139, 0.208]), while online delivery is associated with a -0.086-point lower mean rating (95% CI: [-0.114, -0.059]). For online delivery, the sign reverses in the major-city subset and in the Ridge prediction at the New Delhi / Price Range 2 reference profile, motivating cautious interpretation of pooled differences rather than causal claims
- **RQ3 (Relative market cost):**
  - **Overall relationship and cost tiers (D3 & D5):** Across 7,381 rated restaurants in 14 markets with at least 20 restaurants, within-market relative price position (`cost_pct_rank`) is positively associated with `Aggregate rating` (Spearman rho = 0.2978, p = 5.06e-151; Kruskal-Wallis H = 772.66, p = 3.68e-167). The Premium Q4 mean is 3.7418 (95% bootstrap CI [3.7162, 3.7674]), compared with 3.3076 for Budget Q1 ([3.2867, 3.3289]), a difference of 0.4342 rating points
  - **Stratified pattern and robustness (D4 & D6):** Mean ratings rise across the official `Price range` tiers (3.2354 in tier 1 to 3.8902 in tier 4), but within-tier correlations between `cost_pct_rank` and rating are negative (rho from -0.0725 to -0.2746). This reversal is consistent with a Simpson-type pattern; these subgroup summaries are not a fully adjusted model and do not establish that diners penalize perceived overpricing. The Q4–Q1 mean gap remains positive across sensitivity scenarios: +0.434 (baseline), +0.442 (`market >= 50`), +0.463 (India only), and +0.354 (`Votes >= 10`). India accounts for 88.1% of the baseline sample, and the analysis uses within-country ranks rather than purchasing-power parity across cities
- **RQ4 (Rating prediction):** On a group-aware train/test split (5,891 train / 1,494 test with zero overlapping restaurant names), **HistGradientBoosting (HGB)** achieves test RMSE = 0.3814, MAE = 0.2976, and R² = 0.5334. It outperforms both the **DummyRegressor mean baseline** (RMSE = 0.5588, MAE = 0.4585, R² = -0.0014) and **Ridge Regression** (RMSE = 0.4083, MAE = 0.3161, R² = 0.4655), using launch-available features without post-launch leakage

## Analysis decisions

- `Aggregate rating == 0` / `Rating text == "Not rated"` is excluded from rated-restaurants analysis. The filtering row counts are reported in notebooks
- Missing `Cuisines` values are retained as `Unknown` for exploratory analysis or excluded only in cuisine-specific calculations
- Duplicate rows are removed before rated/dataset-specific filtering
- `Average Cost for two == 0` is excluded where the analysis requires positive local cost.
- RQ3 ranks cost within `Country`, never between currencies
- RQ4 excludes `Rating color`, `Rating text`, `Votes`, restaurant identifiers, free-text addresses and real-time delivery status as leakage or poor-generalization features

## Limitations and future work

- **Geographic and temporal scope:** Kaggle version 2 was updated on 13 March 2018, but the dataset description does not specify the exact observation period. The RQ3 sample is heavily concentrated in India (6,504 of 7,381 rows), so findings should not be generalized to all countries or current dining patterns
- **Currency and purchasing-power constraints:** Certain entries exhibit currency label anomalies (country code `162` and UK encoding artifacts), and the dataset does not provide purchasing-power parity (PPP) conversions across countries, limiting cost analysis to within-country ranks
- **Rated-only selection scope:** Excluding unrated rows (`Aggregate rating == 0`) avoids zero-score distortion but omits unrated or low-engagement listings
- **Future work:** Incorporate newer multi-region Zomato snapshots, evaluate review text features alongside launch attributes, and test hierarchical models across countries with larger non-Indian samples

## Repository layout

| Path | Purpose |
|---|---|
| `data/raw/ZomatoRestaurantDataset.csv` | Original CSV |
| `data/processed/.gitkeep` | Reserved processed outputs |
| `src/data_cleaning.py` | Shared loading and cleaning functions |
| `src/feature_engineering.py` | Shared cuisine, service and relative-cost features |
| `src/visualization.py` | Shared plot style and chart finalization |
| `notebooks/01_collection_exploration.ipynb` | Source, quality and EDA |
| `notebooks/02_rq1_cuisine_diversity.ipynb` | RQ1 |
| `notebooks/03_rq2_restaurant_services.ipynb` | RQ2 |
| `notebooks/04_rq3_cost_and_ratings.ipynb` | RQ3 |
| `notebooks/05_rq4_ml_rating_prediction.ipynb` | RQ4 |

## Environment setup

### Download the dataset

1. Open the [Kaggle dataset page](https://www.kaggle.com/datasets/shrutimehta/zomato-restaurants-data) and download dataset version 2. Sign in to Kaggle if prompted
2. Extract the downloaded ZIP archive
3. Copy the restaurant CSV into this repository's `data/raw/` directory and rename it exactly to `ZomatoRestaurantDataset.csv`
4. Confirm the final path is `data/raw/ZomatoRestaurantDataset.csv`. The notebooks expect this exact filename. The raw CSV is excluded from Git, so each person cloning the repository must download and place their own copy

The CSV should contain 9,551 rows and 21 columns, including `Restaurant ID`, `Country Code`, `Cuisines`, and `Aggregate rating`

### Create the environment and run the notebooks

```bash
conda env create -f environment.yml
conda activate progds
python -m ipykernel install --user --name progds
```

If the `progds` environment already exists, update it with `conda env update --name progds --file environment.yml`

Run notebooks from the repository root or use Jupyter's repository-root working directory. They load `data/raw/ZomatoRestaurantDataset.csv`. The first code cell in `01_collection_exploration.ipynb` checks that the active environment is `progds`, verifies the installed packages against `environment.yml`, and asserts that the downloaded CSV has the expected Zomato schema before the exploration cells run

```bash
jupyter lab
```

Open and run notebooks in numerical order: `01_collection_exploration.ipynb` through `05_rq4_ml_rating_prediction.ipynb`.

## Reflections and LLM usage

- **LLM usage:** Documented transparently in `LLM_USAGE.md`, detailing where AI tools were used for debugging, code verification, and workflow auditing, with all quantitative results verified directly against notebook outputs.
- **Individual reflections:**
  - **Nguyen Huu Ngoc Hung (`24127390`):** Working on dataset verification, RQ1, and RQ2 reinforced the importance of controlling for confounding factors like city and price tier before drawing conclusions from raw rating averages. Coordinating notebook integration across branches also highlighted how strict schema checks and reproducible environments prevent subtle discrepancies during final project assembly
  - **Thach Cao Phong (`24127101`):** Developing the shared modules alongside RQ3 and RQ4 showed how crucial leakage prevention and market-level normalization are when working with multi-country restaurant data. Using group-aware train/test splitting by restaurant name and within-country cost ranking ensured that our predictive and statistical results remained reliable across uneven regional distributions