# FMCG Sales & Distribution Intelligence — Bangladesh (Portfolio Project)

A retail-audit analytics project demonstrating how field observations can be converted into commercial insights for FMCG sales, trade marketing and distribution teams.

## Business question
Across a small illustrative sample of Dhaka retail outlets, how do product availability, shelf visibility, price and promotions differ by brand and area?

## Dataset
- `data/retail_audit_synthetic.csv`: 120 rows representing 30 fictional outlets × 4 illustrative brands.
- All records are **synthetic and generated for demonstration**. They are not collected from real shops and do not represent actual company performance, prices or market share.
- BDT is used as the currency label; values are illustrative.

## Metrics
- Numeric distribution: % of audited outlet-brand observations with stock available.
- Average shelf facings: proxy for in-store visibility, not measured share of shelf.
- Average listed price: descriptive only; products are not guaranteed to be like-for-like.
- Promotion incidence: % of observations marked promotional.
- Area-level availability: availability rate by area and brand.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```
Outputs are written to `outputs/` (CSV summaries and PNG charts). The script creates the folder if needed.

## Suggested Power BI build
Import the CSV. Create measures:
```DAX
Audited Observations = COUNTROWS(RetailAudit)
Available Observations = CALCULATE(COUNTROWS(RetailAudit), RetailAudit[available] = "Yes")
Numeric Distribution % = DIVIDE([Available Observations], [Audited Observations])
Avg Shelf Facings = AVERAGE(RetailAudit[shelf_facings])
Avg Listed Price (BDT) = AVERAGE(RetailAudit[price_bdt])
Promotion Rate % = DIVIDE(CALCULATE(COUNTROWS(RetailAudit), RetailAudit[promotion] = "Yes"), [Audited Observations])
```
Recommended pages: Executive Overview; Brand Comparison; Area & Outlet Deep Dive; Availability Gaps.

## Interpretation guardrails
This dataset supports a demonstration of analysis workflow only. A real commercial recommendation requires a consistent SKU/pack-size definition, field verification, outlet sampling plan, date/time stamps, and repeat visits. Do not describe these synthetic outputs as primary research or real sales data.

## Portfolio evidence
Add your own screenshots after running the analysis and building the Power BI report. Include a short reflection explaining data limitations and what you would validate in a live field study.
## View the dashboard and analysis
- [Open the HTML dashboard](dashboard/index.html)
- [Read the analysis note](reports/analysis-note.md)
- [View the brand summary](outputs/brand-summary.csv)

All dashboard figures and summaries are generated from the synthetic demonstration dataset. They are not field research findings.
