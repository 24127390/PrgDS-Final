from pathlib import Path
import numpy as np
import pandas as pd


COUNTRY_MAP = {
    1: "India",
    14: "Australia",
    30: "Brazil",
    37: "Canada",
    94: "Indonesia",
    148: "New Zealand",
    162: "Philippines",
    166: "Qatar",
    184: "Singapore",
    189: "South Africa",
    191: "Sri Lanka",
    208: "Turkey",
    214: "UAE",
    215: "United Kingdom",
    216: "United States",
}


def load_raw_data(path):
    """Đọc dữ liệu thô Zomato và chuẩn hóa tên cột (loại bỏ BOM nếu có)."""
    file_path = Path(path)
    df = pd.read_csv(file_path, encoding="utf-8-sig", encoding_errors="replace")
    df.columns = [c.replace("\ufeff", "").replace("ï»¿", "").strip() for c in df.columns]
    return df


def clean_zomato_data(df, drop_unrated=True, drop_zero_cost=False, drop_missing_cuisines=False):
    """Làm sạch dữ liệu dùng chung và in báo cáo số dòng sau mỗi bước."""
    cleaned = df.copy()
    print(f"Initial rows: {len(cleaned)}")

    n_dup = int(cleaned.duplicated().sum())
    if n_dup > 0:
        cleaned = cleaned.drop_duplicates().reset_index(drop=True)
        print(f"After drop_duplicates (-{n_dup}): {len(cleaned)}")

    if "Switch to order menu" in cleaned.columns and cleaned["Switch to order menu"].nunique() <= 1:
        cleaned = cleaned.drop(columns=["Switch to order menu"])

    for col in ["Restaurant Name", "City", "Locality", "Currency"]:
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].astype(str).str.strip()

    cleaned["Country"] = cleaned["Country Code"].map(COUNTRY_MAP).fillna("Unknown")

    if drop_unrated:
        before = len(cleaned)
        cleaned = cleaned[cleaned["Aggregate rating"] > 0].reset_index(drop=True)
        print(f"After dropping unrated (rating == 0, -{before - len(cleaned)}): {len(cleaned)}")

    if drop_zero_cost:
        before = len(cleaned)
        cleaned = cleaned[cleaned["Average Cost for two"] > 0].reset_index(drop=True)
        print(f"After dropping zero cost (cost == 0, -{before - len(cleaned)}): {len(cleaned)}")

    if drop_missing_cuisines:
        before = len(cleaned)
        cleaned = cleaned.dropna(subset=["Cuisines"]).reset_index(drop=True)
        print(f"After dropping missing Cuisines (-{before - len(cleaned)}): {len(cleaned)}")

    return cleaned