# Project Architecture — NTPC Power Generation & Business Performance Analytics

![Project Architecture](../screenshots/00_project_architecture.png)

## Layer-by-Layer Design
1. **Data Ingestion Layer (`data/raw/`, `data/sample/`)**: Stores immutable raw CSV extracts compiled from official NTPC Limited public disclosures (Annual Reports, Sustainability Data Trends 2025–26, Investor Presentations, Coal Station Registry, NSE/BSE filings) alongside a clearly isolated illustrative sample dataset for plant-level PLF.
2. **ETL & Analytical Processing Layer (`notebooks/`, `data/processed/`)**: Python (Pandas, NumPy, SciPy) cleans missing values, validates physical/accounting constraints, computes financial & operational KPIs (EBITDA margin, ROE, D/E, CAGR, CUF, Auxiliary %, PLF spread), and writes analysis-ready CSVs.
3. **Relational Data Warehouse Layer (`sql/ntpc_analytics.db`)**: SQLite 3 star-schema database with `calendar` and `plant_details` dimensions linked to 7 fact tables, queried by 27 validated SQL scripts (`sql/analysis_queries.sql`) covering window functions (`LAG`, `RANK`, `DENSE_RANK`, running totals), CTEs, and multi-table joins.
4. **Business Intelligence & Presentation Layer (`dashboard/`, `excel/`, `powerbi/`, `reports/`)**:
   - **Streamlit 7-View Web App**: Interactive Plotly visuals, shared fiscal-year and region filters, fuel and reliability views, and filtered CSV downloads.
   - **Excel Analytics Workbook**: 7 formatted sheets with live formulas, conditional formatting, and native charts.
   - **Power BI Package**: Five-page interactive Power BI Desktop report (`NTPC_Dashboard.pbix`), DAX measure library, custom NTPC JSON theme, page guide, and a data-backed static PDF preview generated from the cleaned tables.
   - **Executive Deliverables**: Publication-grade PDF Report (`Project_Report.pdf`) and 13-slide interview-ready PowerPoint deck (`Project_Presentation.pptx`).
