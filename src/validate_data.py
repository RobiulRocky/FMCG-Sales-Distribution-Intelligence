"""Validate the synthetic FMCG retail-audit dataset."""
from pathlib import Path
import pandas as pd

SYNTHETIC_DATA = True
EXPECTED_ROWS = 120
EXPECTED_OUTLETS = 30
EXPECTED_BRANDS = 4
EXPECTED_BRAND_LABELS = {"Unilever", "Nestle", "PRAN", "ACI"}
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "retail_audit_synthetic.csv"

REQUIRED_COLUMNS = {
    "store_id", "area", "store_type", "brand", "category", "sku",
    "price_bdt", "stock_units", "shelf_facings", "competitor_brands",
    "promotion", "available",
}
KEY_COLUMNS = ["store_id", "brand", "sku"]
NUMERIC_NONNEGATIVE = ["price_bdt", "stock_units", "shelf_facings", "competitor_brands"]


def main() -> None:
    if not SYNTHETIC_DATA:
        raise ValueError("This portfolio dataset must retain SYNTHETIC_DATA = True.")
    df = pd.read_csv(DATA_PATH)
    missing_columns = REQUIRED_COLUMNS - set(df.columns)
    assert not missing_columns, f"Missing columns: {sorted(missing_columns)}"

    missing_counts = df[list(REQUIRED_COLUMNS)].isna().sum()
    assert missing_counts.sum() == 0, f"Missing values found: {missing_counts[missing_counts > 0].to_dict()}"
    assert not df.duplicated(KEY_COLUMNS).any(), f"Duplicate keys found: {KEY_COLUMNS}"

    for column in NUMERIC_NONNEGATIVE:
        df[column] = pd.to_numeric(df[column], errors="raise")
        assert df[column].ge(0).all(), f"Negative values in {column}"

    for column in ["promotion", "available"]:
        assert set(df[column].unique()) <= {"Yes", "No"}, f"Unexpected values in {column}"

    assert (df["available"].eq("Yes") == df["stock_units"].gt(0)).all(), (
        "Availability does not consistently match stock_units > 0"
    )
    assert len(df) == EXPECTED_ROWS, f"Expected {EXPECTED_ROWS} rows, found {len(df)}"
    assert df["store_id"].nunique() == EXPECTED_OUTLETS
    assert df["brand"].nunique() == EXPECTED_BRANDS
    assert set(df["brand"].unique()) == EXPECTED_BRAND_LABELS

    brand_counts = df.groupby("store_id")["brand"].nunique()
    assert brand_counts.eq(EXPECTED_BRANDS).all(), "Each outlet must have all four brand labels."
    assert df.groupby("store_id").size().eq(EXPECTED_BRANDS).all(), (
        "Each outlet must have exactly four observations."
    )

    print(
        f"PASS: {len(df)} synthetic observations, {df['store_id'].nunique()} outlets, "
        f"{df['brand'].nunique()} brands; 30 x 4 = 120 verified."
    )
    print(f"SYNTHETIC_DATA={SYNTHETIC_DATA}; validation checks structure, not market truth.")


if __name__ == "__main__":
    main()
