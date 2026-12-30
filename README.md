# FMCG Sales & Distribution Intelligence — Bangladesh

A portfolio project demonstrating FMCG retail audit analysis for sales, trade marketing and distribution roles.

## Dashboard
The interactive dashboard is included at [dashboard/index.html](dashboard/index.html). Download the file and open it in a modern browser, or run `python -m http.server 8000 --directory dashboard` and open `http://localhost:8000`. It includes filters for area, brand, outlet type and promotion.

## What's included
- 120 synthetic outlet-brand observations representing 30 fictional outlets and four illustrative brands.
- Interactive HTML dashboard with filterable KPI cards, charts and records.
- Python analysis and data validation scripts.
- Power BI Power Query source, DAX measures, theme and setup guide.
- Field research protocol, data dictionary and commercial recommendation template.
- Analysis note and exported summary CSV.

## Run the analysis
```bash
python -m pip install -r requirements.txt
python src/validate_data.py
python src/analyze.py
```

## Power BI
Follow [docs/power-bi-setup.md](docs/power-bi-setup.md). Power Query source is in `powerbi/RetailAudit.pq`; DAX measures are in `powerbi/Measures.dax`.

## Automated checks
GitHub Actions validates the dataset and runs the analysis on pushes and pull requests. Generated output files are attached to successful workflow runs.

## Data integrity
**All records are synthetic.** No real shops were visited and no company data was used. Brand names are illustrative labels only; no affiliation or endorsement is implied. Figures must not be described as actual market performance or field research.

## CV and interview preparation
See [docs/cv-and-interview-notes.md](docs/cv-and-interview-notes.md) for accurate portfolio wording and interview explanations.
