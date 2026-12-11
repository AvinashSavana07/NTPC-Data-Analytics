# NTPC Grid Intelligence

An end-to-end analytics project on NTPC Limited, combining financial performance, power generation, coal fleet operations, fuel security and the renewable transition in one reporting system.

![NTPC dashboard preview](screenshots/pbi_01_executive_overview.png)

**Reporting period:** FY2016-FY2026 for financials; FY2021-FY2026 for group capacity, generation and renewables. The coal station roster contains 39 officially listed stations. Values and source notes are carried through the data pipeline, dashboard and reports.

## Project readout

- Group operating capacity reached **87.79 GW** in FY2026. Gross generation was **432.18 BU** and net generation was **402.56 BU**.
- Consolidated revenue was **₹1,87,385 crore** and attributable net profit was **₹24,682 crore** in FY2026.
- Renewable capacity reached **16.05 GW**, or **18.29%** of group capacity. Renewable generation was **32.84 BU**.
- NTPC coal fleet PLF was **72.04%** in FY2026, **6.47 percentage points** above the all-India coal PLF.
- Captive mine output reached **45.8 MMT** in FY2025; imported coal receipts were **2.3 MMT** in that year.

## Dashboard suite

### Power BI

Open the interactive five-page report in [Power BI Desktop](powerbi/NTPC_Dashboard.pbix), or use the [five-page dashboard preview](powerbi/NTPC_Dashboard.pdf).

| Page | Focus |
| --- | --- |
| Executive Overview | Scale, earnings, output and installed mix |
| Power Generation | Source mix, energy sent out and coal fleet PLF |
| Financials | Earnings, margins, returns and leverage |
| Renewables | Technology buildout, output and 60 GW ambition |
| Coal Fleet | Station roster, regional capacity and data integrity |

The companion previews are generated from the cleaned project datasets and follow the report page sequence and colors. They are data-backed static portfolio views, not a Power BI Desktop export. See the [Power BI guide](powerbi/Dashboard_Guide.md) for filter behavior and page details.

| Executive overview | Power generation |
| --- | --- |
| ![Executive overview](screenshots/pbi_01_executive_overview.png) | ![Power generation](screenshots/pbi_02_power_generation.png) |

| Financial performance | Energy transition |
| --- | --- |
| ![Financial performance](screenshots/pbi_03_financial_performance.png) | ![Energy transition](screenshots/pbi_04_renewable_energy.png) |

![Coal fleet](screenshots/pbi_05_plant_performance.png)

### Streamlit

Run the interactive dashboard locally:

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

It includes seven views: executive overview, power generation, financial performance, energy transition, coal fleet, fuel and reliability, and a data explorer. The shared fiscal-year window filters the annual series; the region filter applies to the station roster and illustrative sample. CSV downloads are available in the data explorer.

## Data and analytical workflow

```text
data/raw  ->  notebooks  ->  data/processed  ->  SQL / Excel / Power BI / Streamlit
```

- **Python and notebooks:** collection, cleaning, exploratory analysis and insight development.
- **SQLite:** star-schema warehouse and reusable analysis queries.
- **Power BI:** five-page interactive report, DAX measures and theme.
- **Streamlit and Plotly:** seven-page interactive dashboard with shared filters and downloads.
- **Excel and reports:** formula-driven workbook, executive report and presentation.

## Data integrity

Every processed dataset distinguishes **Actual Reported**, **Calculated** and **Illustrative Sample** fields. Financial, generation, renewable, fuel and station roster observations use public NTPC disclosures or regulator benchmarks. Ratios and growth rates are calculated from the supplied observations. The station-level annual PLF sample uses official station names and capacity paired with illustrative performance values; it is clearly marked in both dashboards. Use the reported fleet PLF benchmark for official comparison.

Key references include NTPC annual reports, Sustainability Data Trends, the NTPC coal station register and published financial results. Source URLs are retained in the cleaned/raw tables where available. See the [data dictionary](docs/DATA_DICTIONARY.md), [architecture](docs/PROJECT_ARCHITECTURE.md) and [business insights](BUSINESS_INSIGHTS.md).

## Repository map

```text
data/processed/       Cleaned annual financial, operations and fleet tables
notebooks/            Data collection, cleaning, EDA and insight notebooks
sql/                  Warehouse schema, build script and analysis queries
dashboard/            Streamlit app, chart builders and shared utilities
powerbi/              PBIX report, theme, DAX library, guide and PDF preview
excel/                Analytics workbook
reports/              Executive report and presentation
screenshots/          Five dashboard previews and project visuals
scripts/              Rebuild the static Power BI page previews
docs/                 Data dictionary, architecture and SQL documentation
```

Rebuild the five dashboard preview images and PDF after updating the cleaned CSVs:

```bash
python scripts/build_dashboard_previews.py
```
