# Programming for Data Science - Final Project

## Team

| Member | Student ID | Responsibilities |
|---|---:|---|
| Nguyen Huu Ngoc Hung | 24127390 | Dataset/source verification, RQ1, RQ2, project documentation |
| Thach Cao Phong | 24127101 | Data preparation, RQ3, RQ4, environment and shared modules |

This repository analyzes the Zomato restaurant dataset to answer four
business questions about cuisine diversity, restaurant services, relative
market cost, and rating prediction.

## Dataset and source

- **Dataset:** Zomato Restaurants Data
- **Source:** [Kaggle - Zomato Restaurants Data](https://www.kaggle.com/datasets/shrutimehta/zomato-restaurants-data)
- **Author/owner:** Shruti Mehta (`shrutimehta`)
- **Dataset version:** 2
- **License:** [CC0: Public Domain 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
- **Publication/update:** 13 March 2018
- **Collection method:** Records were retrieved from the Zomato API and stored
  in CSV format. The local copy contains 9,551 rows and 21 columns.
- **Local file:** `data/raw/ZomatoRestaurantDataset.csv`

The collection description attributes collection to Zomato API responses.
The repository does not separately reproduce Zomato application data or
currency exchange rates.

## Related public work

1. [MrBriit - Zomato Restaurant Price Prediction and Deployment](https://github.com/MrBriit/FLASK-End-to-end-Zomato-Restaurant-Price-Prediction-and-Deployment)
   deploys an end-to-end prediction application. Our project instead performs
   a controlled cross-market statistical analysis and one-time test-set model
   evaluation.
2. [mohansaidinesh - Zomato DataSet](https://github.com/mohansaidinesh/Zomato-DataSet)
   explores broad factors associated with aggregate ratings. Our RQ1 and RQ2
   add cuisine-count, service and city/price controls; RQ3 uses within-country
   percentile prices to avoid mixing currencies.

These are contextual references, not copied solutions.

## Research questions

1. **RQ1:** Does cuisine diversity relate to ratings after controlling for
   price range and city?
2. **RQ2:** Are table booking and online delivery associated with higher
   ratings after controlling for city and price range?
3. **RQ3:** How does a restaurant's relative cost position within its local
   country market relate to aggregate rating across countries?
4. **RQ4:** Can location, cuisine, price range and available services predict
   aggregate rating without post-launch leakage features?

## Analysis decisions

- `Aggregate rating == 0` / `Rating text == "Not rated"` is excluded from
  rated-restaurants analysis. The filtering row counts are reported in notebooks.
- Missing `Cuisines` values are retained as `Unknown` for exploratory analysis
  or excluded only in cuisine-specific calculations.
- Duplicate rows are removed before rated/dataset-specific filtering.
- `Average Cost for two == 0` is excluded where the analysis requires positive
  local cost.
- RQ3 ranks cost within `Country`, never between currencies.
- RQ4 excludes `Rating color`, `Rating text`, `Votes`, restaurant identifiers,
  free-text addresses and real-time delivery status as leakage or
  poor-generalization features.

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

The older local files `02_analysis.ipynb` and `03_ml_question.ipynb` are
placeholders and are not part of the final analysis workflow.

## Environment setup

```bash
conda env create -f environment.yml
conda activate min_ds-env
python -m ipykernel install --user --name min_ds-env
```

Run notebooks from the repository root or use Jupyter's repository-root
working directory. Notebooks use `PROJECT_ROOT = Path("..").resolve()` and
load `data/raw/ZomatoRestaurantDataset.csv`.

```bash
jupyter lab
```

Open and run notebooks in numerical order:
`01_collection_exploration.ipynb` through
`05_rq4_ml_rating_prediction.ipynb`.
