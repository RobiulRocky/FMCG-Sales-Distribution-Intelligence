"""Analyze the synthetic FMCG retail audit dataset and export summaries/charts."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "retail_audit_synthetic.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["available_flag"] = df["available"].eq("Yes").astype(int)
df["promotion_flag"] = df["promotion"].eq("Yes").astype(int)

brand = df.groupby("brand", as_index=False).agg(
    audited_observations=("store_id", "count"),
    available_observations=("available_flag", "sum"),
    avg_shelf_facings=("shelf_facings", "mean"),
    avg_listed_price_bdt=("price_bdt", "mean"),
    promotion_rate=("promotion_flag", "mean"),
)
brand["numeric_distribution_pct"] = 100 * brand["available_observations"] / brand["audited_observations"]
brand["promotion_rate_pct"] = 100 * brand["promotion_rate"]
brand.drop(columns="promotion_rate").to_csv(OUT / "brand_summary.csv", index=False)

area = df.groupby(["area", "brand"], as_index=False).agg(
    audited_observations=("store_id", "count"),
    available_observations=("available_flag", "sum"),
    avg_shelf_facings=("shelf_facings", "mean"),
)
area["numeric_distribution_pct"] = 100 * area["available_observations"] / area["audited_observations"]
area.to_csv(OUT / "area_brand_summary.csv", index=False)

plt.figure(figsize=(9, 5))
plt.bar(brand["brand"], brand["numeric_distribution_pct"])
plt.ylabel("Numeric distribution (%)")
plt.title("Illustrative numeric distribution by brand")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig(OUT / "numeric_distribution_by_brand.png", dpi=160)
plt.close()

plt.figure(figsize=(9, 5))
pivot = area.pivot(index="area", columns="brand", values="numeric_distribution_pct")
pivot.plot(kind="bar", figsize=(10, 5))
plt.ylabel("Numeric distribution (%)")
plt.title("Illustrative availability by area and brand")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig(OUT / "availability_by_area.png", dpi=160)
plt.close()

print("Analysis complete. Review outputs/ for summaries and charts.")
