"""NTPC Grid Intelligence — interactive portfolio analytics."""

import html
import streamlit as st
import pandas as pd

from utils import load_all_datasets, format_crore, format_gw, latest_row
from charts import (
    plot_financial_trend,
    plot_capacity_mix,
    plot_capacity_donut,
    plot_generation_trend,
    plot_generation_mix,
    plot_renewable_breakdown,
    plot_renewable_capacity,
    plot_plf_benchmark,
    plot_margins,
    plot_plant_capacity,
    plot_fuel_mix,
    plot_fuel_security,
    plot_debt_trend,
    plot_sample_plf,
)


st.set_page_config(
    page_title="NTPC | Grid Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      :root {
        --navy: #0B2C50;
        --blue: #0B3D91;
        --teal: #008080;
        --amber: #D97706;
        --green: #15803D;
        --sky: #0284C7;
        --ink: #10233F;
        --muted: #65758B;
        --line: #DFE7F0;
        --canvas: #F2F5F9;
      }
      .stApp { background: var(--canvas); color: var(--ink); }
      .main .block-container { max-width: 1500px; padding-top: 1.7rem; padding-bottom: 2.5rem; }
      [data-testid="stSidebar"] > div:first-child {
        background: linear-gradient(180deg, #0B2C50 0%, #102B47 100%);
        border-right: 1px solid rgba(255,255,255,.08);
      }
      [data-testid="stSidebar"] * { color: #E8F0F8; }
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p { color: #B9C9DC; }
      [data-testid="stSidebar"] [data-testid="stRadio"] label {
        border-radius: 8px; padding: .35rem .5rem; transition: background .15s ease;
      }
      [data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: rgba(255,255,255,.08); }
      [data-testid="stSidebar"] [data-testid="stSlider"] [role="slider"] { background: #51C4B7; }
      h1, h2, h3 { color: var(--ink); letter-spacing: -.025em; }
      h1 { font-size: 2.15rem !important; margin-bottom: .2rem !important; }
      h2 { font-size: 1.28rem !important; }
      .brand-lockup { display:flex; align-items:center; gap:.65rem; margin:.1rem 0 .25rem; }
      .brand-mark { display:grid; place-items:center; width:2.25rem; height:2.25rem; border-radius:9px;
        color:#fff; font-size:1.15rem; background:linear-gradient(145deg,#179B91,#0B3D91); }
      .brand-name { color:#fff; font-size:1rem; font-weight:750; letter-spacing:.01em; }
      .brand-sub { color:#B9C9DC; font-size:.72rem; margin-left:2.9rem; margin-top:-.25rem; }
      .sidebar-label { color:#93A9C2; font-size:.66rem; letter-spacing:.13em; text-transform:uppercase;
        font-weight:700; margin:.8rem 0 .25rem; }
      .page-kicker { color:var(--teal); text-transform:uppercase; letter-spacing:.13em; font-size:.7rem;
        font-weight:800; margin-bottom:.25rem; }
      .page-description { color:var(--muted); margin-top:0; font-size:.96rem; }
      .topline { display:flex; justify-content:space-between; align-items:center; gap:1rem; }
      .period-pill { display:inline-block; border:1px solid #C8D8E8; background:#E9F0F7; color:#294B70;
        border-radius:999px; padding:.32rem .7rem; font-size:.76rem; font-weight:700; white-space:nowrap; }
      .kpi-card { position:relative; min-height:124px; height:100%; background:#fff; border:1px solid var(--line);
        border-radius:12px; padding:1rem 1.1rem .9rem; box-shadow:0 3px 12px rgba(15,41,72,.035); overflow:hidden; }
      .kpi-card::before { content:""; position:absolute; top:0; left:0; right:0; height:4px; background:var(--accent,#0B3D91); }
      .kpi-label { color:#6B7B90; font-size:.74rem; font-weight:700; letter-spacing:.05em; text-transform:uppercase; }
      .kpi-value { color:var(--ink); font-size:1.62rem; font-weight:780; letter-spacing:-.035em; line-height:1.25; margin:.45rem 0 .2rem; }
      .kpi-delta { color:#687A8F; font-size:.76rem; }
      .section-row { display:flex; justify-content:space-between; align-items:baseline; margin:.45rem 0 .15rem; }
      .section-title { color:var(--ink); font-size:1rem; font-weight:750; }
      .section-note { color:var(--muted); font-size:.75rem; }
      .insight-strip { padding:.85rem 1rem; background:#E8F3F4; border-left:4px solid var(--teal);
        border-radius:0 9px 9px 0; color:#164B53; font-size:.88rem; margin:.45rem 0 1rem; }
      .source-strip { padding:.7rem .9rem; background:#EAF0F6; border:1px solid #DCE6F0;
        border-radius:9px; color:#52657A; font-size:.76rem; margin-top:.6rem; }
      .data-badge { display:inline-block; padding:.2rem .52rem; border-radius:999px; background:#E6F4EA;
        color:#22623A; font-size:.69rem; font-weight:750; margin-right:.35rem; }
      div[data-testid="stPlotlyChart"] { background:#fff; border:1px solid var(--line); border-radius:12px;
        padding:.35rem .45rem .1rem; box-shadow:0 3px 12px rgba(15,41,72,.025); }
      div[data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:10px; overflow:hidden; }
      div[data-testid="stDownloadButton"] button { border-radius:8px; }
      hr { border-color:#DFE7F0; }
      @media (max-width: 768px) {
        .main .block-container { padding-top:1rem; }
        h1 { font-size:1.75rem !important; }
        .kpi-card { min-height:112px; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner="Loading NTPC datasets…")
def get_data():
    return load_all_datasets()


data = get_data()
fin = data["financials"]
gen = data["generation"]
renewable = data["renewable"]
ops = data["operational"]
fuel = data["fuel"]
plants = data["plants"]
plant_sample = data["plant_sample"]


PAGES = [
    "Executive overview",
    "Power generation",
    "Financial performance",
    "Energy transition",
    "Coal fleet",
    "Fuel & reliability",
    "Data explorer",
]

st.sidebar.markdown(
    '<div class="brand-lockup"><span class="brand-mark">⚡</span><span class="brand-name">NTPC<br>Grid Intelligence</span></div>'
    '<div class="brand-sub">Power, performance & transition</div>',
    unsafe_allow_html=True,
)
st.sidebar.markdown('<div class="sidebar-label">Workspace</div>', unsafe_allow_html=True)
page = st.sidebar.radio("Report sections", PAGES, label_visibility="collapsed")
st.sidebar.markdown('<div class="sidebar-label">Global filters</div>', unsafe_allow_html=True)

years = sorted(set(fin["fy_end_year"].dropna().astype(int)))
start_year, end_year = st.sidebar.slider(
    "Financial year range",
    min_value=min(years),
    max_value=max(years),
    value=(min(years), max(years)),
    step=1,
    format="FY%d",
)
all_regions = sorted(plants["region"].dropna().unique().tolist())
selected_regions = st.sidebar.multiselect("Coal fleet regions", all_regions, default=all_regions)
period_label = f"FY{start_year} — FY{end_year}"

st.sidebar.markdown("---")
st.sidebar.caption("11 fiscal years of financials · 6 years of generation and renewables · 39 coal stations")
st.sidebar.caption("Reported figures are separated from calculated and illustrative fields throughout the project.")


def in_period(frame):
    if frame.empty or "fy_end_year" not in frame:
        return frame.copy()
    return frame.loc[frame["fy_end_year"].between(start_year, end_year)].sort_values("fy_end_year").copy()


fin_f = in_period(fin)
gen_f = in_period(gen)
renewable_f = in_period(renewable)
ops_f = in_period(ops)
fuel_f = in_period(fuel)
plants_f = plants.loc[plants["region"].isin(selected_regions)].copy()
sample_f = in_period(plant_sample)
sample_f = sample_f.loc[sample_f["region"].isin(selected_regions)]


def heading(kicker, title, description):
    st.markdown(f'<div class="page-kicker">{html.escape(kicker)}</div>', unsafe_allow_html=True)
    left, right = st.columns([5, 1])
    with left:
        st.title(title)
        st.markdown(f'<div class="page-description">{html.escape(description)}</div>', unsafe_allow_html=True)
    with right:
        st.markdown(f'<div style="text-align:right;margin-top:1.1rem"><span class="period-pill">{period_label}</span></div>', unsafe_allow_html=True)
    st.write("")


def kpi(label, value, detail, accent="#0B3D91"):
    label = html.escape(str(label))
    value = html.escape(str(value))
    detail = html.escape(str(detail))
    st.markdown(
        f'<div class="kpi-card" style="--accent:{accent}">'
        f'<div class="kpi-label">{label}</div><div class="kpi-value">{value}</div>'
        f'<div class="kpi-delta">{detail}</div></div>',
        unsafe_allow_html=True,
    )


def metric_row(items):
    columns = st.columns(len(items), gap="medium")
    for column, item in zip(columns, items):
        with column:
            kpi(*item)


def yoy_detail(row, column, suffix="%"):
    if row is None or column not in row.index or pd.isna(row[column]):
        return "Prior-year comparison unavailable"
    return f"{row[column]:+.1f}{suffix} vs prior year"


def pp_detail(frame, row, column):
    if row is None:
        return "Prior-year comparison unavailable"
    prev = frame.loc[frame["fy_end_year"] == int(row["fy_end_year"]) - 1]
    if prev.empty or pd.isna(prev.iloc[-1][column]):
        return "Prior-year comparison unavailable"
    diff = row[column] - prev.iloc[-1][column]
    return f"{diff:+.2f} pp vs FY{int(row['fy_end_year']) - 1}"


def chart(fig, key):
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False, "responsive": True}, key=key)


def section_title(title, note=""):
    right = f'<span class="section-note">{html.escape(note)}</span>' if note else ""
    st.markdown(f'<div class="section-row"><span class="section-title">{html.escape(title)}</span>{right}</div>', unsafe_allow_html=True)


def source_note(text):
    st.markdown(f'<div class="source-strip">{html.escape(text)}</div>', unsafe_allow_html=True)


def year_value(row, column, divisor=1, digits=1, unit=""):
    if row is None or column not in row.index or pd.isna(row[column]):
        return "—"
    value = row[column] / divisor
    return f"{value:,.{digits}f}{unit}"


def latest_for(frame):
    return latest_row(frame)


if page == "Executive overview":
    heading("NTPC LIMITED  /  PORTFOLIO VIEW", "Powering India's next decade", "A group-level view of operating scale, earnings and the shift toward cleaner capacity.")
    latest_fin = latest_for(fin_f)
    latest_gen = latest_for(gen_f)
    latest_renewable = latest_for(renewable_f)
    metric_row([
        ("Installed capacity", format_gw(latest_gen.get("total_capacity_mw")) if latest_gen is not None else "—", yoy_detail(latest_gen, "capacity_yoy_pct"), "#0B3D91"),
        ("Gross generation", year_value(latest_gen, "total_gross_gen_bu", digits=1, unit=" BU") if latest_gen is not None else "—", yoy_detail(latest_gen, "generation_yoy_pct"), "#008080"),
        ("Consolidated revenue", format_crore(latest_fin.get("revenue_cr")) if latest_fin is not None else "—", yoy_detail(latest_fin, "revenue_yoy_pct"), "#D97706"),
        ("Renewable capacity share", f"{latest_gen['renewable_cap_share_pct']:.2f}%" if latest_gen is not None else "—", pp_detail(gen_f, latest_gen, "renewable_cap_share_pct"), "#15803D"),
    ])

    st.write("")
    left, right = st.columns([1.35, 1], gap="large")
    with left:
        section_title("Earnings growth", "Revenue and attributable profit · ₹ crore")
        chart(plot_financial_trend(fin_f), "overview-financials")
    with right:
        section_title("Installed portfolio", f"Latest available year · {latest_gen['financial_year'] if latest_gen is not None else '—'}")
        if latest_gen is not None:
            chart(plot_capacity_donut(latest_gen), "overview-capacity")
        else:
            st.info("Generation and capacity data are available from FY2021 onward. Widen the selected year range.")

    section_title("Power delivered", "Gross output alongside energy sent out · billion units")
    if not gen_f.empty:
        chart(plot_generation_trend(gen_f), "overview-generation")
    else:
        st.info("Generation data are available from FY2021 onward. Widen the selected year range.")

    if latest_gen is not None and latest_fin is not None:
        st.markdown(
            f'<div class="insight-strip"><b>{latest_gen["financial_year"]} read:</b> '
            f'{latest_gen["total_capacity_mw"]/1000:.1f} GW of group capacity supported '
            f'{latest_gen["total_gross_gen_bu"]:.1f} BU of gross output. Renewables account for '
            f'{latest_gen["renewable_cap_share_pct"]:.1f}% of capacity and '
            f'{latest_gen["renewable_gen_share_pct"]:.1f}% of generation.</div>',
            unsafe_allow_html=True,
        )
    source_note("Financials: NTPC consolidated filings. Capacity and generation: NTPC Sustainability Data Trends. Values reflect the latest year inside the selected range.")


elif page == "Power generation":
    heading("OPERATIONS  /  OUTPUT & UTILIZATION", "Power generation", "Track output, capacity mix and fleet utilization across the years available in the operating dataset.")
    row = latest_for(gen_f)
    ops_row = latest_for(ops_f)
    metric_row([
        ("Gross generation", year_value(row, "total_gross_gen_bu", digits=1, unit=" BU") if row is not None else "—", yoy_detail(row, "generation_yoy_pct"), "#0B3D91"),
        ("Net generation", year_value(row, "total_net_gen_bu", digits=1, unit=" BU") if row is not None else "—", "Energy sent out after auxiliary use", "#008080"),
        ("Auxiliary consumption", f"{row['aux_consumption_pct']:.2f}%" if row is not None else "—", "Gross-to-net generation gap", "#D97706"),
        ("Coal PLF", f"{ops_row['ntpc_coal_plf_pct']:.1f}%" if ops_row is not None and pd.notna(ops_row["ntpc_coal_plf_pct"]) else "—", "NTPC coal fleet · latest selected year", "#15803D"),
    ])
    st.write("")
    left, right = st.columns(2, gap="large")
    with left:
        section_title("Generation by source", "BU · coal, gas and renewables")
        if not gen_f.empty:
            chart(plot_generation_mix(gen_f), "generation-source")
        else:
            st.info("This series begins in FY2021.")
    with right:
        section_title("Installed capacity by source", "MW")
        if not gen_f.empty:
            chart(plot_capacity_mix(gen_f), "generation-capacity")
        else:
            st.info("This series begins in FY2021.")
    section_title("Gross output and energy sent out", "BU")
    if not gen_f.empty:
        chart(plot_generation_trend(gen_f), "generation-net-gross")
    section_title("Coal fleet load factor", "NTPC vs. all-India benchmark · percent")
    if not ops_f.empty:
        chart(plot_plf_benchmark(ops_f), "generation-plf")
    else:
        st.info("Operational data are not available for the selected range.")
    source_note("Generation metrics are reported group totals. PLF uses the reported NTPC and all-India coal fleet series; it is not station-level sample data.")


elif page == "Financial performance":
    heading("FINANCE  /  EARNINGS & CAPITAL", "Financial performance", "Follow revenue, attributable earnings, margins and leverage through the full annual-report series.")
    row = latest_for(fin_f)
    rev_cagr = None
    if len(fin_f) > 1 and fin_f.iloc[0]["revenue_cr"] > 0:
        n = len(fin_f) - 1
        rev_cagr = ((fin_f.iloc[-1]["revenue_cr"] / fin_f.iloc[0]["revenue_cr"]) ** (1 / n) - 1) * 100
    metric_row([
        ("Revenue", format_crore(row.get("revenue_cr")) if row is not None else "—", yoy_detail(row, "revenue_yoy_pct"), "#0B3D91"),
        ("Net profit · attributable", format_crore(row.get("net_profit_cr")) if row is not None else "—", yoy_detail(row, "net_profit_yoy_pct"), "#008080"),
        ("EBITDA margin", f"{row['ebitda_margin_pct']:.2f}%" if row is not None else "—", "Operating profit / revenue", "#D97706"),
        ("Debt to equity", f"{row['debt_to_equity']:.2f}×" if row is not None else "—", f"Revenue CAGR in range: {rev_cagr:.2f}%" if rev_cagr is not None else "Revenue CAGR needs two years", "#15803D"),
    ])
    st.write("")
    left, right = st.columns([1.25, 1], gap="large")
    with left:
        section_title("Scale and shareholder earnings", "₹ crore · dual axis")
        chart(plot_financial_trend(fin_f), "finance-trend")
    with right:
        section_title("Margins and returns", "Percent")
        chart(plot_margins(fin_f), "finance-margins")
    section_title("Leverage path", "Debt to equity · lower is less leveraged")
    chart(plot_debt_trend(fin_f), "finance-debt")
    section_title("Selected annual results", "Reported and calculated fields")
    shown = ["financial_year", "revenue_cr", "operating_profit_cr", "net_profit_cr", "ebitda_margin_pct", "net_profit_margin_pct", "roe_pct", "debt_to_equity", "dividend_per_share_inr", "data_type"]
    st.dataframe(fin_f[shown], use_container_width=True, hide_index=True)
    source_note("Revenue and net profit are consolidated annual-report values. Margin, return and leverage ratios are calculated from the project’s cleaned financial series.")


elif page == "Energy transition":
    heading("TRANSITION  /  RENEWABLE CAPACITY", "Energy transition", "See how NTPC’s renewable portfolio and generation mix are moving toward the 60 GW 2032 ambition.")
    row = latest_for(renewable_f)
    gen_row = latest_for(gen_f)
    target_gw = 60.0
    renewable_gw = row["renewable_capacity_mw"] / 1000 if row is not None else None
    target_pct = renewable_gw / target_gw * 100 if renewable_gw is not None else None
    metric_row([
        ("Renewable capacity", format_gw(row.get("renewable_capacity_mw")) if row is not None else "—", yoy_detail(row, "re_capacity_yoy_pct"), "#15803D"),
        ("Solar capacity", format_gw(row.get("solar_capacity_mw")) if row is not None else "—", pp_detail(renewable_f, row, "solar_share_of_re_cap_pct"), "#D97706"),
        ("Renewable generation", year_value(row, "renewable_gen_mu", divisor=1000, digits=2, unit=" BU") if row is not None else "—", yoy_detail(row, "re_generation_yoy_pct"), "#008080"),
        ("Progress to 60 GW", f"{target_pct:.1f}%" if target_pct is not None else "—", f"{max(target_gw - renewable_gw, 0):.1f} GW remaining" if renewable_gw is not None else "Target progress unavailable", "#0B3D91"),
    ])
    if target_pct is not None:
        st.write("")
        st.progress(min(target_pct / 100, 1.0), text=f"{renewable_gw:.2f} GW of 60 GW · FY{int(row['fy_end_year'])}")
    st.write("")
    left, right = st.columns(2, gap="large")
    with left:
        section_title("Capacity buildout", "MW by renewable technology")
        if not renewable_f.empty:
            chart(plot_renewable_capacity(renewable_f), "renewable-capacity")
        else:
            st.info("Renewable series begins in FY2021.")
    with right:
        section_title("Renewable electricity", "BU by technology")
        if not renewable_f.empty:
            chart(plot_renewable_breakdown(renewable_f), "renewable-output")
        else:
            st.info("Renewable series begins in FY2021.")
    if gen_row is not None:
        st.markdown(
            f'<div class="insight-strip">In {gen_row["financial_year"]}, renewables represented '
            f'{gen_row["renewable_cap_share_pct"]:.2f}% of installed capacity and '
            f'{gen_row["renewable_gen_share_pct"]:.2f}% of gross generation.</div>',
            unsafe_allow_html=True,
        )
    if not renewable_f.empty:
        cols = ["financial_year", "renewable_capacity_mw", "solar_capacity_mw", "wind_capacity_mw", "hydro_capacity_mw", "renewable_gen_mu", "solar_gen_mu", "wind_gen_mu", "hydro_gen_mu", "renewable_cap_share_pct", "renewable_gen_share_pct", "data_type"]
        st.dataframe(renewable_f[cols], use_container_width=True, hide_index=True)
    source_note("The 60 GW by 2032 figure is presented as a project target reference. Renewable capacity and generation use the cleaned NTPC sustainability series.")


elif page == "Coal fleet":
    heading("ASSETS  /  OFFICIAL STATION ROSTER", "Coal fleet", "Explore the NTPC coal station registry by region and compare commissioned capacity.")
    total_capacity = plants_f["commissioned_capacity_mw"].sum() if not plants_f.empty else 0
    largest = plants_f.sort_values("commissioned_capacity_mw", ascending=False).iloc[0] if not plants_f.empty else None
    metric_row([
        ("Stations in view", f"{len(plants_f)}", "Official station registry", "#0B3D91"),
        ("Commissioned capacity", f"{total_capacity:,.0f} MW", f"{total_capacity/1000:.2f} GW across selected regions", "#008080"),
        ("Regions in view", f"{plants_f['region'].nunique() if not plants_f.empty else 0}", "Use the region filter to narrow the roster", "#D97706"),
        ("Largest station", largest["station_name"] if largest is not None else "—", f"{largest['commissioned_capacity_mw']:,.0f} MW · {largest['state']}" if largest is not None else "No stations selected", "#15803D"),
    ])
    st.write("")
    left, right = st.columns([1.35, 1], gap="large")
    with left:
        section_title("Largest coal stations", "Commissioned capacity · MW")
        if not plants_f.empty:
            chart(plot_plant_capacity(plants_f), "coal-capacity")
        else:
            st.info("Select at least one region to display the roster.")
    with right:
        section_title("Official station register", f"{len(plants_f)} records")
        if not plants_f.empty:
            st.dataframe(plants_f[["station_name", "state", "region", "entity", "ownership_type", "commissioned_capacity_mw"]].sort_values("commissioned_capacity_mw", ascending=False), use_container_width=True, hide_index=True, height=440)

    st.markdown("---")
    section_title("Illustrative station-level PLF", "Demonstration data · not official plant performance")
    st.warning("Station names and capacities follow the official roster. Annual station PLF and generation values in this panel are illustrative samples calibrated to fleet results; use the official fleet benchmark above for reported performance.")
    if not sample_f.empty:
        sample_years = sorted(sample_f["financial_year"].unique().tolist())
        sample_year = st.selectbox("Sample year", sample_years, index=len(sample_years) - 1, key="sample-year")
        sample_year_df = sample_f.loc[sample_f["financial_year"] == sample_year]
        chart(plot_sample_plf(sample_year_df), "coal-sample-plf")
        st.dataframe(sample_year_df[["station_name", "region", "commissioned_capacity_mw", "plf_pct", "paf_pct", "data_type"]].sort_values("plf_pct", ascending=False), use_container_width=True, hide_index=True)
    else:
        st.info("The illustrative plant sample is outside the selected years or regions.")
    source_note("Station name, state, region, ownership and commissioned capacity come from the official coal station roster. Filter selection affects this page only.")


elif page == "Fuel & reliability":
    heading("OPERATIONS  /  FUEL & RELIABILITY", "Fuel security & reliability", "Pair coal sourcing trends with fleet availability and the reported coal PLF benchmark.")
    fuel_row = latest_for(fuel_f)
    ops_row = latest_for(ops_f)
    metric_row([
        ("Captive mine output", f"{fuel_row['captive_mine_production_mmt']:.1f} MMT" if fuel_row is not None else "—", f"{fuel_row['financial_year']} · {yoy_detail(fuel_row, 'captive_prod_yoy_pct')}" if fuel_row is not None else "Available FY2020–FY2025", "#0B3D91"),
        ("Imported coal", f"{fuel_row['imported_coal_mmt']:.1f} MMT" if fuel_row is not None else "—", f"{fuel_row['financial_year']} · {fuel_row['imported_share_pct']:.2f}% of receipts" if fuel_row is not None else "Available FY2020–FY2025", "#D97706"),
        ("Coal plant availability", f"{ops_row['coal_paf_pct']:.2f}%" if ops_row is not None and pd.notna(ops_row["coal_paf_pct"]) else "—", "Reported PAF · latest selected year", "#008080"),
        ("PLF outperformance", f"+{ops_row['plf_spread_vs_india_pct']:.2f} pp" if ops_row is not None and pd.notna(ops_row["plf_spread_vs_india_pct"]) else "—", "NTPC vs all-India coal fleet", "#15803D"),
    ])
    st.write("")
    left, right = st.columns(2, gap="large")
    with left:
        section_title("Coal receipts by source", "MMT")
        if not fuel_f.empty:
            chart(plot_fuel_mix(fuel_f), "fuel-receipts")
        else:
            st.info("Fuel sourcing data are available from FY2020 to FY2025.")
    with right:
        section_title("Captive output and import reliance", "MMT and share of receipts")
        if not fuel_f.empty:
            chart(plot_fuel_security(fuel_f), "fuel-security")
        else:
            st.info("Fuel sourcing data are available from FY2020 to FY2025.")
    section_title("Coal fleet operating benchmark", "PLF · percent")
    if not ops_f.empty:
        chart(plot_plf_benchmark(ops_f), "fuel-plf")
        latest_receivables = ops_f.dropna(subset=["trade_receivables_days"])
        if not latest_receivables.empty:
            rr = latest_receivables.iloc[-1]
            st.caption(f"Working capital context: reported trade receivables were {rr['trade_receivables_days']:.0f} days in {rr['financial_year']}. FY2026 is not populated in this series.")
    source_note("Coal receipt and captive mine data end in FY2025 in the supplied processed dataset. Fleet PLF, availability and working-capital measures are shown only where populated.")


else:
    heading("DATA  /  TRANSPARENCY & DOWNLOADS", "Data explorer", "Download filtered project datasets and inspect the scope and provenance of each table.")
    st.markdown(
        '<div class="insight-strip"><span class="data-badge">ACTUAL REPORTED</span> Published NTPC or regulator figures. '
        '<span class="data-badge">CALCULATED</span> Derived ratios and trend measures. '
        '<span class="data-badge">ILLUSTRATIVE</span> Synthetic station-level demonstration values.</div>',
        unsafe_allow_html=True,
    )
    datasets = [
        ("Financials", fin_f, "ntpc_financials_filtered.csv", "NTPC consolidated annual reports and results filings."),
        ("Capacity & generation", gen_f, "ntpc_generation_filtered.csv", "NTPC Sustainability Data Trends."),
        ("Renewables", renewable_f, "ntpc_renewable_filtered.csv", "NTPC Sustainability Data Trends; shares and utilization ratios are calculated."),
        ("Operational KPIs", ops_f, "ntpc_operational_filtered.csv", "NTPC annual reports and published fleet benchmarks."),
        ("Fuel sourcing", fuel_f, "ntpc_fuel_filtered.csv", "Public NTPC disclosures; available years end in FY2025."),
        ("Coal station roster", plants_f, "ntpc_coal_stations_filtered.csv", "Official NTPC coal station registry; selected regional filter applied."),
        ("Illustrative plant sample", sample_f, "ntpc_plant_sample_filtered.csv", "Synthetic plant-level values calibrated to fleet results; not official station reporting."),
    ]
    for title, frame, filename, provenance in datasets:
        start = f"FY{int(frame['fy_end_year'].min())}–FY{int(frame['fy_end_year'].max())}" if not frame.empty and "fy_end_year" in frame else "Static roster"
        with st.expander(f"{title}  ·  {len(frame):,} rows  ·  {start}", expanded=False):
            st.caption(provenance)
            st.dataframe(frame.head(100), use_container_width=True, hide_index=True)
            st.download_button(f"Download {title} CSV", frame.to_csv(index=False).encode("utf-8"), filename, "text/csv", key=f"download-{filename}")
    st.markdown("---")
    st.caption("All files are sourced from the cleaned tables under `data/processed/`. See `docs/DATA_DICTIONARY.md` and `docs/PROJECT_ARCHITECTURE.md` for field definitions and pipeline details.")


st.markdown("---")
st.caption("NTPC Grid Intelligence · Portfolio analytics project · Fiscal years end 31 March · Values in crore rupees, billion units, megawatts or million tonnes as labeled.")
