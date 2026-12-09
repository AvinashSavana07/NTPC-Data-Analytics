# Data Dictionary — NTPC Power Generation & Business Performance Analytics

## Data Provenance & Governance Policy
- **Actual Reported Data**: Sourced from official NTPC Limited Annual Reports (FY2023–24, FY2024–25, FY2025–26), NTPC Sustainability Data Trends 2025–26, NTPC Operational & Financial Snapshot (FY26), NTPC Investor Presentations, NTPC Coal Stations Registry (`ntpc.co.in/power-generation/coal-stations`), and NSE/BSE consolidated annual financial disclosures.
- **Calculated Metrics**: Derived programmatically in Python (`02_Data_Cleaning.ipynb`), SQL (`analysis_queries.sql`), and Excel (`NTPC_Analytics.xlsx`) using standard financial and power-engineering formulas.
- **Illustrative Sample Data**: `plant_performance_illustrative.csv` and SQL table `plant_performance_sample` pair **real** NTPC station names, states, and commissioned MW capacities with **simulated** multi-year PLF/generation metrics calibrated to NTPC's actual fleet PLF (66.0%–77.4%) for plant-level BI demonstration. Every row is explicitly tagged `data_type = 'Illustrative Sample (Calibrated to Actual NTPC Fleet)'`.

## Table-by-Table Field Definitions

### 1. `ntpc_financials_clean.csv` / `ntpc_financials` (11 rows, FY2016–FY2026)
| Column | Type | Unit | Category | Description |
| :--- | :--- | :--- | :--- | :--- |
| `financial_year` | TEXT | — | Key | Indian Fiscal Year (`FY2016` = Apr 2015–Mar 2016 through `FY2026`) |
| `revenue_cr` | FLOAT | ₹ Crore | Actual | Consolidated Revenue from Operations |
| `operating_profit_cr` | FLOAT | ₹ Crore | Actual | Consolidated Operating Profit (EBITDA excl. Other Income) |
| `operating_expenses_cr` | FLOAT | ₹ Crore | Calculated | `revenue_cr - operating_profit_cr` |
| `net_profit_cr` | FLOAT | ₹ Crore | Actual | Consolidated Net Profit Attributable to Owners |
| `group_pat_ar_cr` | FLOAT | ₹ Crore | Actual | Group PAT incl. NCI & JV Share (per NTPC Annual Report 2025-26) |
| `net_worth_cr` | FLOAT | ₹ Crore | Actual | Total Shareholders' Equity / Net Worth |
| `fixed_assets_cr` | FLOAT | ₹ Crore | Actual | Net Property, Plant & Equipment + CWIP |
| `total_debt_cr` | FLOAT | ₹ Crore | Actual | Total Borrowings (Long-term + Short-term) |
| `ebitda_margin_pct` | FLOAT | % | Calculated | `(operating_profit_cr / revenue_cr) * 100` |
| `net_profit_margin_pct` | FLOAT | % | Calculated | `(net_profit_cr / revenue_cr) * 100` |
| `roe_pct` | FLOAT | % | Calculated | `(net_profit_cr / net_worth_cr) * 100` |
| `debt_to_equity` | FLOAT | Ratio (x) | Calculated | `total_debt_cr / net_worth_cr` |

### 2. `ntpc_generation_clean.csv` / `installed_capacity` & `power_generation` (6 rows, FY2021–FY2026)
| Column | Type | Unit | Category | Description |
| :--- | :--- | :--- | :--- | :--- |
| `total_capacity_mw` | FLOAT | MW | Actual | Total Group Gross Operational Installed Capacity (excl. 1,320 MW Bangladesh JV; incl. JV = 89,108 MW in FY26) |
| `thermal_capacity_mw` | FLOAT | MW | Actual | Coal + Natural Gas installed capacity |
| `renewable_capacity_mw` | FLOAT | MW | Actual | Hydro + Small Hydro + Solar + Wind installed capacity |
| `total_gross_gen_mu` | FLOAT | MU | Actual | Total Gross Electricity Generated (Million Units = GWh) |
| `total_gross_gen_bu` | FLOAT | BU | Calculated | `total_gross_gen_mu / 1000` (Billion Units = TWh) |
| `total_net_gen_mu` | FLOAT | MU | Actual | Net Energy Sent Out (ESO) after auxiliary consumption |
| `aux_consumption_pct` | FLOAT | % | Calculated | `(Gross - Net) / Gross * 100` |
| `implied_fleet_utilization_pct` | FLOAT | % | Calculated | `Gross Gen (MU) / (Installed MW * 8.76) * 100` |

### 3. `ntpc_operational_kpis_clean.csv` / `operational_kpis` (11 rows, FY2016–FY2026)
| Column | Type | Unit | Category | Description |
| :--- | :--- | :--- | :--- | :--- |
| `ntpc_coal_plf_pct` | FLOAT | % | Actual | NTPC Standalone Coal Stations Plant Load Factor |
| `all_india_coal_plf_pct` | FLOAT | % | Actual | All-India Coal Thermal Plant Load Factor (CEA benchmark) |
| `plf_spread_vs_india_pct` | FLOAT | pp | Calculated | `ntpc_coal_plf_pct - all_india_coal_plf_pct` |
| `coal_paf_pct` | FLOAT | % | Actual | Plant Availability Factor (Declared Capacity) for Coal Stations |
| `trade_receivables_days` | FLOAT | Days | Actual | Average receivable collection period |
| `group_employees` | INT | Headcount | Actual | Total permanent employees across NTPC Group |

### 4. `ntpc_fuel_clean.csv` / `fuel_consumption` (6 rows, FY2020–FY2025)
| Column | Type | Unit | Category | Description |
| :--- | :--- | :--- | :--- | :--- |
| `domestic_acq_mmt` | FLOAT | MMT | Actual | Domestic coal received under Fuel Supply Agreements (ACQ) |
| `captive_and_others_mmt` | FLOAT | MMT | Actual | Coal from captive mines, bridge linkages, and e-auctions |
| `imported_coal_mmt` | FLOAT | MMT | Actual | Imported coal blended during peak demand periods |
| `captive_mine_production_mmt` | FLOAT | MMT | Actual | Total coal mined from NTPC's own operational captive coal blocks |

### 5. `ntpc_plants_clean.csv` / `plant_details` (39 rows, Official Sep 2026 Registry)
| Column | Type | Unit | Category | Description |
| :--- | :--- | :--- | :--- | :--- |
| `plant_id` | TEXT | — | Key | Unique station identifier (`NTPC-01`..`27`, `JV-01`..`12`) |
| `station_name` | TEXT | — | Actual | Official NTPC thermal power station name |
| `ownership_type` | TEXT | — | Actual | `Own Station` (27 stations, 54,750 MW) or `JV / Subsidiary` (12 stations, 12,614 MW) |
| `commissioned_capacity_mw` | FLOAT | MW | Actual | Official commissioned thermal capacity |
| `region` | TEXT | — | Calculated | Indian power grid region (Northern, Western, Southern, Eastern, North-Eastern, International) |
