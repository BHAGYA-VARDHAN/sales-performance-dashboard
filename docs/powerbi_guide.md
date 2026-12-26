# Power BI build guide
1. Get data > Text/CSV: load data/orders_clean.csv and data/leads.csv. Check date columns are type Date.
2. Modeling > New table:
   `Calendar = CALENDAR(DATE(2025,1,1), DATE(2025,12,31))`
   `Region = DISTINCT(leads[region])`
3. Relationships (one to many): Calendar[Date] to orders_clean[order_date] and leads[lead_date]; Region[region] to both region columns.
4. New measures:
   `Revenue = SUM(orders_clean[revenue])`
   `Orders = COUNTROWS(orders_clean)`
   `AOV = DIVIDE([Revenue],[Orders])`
   `Conversion % = DIVIDE([Orders], SUM(leads[leads]))`  (format as percentage)
5. Visuals: 4 KPI cards; line chart (Calendar[Date] by month, Revenue); bar charts for Region[region] and product.
6. Slicers: Calendar[Date], Region[region], category, product.
   Note: leads have no product, so Conversion % is not meaningful under product/category filters. Use Edit interactions, or label the card "region and date only".
7. Check the unfiltered cards against the SQL output, then screenshot into evidence/.
8. Add a summary page: 3 findings, each with one action.

Card display: to show Orders as 3,717 instead of 4K, add `Orders Card = FORMAT([Orders], "#,0")` and use it on the card.
