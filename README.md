# FMCG Sales & Distribution Intelligence

**Portfolio project | 2026–2027**  
A simulated FMCG retail-audit analysis project demonstrating data preparation, validation, distribution KPIs and Excel dashboard design.

## Project overview

This project models **120 outlet–brand observations** across **30 fictional outlets** and **4 illustrative brand labels**. Each outlet is represented once for each brand (30 × 4 = 120 rows).

The intended Excel dashboard uses **Microsoft Excel, Power Query, Power Pivot/DAX, PivotTables, PivotCharts and slicers** to explore retail availability, stock, shelf presence, pricing and promotions. Python scripts provide reproducible data checks and summary analysis.

> **Important — synthetic data only:** Every row is simulated. No physical store visits, retailer interviews, company records or verified market-price checks were conducted. The dataset cannot establish real-world market behaviour, actual prices, distribution coverage, product availability or stockouts in Bangladesh. Any patterns are illustrative outputs of the simulation and must not be presented as field-research findings or market estimates. Brand labels are illustrative and do not imply affiliation or endorsement.

## Dashboard preview

<!-- Replace these placeholders with committed screenshots before sharing the repository with recruiters. -->
![Excel dashboard overview](images/excel-dashboard-overview.png)
*Placeholder: add a screenshot of the Excel dashboard overview.*

![Excel dashboard filters](images/excel-dashboard-filters.png)
*Placeholder: add a screenshot showing PivotTable/slicer interactions.*

**Workbook:** [Excel dashboard workbook](excel/FMCG_Retail_Dashboard.xlsx)  
If the workbook link is not yet available, the final `.xlsx` file has not been committed to this repository. Add the reviewed workbook at the path above before describing the Excel dashboard as downloadable.

## Dataset and scope

| Item | Description |
|---|---|
| Observation grain | One outlet × brand × SKU observation |
| Fictional outlets | 30 |
| Brand labels | 4 |
| Total observations | 120 |
| Currency | BDT |
| Main dimensions | Area, outlet type, brand, category, SKU, promotion |
| Main numeric fields | Price, stock units, shelf facings, competitor count |
| Synthetic flag | `SYNTHETIC_DATA = True` in validation code |

See [data dictionary](docs/data-dictionary.md) and [field-research protocol](docs/field-research-protocol.md).

## KPI definitions

Use these definitions consistently in the workbook and in any screenshots:

| KPI | Definition |
|---|---|
| Audit observations | Count of outlet–brand–SKU rows in the current filter context |
| Outlet count | Distinct count of `store_id` |
| Brand count | Distinct count of `brand` |
| Availability rate | Available observations ÷ total observations |
| Average shelf facings | Average of `shelf_facings` |
| Average listed price (BDT) | Average of `price_bdt` |
| Promotion incidence | Promotion = Yes observations ÷ total observations |
| Stockout observations | Observations with `stock_units = 0` |

These are descriptive measures of the synthetic dataset, not verified market KPIs.

## Excel data model and transformation logic

- **Power Query:** Import `data/retail_audit_synthetic.csv`; promote headers; assign data types; trim text fields; check nulls and duplicates; load the cleaned table to the Data Model.
- **Power Pivot:** Use the cleaned audit table as the central fact table. Keep dimensions such as area, outlet type and brand available for PivotTable filtering. The current dataset is a single flat observation table, so do not imply a star schema unless separate dimension tables are actually created.
- **DAX:** Define measures for row count, distinct outlets, distinct brands, availability rate, average shelf facings, average listed price, promotion incidence and zero-stock observations.
- **PivotTables/PivotCharts:** Summarize KPIs and compare availability, shelf facings, price and promotion across brands and areas.
- **Slicers:** Connect slicers for area, brand, outlet type and promotion to all relevant PivotTables using Report Connections.

Implementation notes and documentation:
- [Power Query steps](docs/power-query-guide.md)
- [Power Pivot/DAX measures](docs/dax-measures.md)
- [PivotTable, PivotChart and slicer setup](docs/excel-dashboard-guide.md)

The repository also contains reference Power Query M and DAX files under `powerbi/`. They are reusable source examples; the workbook itself should be the authoritative Excel deliverable.

## Python validation and analysis

Requirements: Python 3.10+ and packages in `requirements.txt`.

From the repository root:

```bash
python -m pip install -r requirements.txt
python src/validate_data.py
python src/analyze.py
```

The validator checks required columns, missing values, duplicate outlet–brand–SKU keys, expected row/outlet/brand counts, non-negative numeric fields, allowed Yes/No values and consistency between stock and availability. It also prints a synthetic-data reminder.

## Open the Excel workbook safely

1. Download the workbook and the CSV dataset into the repository's expected folder structure.
2. Open the workbook in desktop Microsoft Excel. Do not enable macros unless the file genuinely contains trusted VBA and you have inspected its source.
3. In **Data → Queries & Connections**, inspect the source path used by Power Query.
4. Prefer a relative/project-root-aware path or a clearly documented parameter. If the query uses an absolute local path, update the source step to the local CSV location before refreshing.
5. Review the query preview and data types, then select **Refresh All**.
6. Confirm that the Data Model row count remains 120 and that PivotTables/slicers update as expected.
7. Save a copy before changing query steps or measures.

## Repository contents

- `data/` — synthetic retail audit CSV.
- `src/` — Python validation and analysis scripts.
- `docs/` — data dictionary, research protocol, Excel and interview documentation.
- `powerbi/` — reusable Power Query M, DAX and theme reference files.
- `outputs/` — generated analysis summaries.
- `dashboard/` — legacy browser-based demonstration; it is not the Excel workbook.

## Limitations

- Simulated observations do not represent a probability sample of Bangladesh retail outlets.
- Simulated prices and stock values are not current or historical market evidence.
- A zero-stock value is a simulated observation, not proof of a real retailer stockout.
- The model is suitable for demonstrating workflow, formulas and dashboard design only.

## License and attribution

No license has been specified. Unless a license is added, reuse is not automatically granted. Brand names are used only as illustrative labels in a synthetic portfolio dataset.
