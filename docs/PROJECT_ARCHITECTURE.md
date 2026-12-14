# Project Architecture — NTPC Power Generation & Business Performance Analytics

![Project Architecture](../screenshots/00_project_architecture.png)

## Layer-by-Layer Design
1. **Data Ingestion Layer (`data/raw/`, `data/sample/`)**: Stores immutable raw CSV extracts compiled from official NTPC Limited public disclosures (Annual Reports, Sustainability Data Trends 2025–26, Investor Presentations, Coal Station Registry, NSE/BSE filings) alongside a clearly isolated illustrative sample dataset for plant-level PLF.
2. **ETL & Analytical Processing Layer (`notebooks/`, `data/processed/`)**: Python (Pandas, NumPy, SciPy) cleans missing values, validates physical/accounting constraints, computes financial & operational KPIs (EBITDA margin, ROE, D/E, CAGR, CUF, Auxiliary %, PLF spread), and writes analysis-ready CSVs.
3. **Relational Data Warehouse Layer (`sql/ntpc_analytics.db`)**: SQLite 3 star-schema database with `calendar` and `plant_details` dimensions linked to 7 fact tables, queried by 27 validated SQL scripts (`sql/analysis_queries.sql`) covering window functions (`LAG`, `RANK`, `DENSE_RANK`, running totals), CTEs, and multi-table joins.
4. **Business Intelligence & Presentation Layer (`dashboard/`, `excel/`, `powerbi/`, `reports/`)**:
   - **Streamlit 5-Page Web App**: Interactive Plotly visuals, slicers, and CSV exports.
   - **Excel Analytics Workbook**: 7 formatted sheets with live formulas, conditional formatting, and native charts.
   - **Power BI Package**: 5-page Fortune 500 corporate Power BI Project (`NTPC_Dashboard.pbip`, `NTPC_Dashboard.Report/` PBIR + `NTPC_Dashboard.SemanticModel/` TMDL with 24 live DAX measures), `NTPC_Theme.json`, `assets/ntpc_logo.png`, `DAX_Measures.md` (28-measure reference library), `Dashboard_Guide.md`, plus baseline `NTPC_Dashboard.pbix` and optional `NTPC_Dashboard.pdf`.
   - **Executive Deliverables**: Publication-grade PDF Report (`Project_Report.pdf`) and 13-slide interview-ready PowerPoint deck (`Project_Presentation.pptx`).
