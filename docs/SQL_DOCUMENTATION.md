# SQL Warehouse & Analytical Queries Documentation

## Database Schema (`sql/ntpc_analytics.db`)
Built via `python3 sql/database_setup.py` using `sql/schema.sql`. Contains 9 normalized tables in a star-schema layout centered on `calendar` (FY2016–FY2026) and `plant_details` (39 official coal stations).

## Query Catalog (27 Validated Business Queries)

| Query ID | Business Question / Analytical Focus | SQL Techniques Used |
| :--- | :--- | :--- |
| **Q01** | 11-Year Revenue, EBITDA, and Net Profit Trend | Window Function / Aggregation / Join |
| **Q02** | Year-over-Year Revenue and Net Profit Growth Using LAG() | Window Functions (`LAG()`, `SUM() OVER()`) |
| **Q03** | Top 3 Highest-Performing Years by Revenue and Net Profit | Ranking (`RANK()`, `DENSE_RANK()`) |
| **Q04** | Cumulative (Running Total) Revenue and Net Profit Over 11 Years | Window Functions (`LAG()`, `SUM() OVER()`) |
| **Q05** | Profit Margin Expansion & Operating Expense Ratio | Window Function / Aggregation / Join |
| **Q06** | Pre-COVID vs Post-COVID Financial Performance Comparison | Conditional Aggregation & `GROUP BY` |
| **Q07** | Capital Structure — Debt-to-Equity, ROE, and Fixed Asset Turnover | Window Function / Aggregation / Join |
| **Q08** | Dividend Per Share Progression (FY2017–FY2026) | Window Function / Aggregation / Join |
| **Q09** | Annual Gross & Net Power Generation with Auxiliary Consumption % | Window Function / Aggregation / Join |
| **Q10** | Installed Capacity Expansion by Fuel Category (FY2021–FY2026) | Window Function / Aggregation / Join |
| **Q11** | Annual Net Capacity Additions (MW) Using Window LAG() | Window Functions (`LAG()`, `SUM() OVER()`) |
| **Q12** | Thermal vs Renewable Generation Share Evolution | Window Function / Aggregation / Join |
| **Q13** | Renewable Energy Capacity Breakdown (Solar, Wind, Hydro) | Window Function / Aggregation / Join |
| **Q14** | Renewable Energy Generation Growth & Implied CUF (Solar vs Wind) | Window Function / Aggregation / Join |
| **Q15** | Progress Toward NTPC's 60 GW Renewable Energy 2032 Target | Window Function / Aggregation / Join |
| **Q16** | NTPC Coal PLF vs All-India Coal PLF Benchmark Outperformance | Window Function / Aggregation / Join |
| **Q17** | Revenue Realization per Billion Unit (BU) Generated | Multi-Table `JOIN` & Ratio Calculation |
| **Q18** | Workforce Productivity — Revenue & Generation per Employee | Multi-Table `JOIN` & Ratio Calculation |
| **Q19** | Coal Supply Security — Domestic ACQ vs Captive vs Imported Coal | Window Function / Aggregation / Join |
| **Q20** | Captive Coal Mine Production Growth & Running Total (MMT) | Window Functions (`LAG()`, `SUM() OVER()`) |
| **Q21** | Working Capital Efficiency — Trade Receivables Days Reduction | Window Function / Aggregation / Join |
| **Q22** | Official NTPC Coal Fleet — Capacity by Ownership Type | Conditional Aggregation & `GROUP BY` |
| **Q23** | Regional Distribution of NTPC Coal Power Capacity (Official) | Conditional Aggregation & `GROUP BY` |
| **Q24** | Top 10 Largest NTPC Coal Power Stations by Commissioned Capacity | Ranking (`RANK()`, `DENSE_RANK()`) |
| **Q25** | State-Wise Coal Capacity Concentration (Top 8 States) | Ranking (`RANK()`, `DENSE_RANK()`) |
| **Q26** | [Illustrative Sample] Top Performing Plants by Average PLF & Generation (FY21–FY26) | Ranking (`RANK()`, `DENSE_RANK()`) |
| **Q27** | [Illustrative Sample] Pithead Super Thermal vs Regional Thermal PLF Comparison | Conditional Aggregation & `GROUP BY` |
