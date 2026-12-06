import numpy as np
import pandas as pd


def add_relative_cost(df, min_market_size=20, drop_zero_cost=True):
    """Tính vị trí chi phí tương đối (percentile) trong từng thị trường nội địa."""
    data = df.copy()
    if drop_zero_cost:
        before = len(data)
        data = data[data["Average Cost for two"] > 0].reset_index(drop=True)
        print(f"After filtering Average Cost for two > 0 (-{before - len(data)}): {len(data)}")

    market_counts = data.groupby("Country")["Restaurant ID"].transform("count")
    data["market_size"] = market_counts

    if min_market_size > 1:
        before = len(data)
        data = data[data["market_size"] >= min_market_size].reset_index(drop=True)
        print(f"After filtering markets with >= {min_market_size} restaurants (-{before - len(data)}): {len(data)}")

    data["cost_pct_rank"] = data.groupby("Country")["Average Cost for two"].rank(pct=True, method="average")
    data["cost_tier"] = pd.cut(
        data["cost_pct_rank"],
        bins=[0.0, 0.25, 0.50, 0.75, 1.0],
        labels=["Budget (Q1)", "Mid-Low (Q2)", "Mid-High (Q3)", "Premium (Q4)"],
        include_lowest=True,
    )
    return data


def add_restaurant_features(df):
    """Tạo các đặc trưng phục vụ mô hình ML (không gây data leakage)."""
    data = df.copy()
    cuisines_str = data["Cuisines"].fillna("Unknown").astype(str)
    data["n_cuisines"] = cuisines_str.str.split(",").str.len()
    data["primary_cuisine"] = cuisines_str.str.split(",").str[0].str.strip()
    data["has_table_booking_bin"] = (data["Has Table booking"].str.lower() == "yes").astype(int)
    data["has_online_delivery_bin"] = (data["Has Online delivery"].str.lower() == "yes").astype(int)
    data["has_valid_coords"] = ((data["Longitude"] != 0) & (data["Latitude"] != 0)).astype(int)
    return data