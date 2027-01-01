# Excel Dashboard Documentation

## Workbook inventory
- Workbook filename: `[exact-workbook-name].xlsx`
- Excel version: `[Microsoft 365 / Excel 2021 / other]`
- Data source: `[relative path to CSV]`
- Data Model table(s): `[table names]`
- Last tested refresh: `[date and Excel version]`

## Power Query (Get & Transform)
1. Import the source CSV using **Data → Get Data → From Text/CSV**.
2. Promote the first row to headers.
3. Assign explicit data types to identifiers, categories, dates and numeric fields.
4. Trim/clean text columns and standardize category labels.
5. Review nulls, errors and duplicate business keys; do not silently replace meaningful missing values.
6. Load the cleaned query to the Data Model. Disable worksheet load if the query is staging-only.
7. Document the Source step and avoid hard-coded personal absolute paths where possible.

### Query inventory
| Query | Source | Transformations | Load destination |
|---|---|---|---|
| `[query]` | `[CSV/table]` | `[steps]` | `[Data Model / worksheet]` |

### Refresh and path handling
- Store the CSV in the documented repository-relative location.
- If Excel stores an absolute path, update the Source step on another computer before Refresh All.
- After refresh, verify row count, column types and error count.
- Never enable macros solely to refresh Power Query.

## Power Pivot / DAX
Document each measure with its business meaning, formula and formatting.

| Measure | Business definition | DAX expression | Format |
|---|---|---|---|
| `[Measure]` | `[Definition]` | `[Paste exact DAX]` | `[Number / % / currency]` |

## PivotTables, PivotCharts and slicers
| Object | Rows / Axis | Columns / Legend | Values | Filters / Slicers |
|---|---|---|---|---|
| `[PivotTable name]` | `[field]` | `[field]` | `[measure]` | `[slicers]` |

- List every slicer and its connected PivotTables.
- Use **Slicer → Report Connections** to connect slicers consistently.
- State whether PivotCharts are linked to the PivotTables.
- Explain sorting, number formats and any conditional formatting.
- Include screenshots in `images/` and use relative Markdown links.

## QA checklist
- [ ] Refresh All completes without errors.
- [ ] Row count matches the source dataset.
- [ ] DAX measures reconcile to a manual sample calculation.
- [ ] Slicers filter all intended PivotTables and charts.
- [ ] No personal absolute paths remain undocumented.
- [ ] Workbook opens without repair warnings.
- [ ] Screenshot labels match the current workbook.
