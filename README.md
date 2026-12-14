# NTPC Power Generation & Business Performance Analytics

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://ntpc-data-analytics.streamlit.app) &nbsp; **Live Deployed Dashboard:** https://ntpc-data-analytics.streamlit.app

![Project Architecture](screenshots/00_project_architecture.png)

## Project Overview
An end-to-end **Data Analytics & Business Intelligence** portfolio project analyzing **NTPC Limited** (National Thermal Power Corporation), India's largest integrated power utility (~87.79 GW operational group capacity / 89.11 GW incl. international JV; ~23% of India's electricity generation).

Built with **Python, SQL (SQLite), Excel, Power BI (`.pbip` + PBIR + TMDL + `.pbix` + DAX), and Streamlit**, both the **Power BI** and **Streamlit** dashboards share a unified Fortune 500 corporate design (`#0B2545` midnight navy navigation rail, `#0D9488` teal active accents, `#F4F6FA` canvas, NTPC bilingual logo, clean slicer pills, and rounded elevated KPI & chart cards).

The repository evaluates:
- **11 years of consolidated financials** (**FY2016–FY2026**)
- **6 years of fuel-wise power generation & renewable expansion** (**FY2021–FY2026**)
- **Coal supply security & operational efficiency** (PLF, PAF, trade receivables, captive mining, workforce)
- **NTPC's official 39-station coal fleet** (67,364 MW commissioned capacity)

## Executive Dashboard Preview
![Power BI Desktop — Page 1: Executive Overview](screenshots/pbi_01_executive_overview.png)
*Live Power BI Desktop capture — Page 1: Executive Overview ([Open `.pbip` Project](powerbi/NTPC_Dashboard.pbip) · [Baseline `.pbix`](powerbi/NTPC_Dashboard.pbix) · [Live Streamlit App](https://ntpc-data-analytics.streamlit.app))*

## Key Business Insights at a Glance
- **2.38x Revenue & 2.43x Net Profit Growth (FY16–FY26)**: Revenue grew from ₹78,705.5 Cr to ₹1,87,384.6 Cr (9.06% CAGR); Attributable Net Profit rose to ₹24,681.7 Cr (Group PAT: ₹27,546 Cr in FY26).
- **Margin Expansion & De-leveraging**: EBITDA margin rose from 25.92% (FY16) to 30.79% (FY26; 29.82% 11-year average), while Debt-to-Equity improved from 1.69x (FY20) to 1.32x (FY26).
- **3.16x Renewable Capacity Expansion**: Renewable capacity surged from 5.08 GW (FY21) to 16.05 GW (FY26, 18.29% share), led by a 9.2x jump in Solar capacity (1,155 MW → 10,653 MW) and reaching 26.75% of the 60 GW 2032 goal.
- **Consistent Coal PLF Outperformance**: NTPC coal stations beat the All-India coal PLF benchmark by +6.5 to +18.7 percentage points (72.04% vs. 65.57% in FY26; 77.44% vs. 69.95% in FY25).
- **4.16x Captive Coal Security**: Captive mine output quadrupled from 11.0 MMT (FY20) to 45.8 MMT (FY25), slashing imported coal reliance to 2.3 MMT.
- **Strong Revenue–Generation Coupling**: Pearson `r = 0.96` (`p < 0.005`) between gross generation (BU) and consolidated revenue (₹ Cr) over FY21–FY26 under CERC cost-plus tariffs.

## Power BI 5-Page Dashboard Showcase
All 5 previews below are **direct screenshots captured from Power BI Desktop** running [`powerbi/NTPC_Dashboard.pbip`](powerbi/NTPC_Dashboard.pbip) (no PDF-rendered images). The unified 1920 × 1080 PBIR layout runs on a 9-table star schema in [`NTPC_Dashboard.SemanticModel/`](powerbi/NTPC_Dashboard.SemanticModel/) with **24 live DAX measures** (full 28-measure reference library in [`powerbi/DAX_Measures.md`](powerbi/DAX_Measures.md)) and corporate theme [`powerbi/NTPC_Theme.json`](powerbi/NTPC_Theme.json).

### Page 1 — Executive Overview
![Page 1: Executive Overview](screenshots/pbi_01_executive_overview.png)
*Installed Capacity (`87.79 GW`), Gross Generation (`2.37K BU` cum.), Total Revenue (`₹1.43M Cr` cum.), Net Profit (`₹166,451 Cr` cum.), and RE Capacity Share (`18.29%`). Zero-based Revenue/EBITDA/PAT combo chart (FY16–FY26), Gross Power Generation trend (`438.7 BU` peak in FY25; `432.2 BU` FY26), and Installed Capacity Mix by Source (`Coal 74.3%`, `RE 18.3%`, `Gas 7.4%`).*

| Page 2 — Power Generation | Page 3 — Financial Performance |
| :---: | :---: |
| ![Page 2: Power Generation](screenshots/pbi_02_power_generation.png) | ![Page 3: Financial Performance](screenshots/pbi_03_financial_performance.png) |
| *`2,367.0 BU` gross / `2,204.6 BU` net generation, `119.44 BU` renewable output, and `6.86%` auxiliary consumption. Source mix (`MU`), NTPC vs. All-India Coal PLF (`+6.5 to +18.7 pp`), and Gross vs. Net area chart.* | *`₹1.43M Cr` total revenue, `29.82%` avg EBITDA margin (`30.79%` FY26), `11.65%` net margin, and `1.43x` avg D/E (`1.32x` FY26). Margin trends (`EBITDA`, `Net`, `ROE`), Revenue YoY Growth (`+32.8%` peak FY23), and 6-column summary matrix.* |

| Page 4 — Renewable Energy | Page 5 — Plant Performance |
| :---: | :---: |
| ![Page 4: Renewable Energy](screenshots/pbi_04_renewable_energy.png) | ![Page 5: Plant Performance](screenshots/pbi_05_plant_performance.png) |
| *`16.05 GW` RE capacity (`10.65 GW` Solar), `119.44 BU` cumulative RE generation, and `26.75%` progress gauge toward the `60.00 GW` 2032 target (`43.95 GW` remaining). Solar/Wind/Hydro mix (`MU`) and Solar vs. Wind CUF trends.* | *`39` official coal stations (`67,364 MW`), largest station `4,760 MW` (Vindhyachal), and `74.55%` avg sample PLF. Top 15 stations horizontal bar, regional donut (`Western 31.21%`, `Eastern 30.16%`, `Northern 20.56%`), and station registry with Illustrative Sample PLF.* |

## Deliverables & Direct Links
| Deliverable | Description | Direct Link |
| :--- | :--- | :--- |
| **Power BI Project (`.pbip`)** | Primary unified corporate 5-page Power BI Desktop project (PBIR + TMDL semantic model, 24 live DAX measures, theme & logo) | [`powerbi/NTPC_Dashboard.pbip`](powerbi/NTPC_Dashboard.pbip) |
| **Power BI Report & Model Folders** | Version-controlled JSON page/visual definitions (`PBIR`) and `TMDL` star-schema semantic model | [`NTPC_Dashboard.Report/`](powerbi/NTPC_Dashboard.Report/) · [`NTPC_Dashboard.SemanticModel/`](powerbi/NTPC_Dashboard.SemanticModel/) |
| **Power BI Theme, Logo & Guide** | Corporate JSON theme, NTPC bilingual badge logo, and 5-page layout specification | [`NTPC_Theme.json`](powerbi/NTPC_Theme.json) · [`ntpc_logo.png`](powerbi/assets/ntpc_logo.png) · [`Dashboard_Guide.md`](powerbi/Dashboard_Guide.md) |
| **Power BI Workbook (`.pbix`) & PDF** | Baseline standalone `.pbix` workbook and optional offline 5-page static PDF export (screenshots above are direct Desktop captures) | [`powerbi/NTPC_Dashboard.pbix`](powerbi/NTPC_Dashboard.pbix) · [`powerbi/NTPC_Dashboard.pdf`](powerbi/NTPC_Dashboard.pdf) |
| **Streamlit Interactive Web App** | 5-page Python & Plotly dashboard matching the Power BI Fortune 500 corporate design | [https://ntpc-data-analytics.streamlit.app](https://ntpc-data-analytics.streamlit.app) · [`dashboard/app.py`](dashboard/app.py) |
| **Excel Analytics Workbook** | 7-tab formula-driven workbook with KPIs, financial/generation models, and native charts | [`excel/NTPC_Analytics.xlsx`](excel/NTPC_Analytics.xlsx) |
| **Executive PDF Report** | 6-page publication-grade analytical report with embedded high-res visuals | [`reports/Project_Report.pdf`](reports/Project_Report.pdf) |
| **Stakeholder Presentation Deck** | 13-slide executive & interview-ready PowerPoint deck (also available as PDF) | [`reports/Project_Presentation.pptx`](reports/Project_Presentation.pptx) · [`Project_Presentation.pdf`](reports/Project_Presentation.pdf) |

## Repository Structure
```text
NTPC-Data-Analytics/
├── data/
│   ├── raw/                            # 5 authentic publicly sourced NTPC CSV datasets (Actual Reported)
│   ├── processed/                      # 8 cleaned & feature-engineered CSV datasets (Actual + Calculated)
│   └── sample/                         # Clearly labeled illustrative plant-level PLF dataset (Illustrative Sample)
├── notebooks/                          # 4 executed Jupyter notebooks (Collection, Cleaning, EDA, Insights)
├── sql/                                # schema.sql, database_setup.py, ntpc_analytics.db, 27 analysis_queries.sql
├── dashboard/                          # 5-page Streamlit web app (app.py, charts.py, utils.py)
├── excel/                              # 7-tab formula-driven workbook (NTPC_Analytics.xlsx)
├── powerbi/
│   ├── NTPC_Dashboard.pbip             # Primary Power BI Project entry point
│   ├── NTPC_Dashboard.Report/          # PBIR 5-page report definition, registered theme & logo
│   ├── NTPC_Dashboard.SemanticModel/   # TMDL star-schema model & 24 live DAX measures
│   ├── assets/ntpc_logo.png            # Corporate logo shared by Power BI and Streamlit
│   ├── NTPC_Theme.json                 # Unified Fortune 500 corporate Power BI theme
│   ├── Dashboard_Guide.md              # 5-page layout grid & visual specification
│   ├── DAX_Measures.md                 # 28-measure DAX reference library
│   ├── NTPC_Dashboard.pbix             # Baseline standalone workbook
│   └── NTPC_Dashboard.pdf              # Optional offline PDF export
├── reports/                            # Project_Report.pdf, Project_Presentation.pptx, Project_Presentation.pdf, Business_Insights.md
├── screenshots/                        # 5 direct Power BI Desktop captures (pbi_01..pbi_05) + 9 analytical charts & diagrams
├── docs/                               # DATA_DICTIONARY.md, PROJECT_ARCHITECTURE.md, SQL_DOCUMENTATION.md, PORTFOLIO_MATERIALS.md
├── .gitignore                          # Excludes Python caches and Power BI localSettings.json / cache.abf
├── BUSINESS_INSIGHTS.md
├── PROJECT_REPORT.md
├── requirements.txt
└── README.md
```

## Technology Stack
| Layer | Tools & Libraries |
| :--- | :--- |
| **Data Engineering & EDA** | Python 3, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Jupyter Notebooks |
| **Relational Database & SQL** | SQLite 3 (9-table Star Schema, 27 Analytical SQL Queries with CTEs & Window Functions) |
| **Interactive BI & Spreadsheets** | Power BI Desktop (`.pbip` / PBIR / TMDL + `.pbix`, 24 live DAX measures & 28-measure library, JSON Theme), Streamlit, Plotly, Microsoft Excel (`openpyxl`, live formulas & charts) |
| **Reporting & Portfolio** | Executive PDF Report, 13-Slide PowerPoint Deck, Git & GitHub |

## Data Sources & Integrity
All financial, capacity, generation, operational KPI, coal supply, and station capacity figures are sourced from publicly available disclosures:
- [NTPC Integrated Annual Report 2025-26](https://ntpc.co.in/sites/default/files/annual-report/complete-reports/Annual%20Report%202025-26%20%283%29.pdf)
- [NTPC Sustainability Data Trends 2025-26](https://ntpc.co.in/sites/default/files/inline-files/Sustainability%20Data%20Trends%2025-26_0.pdf)
- [NTPC Official Coal Power Stations Registry](https://ntpc.co.in/power-generation/coal-stations)
- [NTPC FY26 Financial Results Press Release](https://ntpc.co.in/media/press-releases/ntpc-announces-robust-financial-performance-fy26)
- [NSE/BSE Consolidated Financial Filings (FY16–FY26)](https://www.venturasecurities.com/invest/stocks/ntpc-ltd-share-price/results)

> **Transparency Note (Data Provenance)**: Every dataset explicitly distinguishes **Actual Reported** figures (NTPC Annual Reports, Sustainability Data Trends, Coal Stations Registry, NSE/BSE filings), **Calculated** metrics (margins, CAGRs, CUF, auxiliary %, PLF spreads), and **Illustrative Sample** data (`data/sample/plant_performance_illustrative.csv` pairs real NTPC station names and capacities with calibrated illustrative multi-year PLF figures solely for demonstrating plant-level BI drilldowns).

## How to Run Locally
```bash
# 1. Clone the repository
git clone https://github.com/AvinashSavana07/NTPC-Data-Analytics.git
cd NTPC-Data-Analytics

# 2. Install dependencies
pip install -r requirements.txt

# 3. Rebuild the SQLite analytical database (optional — pre-built in sql/ntpc_analytics.db)
python sql/database_setup.py

# 4. Launch the 5-page interactive Streamlit dashboard
streamlit run dashboard/app.py
```

### Opening the Power BI Dashboard
- **Enhanced Project (Recommended)**: Open [`powerbi/NTPC_Dashboard.pbip`](powerbi/NTPC_Dashboard.pbip) in Microsoft Power BI Desktop (Windows) with the PBIR/TMDL preview features enabled. Local `.pbi/localSettings.json` and `.pbi/cache.abf` are regenerated automatically on open.
- **Note on CSV Source Paths**: The semantic model TMDL table expressions point to local CSV paths under `data/processed/`; update the `p = pathlib.Path(...)` / `File.Contents(...)` path in Power Query (or TMDL) to match your clone folder before clicking Refresh.
- **Baseline Workbook**: [`powerbi/NTPC_Dashboard.pbix`](powerbi/NTPC_Dashboard.pbix) is also kept in `powerbi/` for standalone opening (see [`powerbi/Dashboard_Guide.md`](powerbi/Dashboard_Guide.md) for the full visual and layout spec).

## Key Analytical Visuals
| Financial Growth (FY16–FY26) | Renewable Energy Transition (FY21–FY26) |
| :---: | :---: |
| ![Financial Trends](screenshots/01_financial_trends.png) | ![Renewable Transition](screenshots/03_renewable_transition.png) |
