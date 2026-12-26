# Sales Performance Dashboard (Project 1)
Arrowstack Data Analytics internship. All data is SIMULATED.

## Reproduce
1. `python generate_data.py`
2. `python run_analysis.py` (Python 3, no extra packages; writes the clean data and validation results)
3. Open `Sales_Dashboard.pbix` in Power BI Desktop, or rebuild it using `docs/powerbi_guide.md`.
   If Power BI cannot find the CSV files, use Transform data > Data source settings to point to `data/`.

## Contents
- data/: raw, cleaned and leads data
- sql/analysis.sql: cleaning and KPI queries
- docs/: requirements, KPI definitions, build guide
- evidence/: validation results and dashboard screenshots

## Headline results
Revenue 4.73 crore, 3,717 orders, AOV 12,718, conversion 20.45%.

## Limitations
- Simulated data: patterns were built in and do not describe a real market.
- No cost or profit data.
- Leads are daily regional totals and not linked to products, so read conversion with date and region filters only.

## Next improvements
Add cost and profit, lead-level data with product interest, and automatic data refresh.
