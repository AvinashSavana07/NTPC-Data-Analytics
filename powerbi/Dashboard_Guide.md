# NTPC Power BI Dashboard

The Power BI report is a five-page, 16:9 interactive portfolio view. The redesigned shell pairs a deep-navy frame with light analysis panels, vivid KPI accents, a shared fiscal-year slicer, and page navigation. The companion Streamlit dashboard uses the same NTPC navy, teal and amber system, with additional fuel, reliability and dataset-explorer views.

The report header carries NTPC's bilingual logo on all five pages. The source image is included at [`assets/grid_intelligence/ntpc_logo_official.png`](assets/grid_intelligence/ntpc_logo_official.png) and comes from [NTPC's official website](https://ntpc.co.in/themes/ntpc/images/logo.png).

## Report pages

| Page | Decision question | Primary visuals |
| --- | --- | --- |
| **Executive Overview** | How large is the group, and how are earnings and output moving? | Latest-year capacity and financial KPIs; revenue and attributable profit trend; gross and net generation trend; latest installed-capacity mix. |
| **Power Generation** | What is the generation mix and how does the coal fleet perform? | Gross generation by source; installed capacity by source; gross output vs. energy sent out; NTPC vs. all-India coal PLF benchmark. |
| **Financials** | How are margins, returns and leverage changing? | Revenue and attributable net profit; EBITDA, net-profit and ROE trends; debt-to-equity trend; annual results table. |
| **Renewables** | How quickly is the clean portfolio growing? | Renewable capacity by technology; renewable generation by technology; 60 GW target progress; renewable capacity and output shares. |
| **Coal Fleet** | Where is the coal fleet capacity located? | Official station count and capacity; top stations by commissioned MW; regional capacity; state capacity bubble map; station register and explicitly illustrative station PLF sample. |

## Filter behavior

- The report-wide financial-year slicer selects the period for all visuals connected to the calendar dimension.
- Generation, renewable and fuel series begin later than the financial series. A period without observations in a fact table produces a blank visual rather than a zero.
- The station roster is a static official register and is filtered by region. The sample PLF table is a separate illustrative dataset, not a reported plant KPI.
- KPI cards show the latest observed year within the current filter context. They do not add annual capacity or ratio values across years.

## Data model and measures

The report uses the cleaned CSV model described in [`../docs/PROJECT_ARCHITECTURE.md`](../docs/PROJECT_ARCHITECTURE.md). The calendar dimension filters the annual financial, capacity, generation, renewable, operational and fuel fact tables. The station dimension relates to the sample plant-performance table. Review [`DAX_Measures.md`](DAX_Measures.md) for the calculation library and [`../docs/DATA_DICTIONARY.md`](../docs/DATA_DICTIONARY.md) for field definitions.

The included [`NTPC_Theme.json`](NTPC_Theme.json) defines the shared Segoe UI typography, high-contrast data colors and understated visual formatting. Editable page artwork is stored in [`assets/grid_intelligence/`](assets/grid_intelligence/) and can be regenerated with [`../scripts/build_powerbi_backgrounds.py`](../scripts/build_powerbi_backgrounds.py). Run `python scripts/build_powerbi_backgrounds.py --pbix powerbi/NTPC_Dashboard.pbix --out-dir powerbi/assets/grid_intelligence` from the project root, then assign the five images through Design → Page background in Power BI Desktop. The native interactive report is [`NTPC_Dashboard.pbix`](NTPC_Dashboard.pbix).

The Coal Fleet map groups stations by `plant_details[state]` and sizes bubbles with the `Total Coal Capacity (MW)` measure. Power BI currently displays an Azure Maps upgrade notice in this environment; the upgrade control says an administrator must enable it. The working standard map remains in the report. Microsoft documents the upgrade path in [Map and Filled Map conversion guidance](https://learn.microsoft.com/en-us/azure/azure-maps/power-bi-visual-conversion).

## Preview and provenance

[`NTPC_Dashboard.pdf`](NTPC_Dashboard.pdf) and the `screenshots/pbi_*.png` files are data-backed portfolio previews generated from the cleaned project tables. They use the report's page sequence and color system; they are not a Power BI Desktop export. The `.pbix` remains the interactive report source.

Data is tagged in the processed files as **Actual Reported**, **Calculated**, or **Illustrative Sample**. Pages 1–4 use reported group series and calculated ratios. The coal station register uses official station names and capacities. Station-level annual PLF values are illustrative and must not be presented as official plant performance.

## Open the interactive report

Open [`NTPC_Dashboard.pbix`](NTPC_Dashboard.pbix) in Power BI Desktop. The CSV sources are under `data/processed/`; if refreshing the model, keep the year slicer relationship on the calendar dimension and preserve the illustrative-data note on the Coal Fleet page.
