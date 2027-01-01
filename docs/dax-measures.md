# Power Pivot / DAX Measure Reference — FMCG Retail Audit

**Table name used below:** `RetailAudit`. Change it to the exact Excel Data Model table name if different.

| Measure | Definition |
|---|---|
| Audit Observations | Number of outlet–brand–SKU records |
| Outlet Count | Distinct outlets in the current filter context |
| Brand Count | Distinct brand labels in the current filter context |
| Available Observations | Count of rows where availability is Yes |
| Availability Rate | Available observations divided by all observations |
| Average Shelf Facings | Mean shelf facings |
| Average Listed Price (BDT) | Mean listed price |
| Promotion Incidence | Promotion Yes rows divided by all rows |
| Zero-Stock Observations | Count of rows where stock units equal zero |

Example measures (adjust table/column names to match the workbook):

```dax
Audit Observations = COUNTROWS(RetailAudit)

Outlet Count = DISTINCTCOUNT(RetailAudit[store_id])

Brand Count = DISTINCTCOUNT(RetailAudit[brand])

Available Observations =
CALCULATE(
    COUNTROWS(RetailAudit),
    RetailAudit[available] = "Yes"
)

Availability Rate =
DIVIDE([Available Observations], [Audit Observations], 0)

Average Shelf Facings = AVERAGE(RetailAudit[shelf_facings])

Average Listed Price (BDT) = AVERAGE(RetailAudit[price_bdt])

Promotion Observations =
CALCULATE(
    COUNTROWS(RetailAudit),
    RetailAudit[promotion] = "Yes"
)

Promotion Incidence =
DIVIDE([Promotion Observations], [Audit Observations], 0)

Zero-Stock Observations =
CALCULATE(
    COUNTROWS(RetailAudit),
    RetailAudit[stock_units] = 0
)
```

All measures describe the synthetic data only. Availability and zero-stock are simulated fields, not verified real-world stockout evidence.
