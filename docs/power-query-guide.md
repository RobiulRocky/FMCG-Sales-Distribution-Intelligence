# Power Query Notes — FMCG Retail Audit

## Source
- File: `data/retail_audit_synthetic.csv`
- Grain: one outlet × brand × SKU observation
- Expected row count: 120

## Recommended query steps
1. Read the CSV from a documented project-relative path or a workbook parameter.
2. Promote headers.
3. Set `store_id`, `area`, `store_type`, `brand`, `category`, `sku`, `promotion` and `available` to Text.
4. Set `price_bdt`, `stock_units`, `shelf_facings` and `competitor_brands` to Whole Number.
5. Trim and clean text columns.
6. Check required fields for nulls and errors.
7. Check duplicate key `store_id + brand + sku`.
8. Validate that `available = Yes` exactly when `stock_units > 0`.
9. Load the cleaned result to the Excel Data Model.

## Path portability
Avoid a personal absolute path such as `C:\Users\Name\Downloads\...`. If a relative path is not practical in the workbook, define a Power Query parameter named `pDataPath` and document how to update it.

## Reference source
The repository's `powerbi/RetailAudit.pq` is a reusable M reference. Confirm its source path and query names before using it in Excel; do not assume a local path will work on another computer.
