# Power BI Interactive Dashboard Guide (5-Page Corporate Specification)

## Built Deliverables Included
- **Enhanced Power BI Project (`.pbip` + PBIR)**: [`powerbi/NTPC_Dashboard.pbip`](NTPC_Dashboard.pbip) ([`NTPC_Dashboard.Report/`](NTPC_Dashboard.Report/) + [`NTPC_Dashboard.SemanticModel/`](NTPC_Dashboard.SemanticModel/)) — unified 5-page Fortune 500 corporate design (`220px` `#0B2545` left rail, registered [`ntpc_logo.png`](assets/ntpc_logo.png) badge, vertical `pageNavigator` with `#0D9488` active pill, `#F4F6FA` canvas, clean header + white rounded slicer pills, `12px`-rounded elevated KPI & chart cards with `4px` colored top accent bars).
- **Corporate Theme & Logo Assets**: [`powerbi/NTPC_Theme.json`](NTPC_Theme.json) and [`powerbi/assets/ntpc_logo.png`](assets/ntpc_logo.png) (also registered inside `NTPC_Dashboard.Report/StaticResources/RegisteredResources/`).
- **Live Power BI Desktop Screenshots**: Captured directly from `NTPC_Dashboard.pbip` (not rendered from PDF) and stored at [`../screenshots/pbi_01_executive_overview.png`](../screenshots/pbi_01_executive_overview.png) through [`../screenshots/pbi_05_plant_performance.png`](../screenshots/pbi_05_plant_performance.png).
- **Baseline Power BI Workbook & Optional PDF Export**: [`powerbi/NTPC_Dashboard.pbix`](NTPC_Dashboard.pbix) and [`powerbi/NTPC_Dashboard.pdf`](NTPC_Dashboard.pdf) — open `NTPC_Dashboard.pbip` in Power BI Desktop for the enhanced layout; optional conditional **Data bars** can be enabled on Page 3 (`Revenue (Cr)` & `Net Profit (Cr)`) via Cell elements.

## Data Model (Star Schema)
1. **Data Connection**: `NTPC_Dashboard.SemanticModel` models the cleaned star-schema tables from `data/processed/*.csv` / `sql/ntpc_analytics.db` (9 tables: 2 dimensions + 7 fact tables) plus `KPI Measures` (24 DAX measures preserved untouched in TMDL).
2. **Corporate Theme**: Styled with [`powerbi/NTPC_Theme.json`](NTPC_Theme.json) (`Segoe UI`, `#F4F6FA` canvas, `#FFFFFF` `12px`-rounded cards with soft shadow, `#0B2545` midnight navy rail/headers, `#0B3D91` primary navy, `#0D9488` teal, `#D97706` amber, `#15803D` green).
3. **Relationships**:
   - `calendar[financial_year]` (1) → (*) `ntpc_financials[financial_year]`
   - `calendar[financial_year]` (1) → (*) `installed_capacity[financial_year]`
   - `calendar[financial_year]` (1) → (*) `power_generation[financial_year]`
   - `calendar[financial_year]` (1) → (*) `renewable_energy[financial_year]`
   - `calendar[financial_year]` (1) → (*) `operational_kpis[financial_year]`
   - `calendar[financial_year]` (1) → (*) `fuel_consumption[financial_year]`
   - `plant_details[plant_id]` (1) → (*) `plant_performance_sample[plant_id]`

## Unified 1920 × 1080 Layout Grid (`NTPC_Dashboard.pbip`)
- **Left Navigation Sidebar**: `x: 0, y: 0, w: 220, h: 1080` (`#0B2545`), `ntpc_logo.png` (`188×68`), `"A MAHARATNA COMPANY"` (`#5EEAD4`), vertical `pageNavigator` (`#0D9488` active pill), Data Integrity note.
- **Header + Slicer Pill(s)**: `x: 256..1884, y: 28..104` directly on `#F4F6FA`.
- **KPI Row**: `x: 256..1884, y: 136, h: 175` (`18px` gaps; 5 cards on Page 1, 4 cards on Pages 2–5).
- **3-Chart Row**: `x: 256..1884, y: 336, h: 712` (`20px` gaps).

## 5-Page Report Structure
| Page | Primary KPI Cards | Core Visuals | Slicers |
| :--- | :--- | :--- | :--- |
| **1. Executive Overview** | Installed Capacity (`87.79 GW`), Gross Generation (`2.37K BU` cum.), Total Revenue (`₹1.43M Cr` cum.), Net Profit (`₹166,451 Cr` cum.), RE Capacity Share (`18.29%`) | Revenue/EBITDA/PAT Combo (both axes zero-based), Gross Generation Trend (zero-based `BU`), Stacked Capacity Mix (`MW`) | `Financial Year` |
| **2. Power Generation** | Gross Generation (`2.37K BU`), Net Generation (`2.20K BU`), Renewable Generation (`119.44 BU`), Auxiliary Consumption (`6.86%`) | Generation Mix (`MU`, thousands axis), NTPC vs. All-India Coal PLF Combo (`0–95%` aligned), Gross vs. Net Area (`BU`, zero-based) | `Financial Year` |
| **3. Financial Performance** | Total Revenue (`₹1.43M Cr`), EBITDA Margin (`29.82%` avg; `30.79%` FY26), Net Profit Margin (`11.65%` avg; `13.17%` FY26), Debt-to-Equity (`1.43x` avg; `1.32x` FY26) | Margin Trends (`EBITDA %`, `Net %`, `ROE %`, zero-based), Revenue YoY Growth (`%` w/ labels), 6-Column Financial Summary Matrix (`708px`, zero clipping; enable Data bars via Cell elements) | `Financial Year` |
| **4. Renewable Energy** | Renewable Capacity (`16.05 GW`), Solar Capacity (`10.65 GW`), Renewable Generation (`119.44 BU` cum.; `32.84 BU` FY26), Progress to 60 GW (`26.75%`) | 60 GW Target Gauge (`16.05 / 60.00 GW`), Renewable Generation Mix (`MU`), Solar vs. Wind CUF (`Avg`, linear w/ markers & labels) | `Financial Year` |
| **5. Plant Performance** | Total Coal Stations (`39`), Total Coal Capacity (`67,364 MW` exact), Avg Sample Plant PLF (`74.55%`), Largest Station (`4,760 MW` exact) | Top 15 Coal Stations Horizontal Bar (`TopN=15`, exact `MW` labels), Coal Capacity by Region Donut (`60%` inner radius), 5-Column Station Registry Table (`690px`, zero clipping) | `Region`, `Ownership` |

> **Data Provenance Note**: Pages 1–4 and the 39-station registry on Page 5 reflect **Actual Reported** NTPC data and **Calculated** KPIs. Station-level multi-year PLF figures (`plant_performance_sample`) on Page 5 are explicitly labeled **Illustrative Sample** calibrated to NTPC's actual fleet PLF.
