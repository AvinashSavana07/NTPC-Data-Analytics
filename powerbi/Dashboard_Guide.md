# Power BI Interactive Dashboard Guide (5-Page Corporate Specification)

## Built Deliverables Included
- **Interactive Power BI Workbook**: [`powerbi/NTPC_Dashboard.pbix`](NTPC_Dashboard.pbix) — complete 5-page interactive Power BI Desktop report built on the star schema below with the [`NTPC_Theme.json`](NTPC_Theme.json) corporate color palette and [`DAX_Measures.md`](DAX_Measures.md) measures library.
- **5-Page Recruiter-Friendly PDF Preview**: [`powerbi/NTPC_Dashboard.pdf`](NTPC_Dashboard.pdf) — full-page visual export of all 5 report pages for instant browser/GitHub review without requiring Power BI Desktop.

## Data Model (Star Schema)
1. **Data Connection**: Power BI Desktop (`NTPC_Dashboard.pbix`) models the cleaned star-schema tables from `data/processed/*.csv` / `sql/ntpc_analytics.db` (9 tables: 2 dimensions + 7 fact tables).
2. **Corporate Theme**: Styled with [`powerbi/NTPC_Theme.json`](NTPC_Theme.json) (`Segoe UI`, `#0B3D91` primary navy, `#008080` teal, `#D97706` amber, `#15803D` green).
3. **Relationships**:
   - `calendar[financial_year]` (1) → (*) `ntpc_financials[financial_year]`
   - `calendar[financial_year]` (1) → (*) `installed_capacity[financial_year]`
   - `calendar[financial_year]` (1) → (*) `power_generation[financial_year]`
   - `calendar[financial_year]` (1) → (*) `renewable_energy[financial_year]`
   - `calendar[financial_year]` (1) → (*) `operational_kpis[financial_year]`
   - `calendar[financial_year]` (1) → (*) `fuel_consumption[financial_year]`
   - `plant_details[plant_id]` (1) → (*) `plant_performance_sample[plant_id]`

## 5-Page Report Structure & Visuals (`NTPC_Dashboard.pbix` & `NTPC_Dashboard.pdf`)
| Page | Primary KPI Cards | Core Visuals | Slicers |
| :--- | :--- | :--- | :--- |
| **1. Executive Overview** | Latest Installed Capacity (87.79 GW), Total Gross Generation (2.37K BU cumulative), Total Revenue (1.43M Cr cumulative), Total Net Profit (166.45K Cr cumulative), RE Share (18.29%) | Clustered Column + Line (Consolidated Revenue, EBITDA & Net Profit), Line (Gross Power Generation Trend), Stacked Column (Installed Capacity Mix: Coal, Gas, Renewable) | `financial_year` |
| **2. Power Generation Analytics** | Total Gross Generation (2.37K BU), Total Net Generation (2.20K BU), Renewable Generation (119.44 BU), Auxiliary Consumption % (6.86%) | Stacked Column (Generation Mix by Source: Coal, Gas, Renewable), Clustered Column (NTPC vs All-India Coal PLF %), Area Chart (Gross vs Net Generation) | `financial_year` |
| **3. Financial Performance** | Total Revenue (1.43M Cr), EBITDA Margin % (29.82% avg; 30.79% in FY26), Net Profit Margin % (11.65% avg), Debt to Equity Ratio (1.43x avg; 1.32x in FY26) | Multi-Line Margin Trends (EBITDA %, Net Profit %, ROE %), Column Chart (Consolidated Revenue YoY Growth %), Summary Matrix Table (`FY2016`–`FY2026`) | `financial_year` |
| **4. Renewable Energy Analytics** | Renewable Capacity (16.05 GW), Solar Capacity (10.65 GW), Renewable Generation (119.44 BU cumulative; 32.84 BU in FY26), Progress to 60 GW Target % (26.75%) | Gauge (16.05 vs 60.00 GW 2032 Target), Stacked Column (Renewable Generation Mix: Solar, Wind, Hydro), Line (Solar vs Wind CUF Trend %) | `financial_year` |
| **5. Plant Performance** | Total Coal Stations (39), Total Coal Capacity (67,364 MW), Avg Sample Plant PLF % (74.55%), Largest Station (Vindhyachal 4,760 MW) | Horizontal Bar (Top 15 Coal Stations by Capacity), Donut (Coal Capacity Distribution by Region), Table (Coal Station Registry & Illustrative Sample PLF) | `region` |

> **Data Provenance Note**: Pages 1–4 and the 39-station registry on Page 5 reflect **Actual Reported** NTPC data and **Calculated** KPIs. Station-level multi-year PLF figures in the Page 5 table (`plant_performance_sample`) are explicitly labeled **Illustrative Sample** calibrated to NTPC's actual fleet PLF.
