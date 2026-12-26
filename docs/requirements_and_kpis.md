# Requirements and KPIs
**Stakeholder:** Sales Manager. **Decision:** where to focus sales effort and stock next quarter.
**Success:** KPIs match the SQL output; filters for date, region, category and product work.
**Scope:** 2025, simulated data. Profit and cost are out of scope.

| KPI | Definition |
|---|---|
| Revenue | sum of quantity x unit price x (1 - discount) |
| Orders | count of valid orders |
| Average order value | Revenue / Orders |
| Conversion rate | Orders / Leads |

**Cleaning rules:** remove exact duplicates, quantity <= 0, price <= 0, blank region.
