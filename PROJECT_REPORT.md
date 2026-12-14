# NTPC Power Generation & Business Performance Analytics

![Project Architecture](screenshots/00_project_architecture.png)

## Project Overview
An end-to-end, industry-grade Data Analytics & Business Intelligence portfolio project analyzing **NTPC Limited** (National Thermal Power Corporation), India's largest integrated power utility (~87.8 GW operational group capacity / 89.1 GW incl. international JV; ~23% of India's electricity generation).

Built using **Python, SQL (SQLite), Excel, Power BI (DAX), and Streamlit**, this repository evaluates 11 years of consolidated financials (**FY2016–FY2026**), 6 years of fuel-wise power generation and renewable energy expansion (**FY2021–FY2026**), coal supply security, operational efficiency (PLF, PAF, receivables, workforce), and NTPC's official 39-station coal fleet.

## Executive Dashboard Preview
![Power BI Desktop — Page 1: Executive Overview](screenshots/pbi_01_executive_overview.png)

## Key Business Insights at a Glance
- **2.38x Revenue & 2.43x Net Profit Growth (FY16–FY26)**: Revenue grew from ₹78,705.5 Cr to ₹1,87,384.6 Cr (9.06% CAGR); Attributable Net Profit rose to ₹24,681.7 Cr (Group PAT: ₹27,546 Cr in FY26).
- **Margin Expansion & De-leveraging**: EBITDA margin climbed from 25.92% to 30.79%, while Debt-to-Equity improved from 1.69x (FY20) to 1.32x (FY26).
- **3.16x Renewable Capacity Expansion**: Renewable capacity surged from 5.08 GW (FY21) to 16.05 GW (FY26, 18.29% share), led by a 9.2x jump in Solar capacity (1,155 MW → 10,653 MW).
- **Consistent PLF Outperformance**: NTPC coal stations beat the All-India coal PLF by +6.5 to +18.7 percentage points (72.04% vs. 65.57% in FY26; 77.44% vs. 69.95% in FY25).
- **4.16x Captive Coal Security**: Captive mine output quadrupled from 11.0 MMT (FY20) to 45.8 MMT (FY25), slashing imported coal reliance to 2.3 MMT.

## Repository Structure
```text
NTPC-Data-Analytics/
├── data/
│   ├── raw/            # 5 authentic publicly sourced NTPC CSV datasets
│   ├── processed/      # 8 cleaned & feature-engineered CSV datasets
│   └── sample/         # Clearly labeled illustrative plant-level PLF dataset
├── notebooks/          # 4 executed Jupyter notebooks (Collection, Cleaning, EDA, Insights)
├── sql/                # schema.sql, database_setup.py, ntpc_analytics.db, 27 analysis_queries.sql
├── dashboard/          # 5-page interactive Streamlit web app (app.py, charts.py, utils.py)
├── excel/              # 7-tab formula-driven workbook (NTPC_Analytics.xlsx)
├── powerbi/            # NTPC_Dashboard.pbip (PBIR + TMDL), NTPC_Theme.json, assets/ntpc_logo.png, Dashboard_Guide.md, DAX_Measures.md, baseline .pbix/.pdf
├── reports/            # Project_Report.pdf, Project_Presentation.pptx, Project_Presentation.pdf, Business_Insights.md
├── screenshots/        # 5 direct Power BI Desktop screenshots (pbi_01..pbi_05) + 9 analytical charts & diagrams
├── docs/               # DATA_DICTIONARY.md, PROJECT_ARCHITECTURE.md, SQL_DOCUMENTATION.md, PORTFOLIO_MATERIALS.md
├── requirements.txt
└── README.md
```

## Technology Stack
| Layer | Tools & Libraries |
| :--- | :--- |
| **Data Engineering & EDA** | Python 3, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Jupyter Notebooks |
| **Relational Database & SQL** | SQLite 3 (9-table Star Schema, 27 Analytical SQL Queries with Window Functions) |
| **Interactive BI & Spreadsheets** | Power BI Desktop (5-page `.pbip` / PBIR / TMDL + baseline `.pbix`, 24 live DAX measures & 28-measure library, JSON Theme), Streamlit, Plotly, Microsoft Excel (`openpyxl`, live formulas & charts) |
| **Reporting & Portfolio** | Executive PDF Report, 13-Slide Interview PowerPoint Deck, Git & GitHub |

## Data Sources & Integrity
All financial, capacity, generation, operational KPI, coal supply, and station capacity figures are sourced from publicly available disclosures:
- [NTPC Integrated Annual Report 2025-26](https://ntpc.co.in/sites/default/files/annual-report/complete-reports/Annual%20Report%202025-26%20%283%29.pdf)
- [NTPC Sustainability Data Trends 2025-26](https://ntpc.co.in/sites/default/files/inline-files/Sustainability%20Data%20Trends%2025-26_0.pdf)
- [NTPC Official Coal Power Stations Registry](https://ntpc.co.in/power-generation/coal-stations)
- [NTPC FY26 Financial Results Press Release](https://ntpc.co.in/media/press-releases/ntpc-announces-robust-financial-performance-fy26)
- [NSE/BSE Consolidated Financial Filings (FY16–FY26)](https://www.venturasecurities.com/invest/stocks/ntpc-ltd-share-price/results)

> **Transparency Note**: `data/sample/plant_performance_illustrative.csv` uses real NTPC station names and capacities paired with calibrated illustrative multi-year PLF figures solely for demonstrating plant-level BI drilldowns.

## How to Run Locally
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Rebuild the SQLite analytical database (optional — pre-built in sql/ntpc_analytics.db)
python3 sql/database_setup.py

# 3. Launch the 5-page interactive Streamlit dashboard
streamlit run dashboard/app.py
```

## Key Visuals
| Financial Growth (FY16–FY26) | Renewable Energy Transition (FY21–FY26) |
| :---: | :---: |
| ![Financial Trends](screenshots/01_financial_trends.png) | ![Renewable Transition](screenshots/03_renewable_transition.png) |


---

# Business Insights & Strategic Recommendations — NTPC Limited (FY2016–FY2026)

## Executive Q&A: 10 Core Business Questions Answered

### 1. How has NTPC's power generation changed over time?
NTPC Group gross electricity generation expanded by **39.7% between FY2021 and FY2025**, climbing from **314.07 BU** to an all-time peak of **438.68 BU**, before moderating slightly by 1.48% to **432.18 BU in FY2026** (accounting for ~23% of India's total electricity generation from 17% of national installed capacity). Net Energy Sent Out (ESO) grew in lockstep from **291.79 BU (FY21)** to **402.56 BU (FY26)**, maintaining auxiliary power consumption tightly within **6.58%–7.10%**.

### 2. Which plants contribute the most to generation and capacity?
Across NTPC's official registry of **39 coal stations (67,364 MW total: 54,750 MW own + 12,614 MW JVs/Subsidiaries)**, capacity is anchored by pithead super-thermal power stations: **Vindhyachal (4,760 MW, MP)**, **Barh (3,300 MW, Bihar)**, **Rihand (3,000 MW, UP)**, **Talcher Kaniha (3,000 MW, Odisha)**, **Sipat (2,980 MW, Chhattisgarh)**, **Korba (2,600 MW, Chhattisgarh)**, and **Ramagundam (2,600 MW, Telangana)**. The **Western (20,574 MW)** and **Eastern (18,920 MW)** regions represent **58.6%** of total coal capacity.

### 3. How has installed capacity grown?
Total Group operational capacity rose from **65,810 MW (FY21)** to **87,788 MW (FY26)** (+33.4% over 5 years; **89,108 MW** including the 1,320 MW international JV in Bangladesh). FY2026 marked NTPC's largest single-year net capacity addition (**+9,178 MW**, or +11.68% YoY), led by **5,488 MW of new renewables** alongside **3,690 MW of net thermal additions**.

### 4. How is renewable energy contributing to NTPC's portfolio?
Renewable capacity more than tripled (**3.16x**) from **5,075 MW (7.71% share)** in FY21 to **16,053 MW (18.29% share)** in FY26, driven by a **9.2x explosion in Solar capacity** (1,155 MW → 10,653 MW). Renewable generation surged **2.48x** from **13.23 BU (4.21% share)** to **32.84 BU (7.60% share)**, jumping **+52.0% YoY in FY26 alone**.

### 5. How has revenue changed over the years?
Consolidated Revenue from Operations grew **2.38x** over 11 years, from **₹78,705.5 Cr (FY16)** to **₹1,87,384.6 Cr (FY26)** (9.06% 10-year CAGR), peaking at **₹1,88,138.1 Cr in FY25**.

### 6. How has profitability evolved?
Profitability outpaced revenue growth: Operating Profit (EBITDA) expanded **2.83x** from **₹20,397.2 Cr (25.92% margin)** in FY16 to **₹57,699.7 Cr (30.79% margin)** in FY26. Net Profit attributable to owners rose **2.43x** from **₹10,162.4 Cr** to **₹24,681.7 Cr**, while total Group PAT (per NTPC Annual Report 2025–26) reached a record **₹27,546 Cr (+15% YoY)**.

### 7. Which years experienced the highest growth?
- **Revenue Growth Peak**: **FY2023 (+32.82% YoY)** as post-pandemic industrial power demand and fuel cost pass-throughs lifted revenue from ₹1,32,669 Cr to ₹1,76,207 Cr.
- **Net Profit Growth Peak**: **FY2021 (+24.26% YoY)** and **FY2024 (+20.53% YoY)**, followed by **+13.53% YoY in FY26** (Group PAT +15.0% YoY).
- **Renewable Expansion Peak**: **FY2026 (+51.94% RE capacity, +52.03% RE generation)**.

### 8. What is the relationship between generation and revenue?
Statistical analysis confirms a very strong positive linear coupling (**Pearson r = 0.96, p < 0.005**) between Gross Power Generation (BU) and Consolidated Revenue (₹ Cr) over FY21–FY26, reflecting NTPC's CERC-regulated cost-plus tariff framework. Revenue realization rose from **₹355.1 Cr/BU (FY21)** to **₹433.6 Cr/BU (FY26)**.

### 9. How has operational efficiency changed?
- **Coal PLF Outperformance**: NTPC coal stations achieved **72.04% PLF in FY26** vs. **65.57% All-India (+6.47 pp)** and **77.44% in FY25** vs. **69.95% All-India (+7.49 pp)**.
- **Availability**: Coal Plant Availability Factor (PAF) improved to **90.12% in FY26** (up from 88.79% in FY24).
- **Working Capital**: Trade receivables fell by more than half from **70 days (FY20)** to **31 days (FY25)**.
- **Fuel Self-Reliance**: Captive coal production quadrupled from **11.0 MMT (FY20)** to **45.8 MMT (FY25)**, cutting coal imports from 14.6 MMT (FY23) to 2.3 MMT (FY25).

### 10. Major Trends & Strategic Recommendations
1. **Accelerate Utility-Scale Solar + Hybrid & Storage (BESS/PSP)**: To bridge the remaining **43.95 GW** toward NTPC's **60 GW by 2032** target (~7.3 GW/year), scale NTPC Green Energy Ltd (NGEL) solar-wind hybrids and pumped hydro storage (following FY26's 750 MW Tehri PSP commissioning).
2. **Expand Captive Coal Mining & Biomass Co-firing**: Leverage NTPC Mining Ltd's 91.6 MMTPA peak capacity blocks to eliminate imported coal volatility, while scaling biomass co-firing beyond FY26's **15.19 lakh MT** (+116% YoY) to reduce thermal carbon intensity.
3. **Protect Thermal Fleet Flexibility**: Maintain >90% PAF at pithead stations (Vindhyachal, Korba, Rihand, Sipat) while investing in flexible ramping to balance rising daytime solar generation.
4. **Sustain Capital Discipline**: Keep Debt-to-Equity below **1.35x** by recycling green-energy equity (NGEL) and maintaining sub-35-day trade receivables to fund ~₹55,000+ Cr annual capex without straining ROE.
