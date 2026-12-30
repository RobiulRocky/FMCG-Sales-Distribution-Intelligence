# Power BI Setup — FMCG Retail Audit

This repository includes a Power Query source, DAX measures and a theme file. It does not contain a proprietary Power BI Desktop .pbix file.

## Load the data
1. Open Power BI Desktop.
2. Select **Transform data** > **New source** > **Blank query**.
3. Open **Advanced Editor** and paste the contents of `powerbi/RetailAudit.pq`.
4. Name the query `RetailAudit`, then select **Close & Apply**.
5. In Model view, confirm numeric columns are Whole Number and text columns are Text.

## Add measures
Open Modeling > New measure and add the measures in `powerbi/Measures.dax` one at a time. Measures are documented in DAX code blocks.

## Build the report
- Page 1: Executive overview — Audit Observations, Numeric Distribution %, Average Shelf Facings, Promotion Incidence %.
- Page 2: Brand comparison — clustered bars for Numeric Distribution % by brand; table with average facings and listed price.
- Page 3: Area & outlet — matrix with area rows, brand columns and Numeric Distribution % values; slicers for outlet type.
- Page 4: Price & promotion — average listed price and promotion incidence by brand.

## Theme
In Power BI Desktop select View > Themes > Browse for themes and select `powerbi/theme.json`.

## Refresh
The M query reads the public raw CSV from this repository's main branch. Refresh the semantic model after the dataset changes.

## Important limitation
The source dataset is synthetic. Keep the synthetic-data warning visible in report titles or footers. A working Power BI report file must be saved from Power BI Desktop; this repository provides reproducible source and configuration rather than a generated .pbix binary.
