# NTPC Power Generation & Business Performance — Power BI DAX Measures Library

> **Power BI Deliverables:** This file is the DAX measure library for the five-page Power BI report ([`NTPC_Dashboard.pbix`](NTPC_Dashboard.pbix)). The companion PDF is a data-backed static page preview generated from the cleaned project tables, not a Power BI Desktop export. The [`NTPC_Theme.json`](NTPC_Theme.json) theme and [`Dashboard_Guide.md`](Dashboard_Guide.md) page specification document the report styling and behavior. The seven-view Streamlit dashboard runs with `streamlit run dashboard/app.py`.

## 1. Financial KPIs (`ntpc_financials`)

```dax
Total Revenue (Cr) = SUM(ntpc_financials[revenue_cr])

Total EBITDA (Cr) = SUM(ntpc_financials[operating_profit_cr])

Total Operating Expenses (Cr) = SUM(ntpc_financials[operating_expenses_cr])

Total Net Profit (Cr) = SUM(ntpc_financials[net_profit_cr])

EBITDA Margin % = DIVIDE([Total EBITDA (Cr)], [Total Revenue (Cr)], 0)

Net Profit Margin % = DIVIDE([Total Net Profit (Cr)], [Total Revenue (Cr)], 0)

Return on Equity (ROE) % = DIVIDE([Total Net Profit (Cr)], AVERAGE(ntpc_financials[net_worth_cr]), 0)

Debt to Equity Ratio = DIVIDE(AVERAGE(ntpc_financials[total_debt_cr]), AVERAGE(ntpc_financials[net_worth_cr]), 0)

Revenue YoY Growth % =
VAR CurrentRev = [Total Revenue (Cr)]
VAR PrevRev =
    CALCULATE(
        [Total Revenue (Cr)],
        FILTER(ALL(calendar), calendar[fy_end_year] = MAX(calendar[fy_end_year]) - 1)
    )
RETURN DIVIDE(CurrentRev - PrevRev, PrevRev, BLANK())

Net Profit YoY Growth % =
VAR CurrentPAT = [Total Net Profit (Cr)]
VAR PrevPAT =
    CALCULATE(
        [Total Net Profit (Cr)],
        FILTER(ALL(calendar), calendar[fy_end_year] = MAX(calendar[fy_end_year]) - 1)
    )
RETURN DIVIDE(CurrentPAT - PrevPAT, PrevPAT, BLANK())

Cumulative Revenue (Cr) =
CALCULATE(
    [Total Revenue (Cr)],
    FILTER(ALLSELECTED(calendar), calendar[fy_end_year] <= MAX(calendar[fy_end_year]))
)
```

## 2. Power Generation & Capacity KPIs (`installed_capacity`, `power_generation`)

```dax
Latest Installed Capacity (MW) =
CALCULATE(
    MAX(installed_capacity[total_capacity_mw]),
    LASTNONBLANK(calendar[fy_end_year], MAX(installed_capacity[total_capacity_mw]))
)

Latest Installed Capacity (GW) = DIVIDE([Latest Installed Capacity (MW)], 1000, 0)

Total Gross Generation (BU) = SUM(power_generation[total_gross_gen_bu])

Total Net Generation (BU) = SUM(power_generation[total_net_gen_bu])

Auxiliary Consumption % =
DIVIDE(
    SUM(power_generation[total_gross_gen_mu]) - SUM(power_generation[total_net_gen_mu]),
    SUM(power_generation[total_gross_gen_mu]),
    0
)

Generation YoY Growth % =
VAR CurrentGen = [Total Gross Generation (BU)]
VAR PrevGen =
    CALCULATE(
        [Total Gross Generation (BU)],
        FILTER(ALL(calendar), calendar[fy_end_year] = MAX(calendar[fy_end_year]) - 1)
    )
RETURN DIVIDE(CurrentGen - PrevGen, PrevGen, BLANK())

Revenue per BU (Cr) = DIVIDE([Total Revenue (Cr)], [Total Gross Generation (BU)], 0)
```

## 3. Renewable Energy KPIs (`renewable_energy`)

```dax
Renewable Capacity (MW) = MAX(renewable_energy[renewable_capacity_mw])

Renewable Capacity Share % =
DIVIDE([Renewable Capacity (MW)], [Latest Installed Capacity (MW)], 0)

Renewable Generation (BU) = DIVIDE(SUM(renewable_energy[renewable_gen_mu]), 1000, 0)

Renewable Generation Share % =
DIVIDE(SUM(renewable_energy[renewable_gen_mu]), SUM(power_generation[total_gross_gen_mu]), 0)

Progress to 60 GW Target % = DIVIDE([Renewable Capacity (MW)], 60000, 0)

Solar Share of RE Capacity % =
DIVIDE(MAX(renewable_energy[solar_capacity_mw]), [Renewable Capacity (MW)], 0)
```

## 4. Operational Efficiency & Plant KPIs (`operational_kpis`, `plant_performance_sample`)

```dax
NTPC Coal PLF % = AVERAGE(operational_kpis[ntpc_coal_plf_pct]) / 100

All-India Coal PLF % = AVERAGE(operational_kpis[all_india_coal_plf_pct]) / 100

PLF Outperformance (pp) =
AVERAGE(operational_kpis[ntpc_coal_plf_pct]) - AVERAGE(operational_kpis[all_india_coal_plf_pct])

Plant PLF Rank (Sample) =
RANKX(ALLSELECTED(plant_details[station_name]), AVERAGE(plant_performance_sample[plf_pct]), , DESC, DENSE)
```
