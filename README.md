# NTPC Power Generation & Business Performance Analytics

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://ntpc-data-analytics.streamlit.app) &nbsp; **Live Deployed Dashboard:** https://ntpc-data-analytics.streamlit.app

![Project Architecture](screenshots/00_project_architecture.png)

## Project Overview
An end-to-end, industry-grade Data Analytics & Business Intelligence portfolio project analyzing **NTPC Limited** (National Thermal Power Corporation), India's largest integrated power utility (~87.8 GW operational group capacity / 89.1 GW incl. international JV; ~23% of India's electricity generation).

Built using **Python, SQL (SQLite), Excel, Power BI (`.pbix` + DAX), and Streamlit**, this repository evaluates 11 years of consolidated financials (**FY2016–FY2026**), 6 years of fuel-wise power generation and renewable energy expansion (**FY2021–FY2026**), coal supply security, operational efficiency (PLF, PAF, receivables, workforce), and NTPC's official 39-station coal fleet.

**Repository URL**: https://github.com/AvinashSavana07/NTPC-Data-Analytics

## Executive Dashboard Preview
![Power BI Executive Overview — Page 1](screenshots/pbi_01_executive_overview.png)
*Built 5-page Power BI Desktop Dashboard — Page 1: Executive Overview ([Open `.pbix`](powerbi/NTPC_Dashboard.pbix) | [View 5-Page PDF](powerbi/NTPC_Dashboard.pdf))*

## Key Business Insights at a Glance
- **2.38x Revenue & 2.43x Net Profit Growth (FY16–FY26)**: Revenue grew from ₹78,705.5 Cr to ₹1,87,384.6 Cr (9.06% CAGR); Attributable Net Profit rose to ₹24,681.7 Cr (Group PAT: ₹27,546 Cr in FY26).
- **Margin Expansion & De-leveraging**: EBITDA margin climbed from 25.92% to 30.79%, while Debt-to-Equity improved from 1.69x (FY20) to 1.32x (FY26).
- **3.16x Renewable Capacity Expansion**: Renewable capacity surged from 5.08 GW (FY21) to 16.05 GW (FY26, 18.29% share), led by a 9.2x jump in Solar capacity (1,155 MW → 10,653 MW).
- **Consistent PLF Outperformance**: NTPC coal stations beat the All-India coal PLF by +6.5 to +18.7 percentage points (72.04% vs. 65.57% in FY26; 77.44% vs. 69.95% in FY25).
- **4.16x Captive Coal Security**: Captive mine output quadrupled from 11.0 MMT (FY20) to 45.8 MMT (FY25), slashing imported coal reliance to 2.3 MMT.

## Deliverables & Direct Links
| Deliverable | Description | Direct Link |
| :--- | :--- | :--- |
| **Power BI Dashboard (`.pbix`)** | Interactive 5-page Power BI Desktop dashboard (Star Schema, 28 DAX measures, NTPC corporate theme) | [`powerbi/NTPC_Dashboard.pbix`](powerbi/NTPC_Dashboard.pbix) |
| **Power BI PDF Preview (5 Pages)** | Recruiter-friendly static 5-page PDF export of the Power BI dashboard | [`powerbi/NTPC_Dashboard.pdf`](powerbi/NTPC_Dashboard.pdf) |
| **Excel Analytics Workbook** | 7-tab formula-driven workbook with KPIs, financial/generation models, and native charts | [`excel/NTPC_Analytics.xlsx`](excel/NTPC_Analytics.xlsx) |
| **Executive PDF Report** | 6-page publication-grade analytical report with embedded high-res visuals | [`reports/Project_Report.pdf`](reports/Project_Report.pdf) |
| **Stakeholder Presentation Deck** | 13-slide executive & interview-ready PowerPoint deck (also available as PDF) | [`reports/Project_Presentation.pptx`](reports/Project_Presentation.pptx) |
| **Streamlit Interactive Web App** | 5-page Python & Plotly interactive dashboard (`streamlit run dashboard/app.py`) | [https://ntpc-data-analytics.streamlit.app](https://ntpc-data-analytics.streamlit.app) · [`dashboard/app.py`](dashboard/app.py) |

## Power BI 5-Page Interactive Dashboard Showcase
Explore the complete interactive Power BI Desktop report in [`powerbi/NTPC_Dashboard.pbix`](powerbi/NTPC_Dashboard.pbix) or review the full 5-page PDF export in [`powerbi/NTPC_Dashboard.pdf`](powerbi/NTPC_Dashboard.pdf) (built with [`powerbi/NTPC_Theme.json`](powerbi/NTPC_Theme.json) and 28 DAX measures in [`powerbi/DAX_Measures.md`](powerbi/DAX_Measures.md)).

### Page 1 — Executive Overview
![Page 1: Executive Overview](screenshots/pbi_01_executive_overview.png)
*Headline KPIs (87.79 GW installed capacity, 18.29% RE share), consolidated Revenue/EBITDA/PAT combo chart (FY2016–FY2026), gross generation trend, and installed capacity mix by source.*

| Page 2 — Power Generation Analytics | Page 3 — Financial Performance |
| :---: | :---: |
| ![Page 2: Power Generation Analytics](screenshots/pbi_02_power_generation.png) | ![Page 3: Financial Performance](screenshots/pbi_03_financial_performance.png) |
| *Generation mix by source (Coal, Gas, RE), NTPC vs. All-India Coal PLF outperformance, Gross vs. Net generation, and 6.86% auxiliary consumption.* | *EBITDA, Net Profit & ROE margin trends (FY16–FY26), Consolidated Revenue YoY Growth %, Debt-to-Equity ratio, and FY2016–FY2026 financial summary matrix.* |

| Page 4 — Renewable Energy Analytics | Page 5 — Plant Performance |
| :---: | :---: |
| ![Page 4: Renewable Energy Analytics](screenshots/pbi_04_renewable_energy.png) | ![Page 5: Plant Performance](screenshots/pbi_05_plant_performance.png) |
| *16.05 GW RE capacity (26.75% of 60 GW 2032 target gauge), 10.65 GW Solar capacity, Solar/Wind/Hydro generation mix, and Solar vs. Wind CUF trends.* | *39 official coal stations (67,364 MW), Top 15 stations led by Vindhyachal (4,760 MW), regional capacity donut, and station registry with Illustrative Sample PLF.* |

## Repository Structure
```text
NTPC-Data-Analytics/
├── data/
│   ├── raw/            # 5 authentic publicly sourced NTPC CSV datasets (Actual Reported)
│   ├── processed/      # 8 cleaned & feature-engineered CSV datasets (Actual + Calculated)
│   └── sample/         # Clearly labeled illustrative plant-level PLF dataset (Illustrative Sample)
├── notebooks/          # 4 executed Jupyter notebooks (Collection, Cleaning, EDA, Insights)
├── sql/                # schema.sql, database_setup.py, ntpc_analytics.db, 27 analysis_queries.sql
├── dashboard/          # 5-page interactive Streamlit web app (app.py, charts.py, utils.py)
├── excel/              # 7-tab formula-driven workbook (NTPC_Analytics.xlsx)
├── powerbi/            # Built 5-page NTPC_Dashboard.pbix, NTPC_Dashboard.pdf, DAX_Measures.md, NTPC_Theme.json, Dashboard_Guide.md
├── reports/            # Project_Report.pdf, Project_Presentation.pptx, Project_Presentation.pdf, Business_Insights.md
├── screenshots/        # 14 high-resolution PNGs (5 Power BI dashboard pages + 9 analytical charts & diagrams)
├── docs/               # DATA_DICTIONARY.md, PROJECT_ARCHITECTURE.md, SQL_DOCUMENTATION.md, PORTFOLIO_MATERIALS.md
├── .gitignore
├── BUSINESS_INSIGHTS.md
├── PROJECT_REPORT.md
├── requirements.txt
└── README.md
```

## Technology Stack
| Layer | Tools & Libraries |
| :--- | :--- |
| **Data Engineering & EDA** | Python 3, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Jupyter Notebooks |
| **Relational Database & SQL** | SQLite 3 (9-table Star Schema, 27 Analytical SQL Queries with Window Functions) |
| **Interactive BI & Spreadsheets** | Power BI Desktop (5-page `.pbix` + PDF Preview, 28 DAX Measures & JSON Theme), Streamlit, Plotly, Microsoft Excel (`openpyxl`, live formulas & charts) |
| **Reporting & Portfolio** | Executive PDF Report, 13-Slide Interview PowerPoint Deck, Git & GitHub |

## Data Sources & Integrity
All financial, capacity, generation, operational KPI, coal supply, and station capacity figures are sourced from publicly available disclosures:
- [NTPC Integrated Annual Report 2025-26](https://ntpc.co.in/sites/default/files/annual-report/complete-reports/Annual%20Report%202025-26%20%283%29.pdf)
- [NTPC Sustainability Data Trends 2025-26](https://ntpc.co.in/sites/default/files/inline-files/Sustainability%20Data%20Trends%2025-26_0.pdf)
- [NTPC Official Coal Power Stations Registry](https://ntpc.co.in/power-generation/coal-stations)
- [NTPC FY26 Financial Results Press Release](https://ntpc.co.in/media/press-releases/ntpc-announces-robust-financial-performance-fy26)
- [NSE/BSE Consolidated Financial Filings (FY16–FY26)](https://www.venturasecurities.com/invest/stocks/ntpc-ltd-share-price/results)

> **Transparency Note (Data Provenance)**: Every dataset explicitly distinguishes **Actual Reported** figures (sourced from NTPC Annual Reports, Sustainability Data Trends, Coal Stations Registry, and NSE/BSE filings), **Calculated** metrics (margins, CAGRs, CUF, auxiliary %, PLF spreads), and **Illustrative Sample** data (`data/sample/plant_performance_illustrative.csv` uses real NTPC station names and capacities paired with calibrated illustrative multi-year PLF figures solely for demonstrating plant-level BI drilldowns).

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

### Viewing the Power BI Dashboard
- **Interactive Desktop File**: Download and open [`powerbi/NTPC_Dashboard.pbix`](powerbi/NTPC_Dashboard.pbix) in Microsoft Power BI Desktop (Windows).
- **Quick PDF Preview**: Open [`powerbi/NTPC_Dashboard.pdf`](powerbi/NTPC_Dashboard.pdf) directly for a 5-page visual walkthrough of all report tabs (see [`powerbi/Dashboard_Guide.md`](powerbi/Dashboard_Guide.md) for data model and visual specifications).

## Key Visuals
| Financial Growth (FY16–FY26) | Renewable Energy Transition (FY21–FY26) |
| :---: | :---: |
| ![Financial Trends](screenshots/01_financial_trends.png) | ![Renewable Transition](screenshots/03_renewable_transition.png) |
