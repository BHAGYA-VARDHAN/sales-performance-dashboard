# Sales Performance Dashboard 2025

Arrowstack Data Analytics Internship, Project 1. An interactive Power BI dashboard that shows how sales perform by month, region and product, and where to focus next.

> **All data is simulated.** The patterns were built into the data to demonstrate the analysis. They do not describe a real market.

![Sales performance dashboard](evidence/dashboard_full.png)

## Business question
**Stakeholder:** Sales Manager
**Decision:** Where should sales effort and stock be focused next quarter?

## Results

| Revenue | Orders | Average order value | Conversion rate |
|---|---|---|---|
| ₹4.73 crore | 3,717 | ₹12,718 | 20.45% |

| Finding | Recommended action |
|---|---|
| East converts at 13.8%, against 21–22% in other regions | Review lead follow-up in East |
| Laptops bring about 44% of revenue | Protect laptop stock and test accessory bundles |
| October and November are the strongest months | Plan stock and staffing before October |

## KPI definitions

| KPI | Definition |
|---|---|
| Revenue | Quantity × unit price, after discount |
| Orders | Count of valid orders |
| Average order value | Revenue ÷ orders |
| Conversion rate | Orders ÷ leads |

## Dashboard features
- KPI cards for revenue, orders, average order value and conversion rate
- Filters for date, region, category and product
- Monthly revenue trend
- Revenue by region and by product

## Data validation
The raw file has 3,721 rows, including 4 bad rows added as a test: a duplicate, a negative quantity, a blank region and a zero price. Cleaning leaves 3,717 rows with no duplicate IDs or invalid values.

With the East filter applied, the dashboard shows ₹5.55 million revenue, 410 orders and 13.78% conversion ([screenshot](evidence/filter_east.png)).

## Tools
Power BI Desktop (dashboard), SQL with SQLite (cleaning and KPIs), Python 3 (data generation and running the SQL).

## How to run
```bash
python generate_data.py    # creates data/orders_raw.csv and data/leads.csv
python run_analysis.py     # cleans the data and writes the validation results
```
Then open `Sales_Dashboard.pbix` in Power BI Desktop. If it cannot find the data when refreshing, use **Transform data > Data source settings** to point to the files in `data/`.

## Repository structure

| Path | Contents |
|---|---|
| `data/` | Raw orders, cleaned orders and leads |
| `sql/` | Cleaning and analysis queries |
| `docs/` | Requirements, executive summary, build guide, logs |
| `evidence/` | Screenshots, SQL output, validation results |
| `Sales_Dashboard.pbix` | Power BI dashboard |
| `Sales_Performance_Dashboard.pptx` | Project presentation |

## Limitations
- The data is simulated.
- There is no cost or profit data.
- Leads are daily regional totals and are not linked to products, so read conversion with date and region filters only.

## Next steps
Test the findings on real sales data, add cost and profit, record the product each lead is interested in, and automate the data refresh.
