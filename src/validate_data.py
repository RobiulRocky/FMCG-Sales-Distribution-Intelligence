"""Validate core assumptions in the FMCG synthetic retail audit CSV."""
from pathlib import Path
import pandas as pd

path = Path(__file__).resolve().parents[1] / "data" / "retail_audit_synthetic.csv"
df = pd.read_csv(path)
required = {"store_id","area","store_type","brand","category","sku","price_bdt",
            "stock_units","shelf_facings","competitor_brands","promotion","available"}
missing = required - set(df.columns)
assert not missing, f"Missing columns: {sorted(missing)}"
assert df["store_id"].notna().all(), "Missing store_id"
assert df["price_bdt"].ge(0).all(), "Negative price"
assert df["stock_units"].ge(0).all(), "Negative stock"
assert df["shelf_facings"].ge(0).all(), "Negative shelf facings"
assert set(df["available"].dropna().unique()) <= {"Yes","No"}
assert set(df["promotion"].dropna().unique()) <= {"Yes","No"}
assert (df["available"].eq("Yes") == df["stock_units"].gt(0)).all(), "Availability/stock mismatch"
assert not df.duplicated(["store_id","brand","sku"]).any(), "Duplicate outlet-brand-SKU row"
print(f"PASS: {len(df)} rows; {df['store_id'].nunique()} outlets; {df['brand'].nunique()} brands.")
print("Reminder: synthetic data only; validation checks structure, not real-world accuracy.")
