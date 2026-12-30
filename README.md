# FMCG Sales & Distribution Intelligence — Bangladesh

A portfolio project demonstrating FMCG retail audit analysis for sales, trade marketing and distribution roles.

## Live dashboard
- Interactive dashboard source: [dashboard/index.html](dashboard/index.html)
- If GitHub Pages deployment succeeds, the public dashboard will be at: https://robiulrocky.github.io/FMCG-Sales-Distribution-Intelligence/

## What's included
- 120 synthetic outlet-brand observations representing 30 fictional outlets and four illustrative brands.
- Interactive HTML dashboard with filters for area, brand, outlet type and promotion.
- Python analysis and data validation scripts.
- Power BI Power Query source, DAX measures, theme and setup guide.
- Field research protocol, data dictionary and commercial recommendation template.
- Analysis note and exported summary CSV.

## Run locally
```bash
python -m pip install -r requirements.txt
python src/validate_data.py
python src/analyze.py
```

## Power BI
Follow [docs/power-bi-setup.md](docs/power-bi-setup.md). Power Query source is in `powerbi/RetailAudit.pq`; DAX measures are in `powerbi/Measures.dax`.

## Data integrity
**All records are synthetic.** No real shops were visited and no company data was used. Brand names are used as illustrative labels only; no affiliation or endorsement is implied. Figures must not be described as actual market performance or field research.

## Suggested business use case
A sales analyst could use a properly sampled, real retail audit to monitor numeric distribution, shelf visibility, pricing and promotional execution. See the field protocol before collecting primary data.
