"""
NTPC Power Generation & Business Performance Analytics
Interactive 5-Page Streamlit Dashboard
Run locally: streamlit run dashboard/app.py
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_all_datasets, compute_cagr, format_crore
from charts import (
    plot_financial_trend, plot_capacity_mix, plot_generation_trend,
    plot_renewable_breakdown, plot_plf_benchmark, plot_margins, plot_plant_capacity
)

st.set_page_config(
    page_title="NTPC Power Generation & Business Analytics",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom NTPC Corporate Styling
st.markdown("""
<style>
    .main-banner {
        background: linear-gradient(90deg, #0B3D91 0%, #1E40AF 100%);
        padding: 1.2rem 1.6rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 1.2rem;
    }
    .main-banner h1 { margin: 0; font-size: 1.75rem; color: white; }
    .main-banner p { margin: 0.3rem 0 0 0; font-size: 0.95rem; color: #DBEAFE; }
    div[data-testid="metric-container"] {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-top: 4px solid #0B3D91;
        padding: 0.8rem 1rem;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def get_data():
    return load_all_datasets()


data = get_data()
fin = data["financials"]
gen = data["generation"]
re_df = data["renewable"]
ops = data["operational"]
fuel = data["fuel"]
plants = data["plants"]
plant_sample = data["plant_sample"]

# Sidebar Navigation & Filters
st.sidebar.title("⚡ NTPC Analytics")
st.sidebar.caption("India's Largest Integrated Power Utility")

page = st.sidebar.radio(
    "Navigate Dashboard",
    [
        "1. Executive Overview",
        "2. Power Generation Analytics",
        "3. Financial Performance",
        "4. Renewable Energy Analytics",
        "5. Plant Performance",
    ],
)

st.sidebar.divider()
fy_options = fin["financial_year"].tolist()
fy_range = st.sidebar.select_slider(
    "Financial Year Range (Financials)",
    options=fy_options,
    value=(fy_options[0], fy_options[-1]),
)
start_yr = int(fy_range[0].replace("FY", ""))
end_yr = int(fy_range[1].replace("FY", ""))
fin_f = fin[(fin["fy_end_year"] >= start_yr) & (fin["fy_end_year"] <= end_yr)]
gen_f = gen[(gen["fy_end_year"] >= max(start_yr, 2021)) & (gen["fy_end_year"] <= end_yr)]
re_f = re_df[(re_df["fy_end_year"] >= max(start_yr, 2021)) & (re_df["fy_end_year"] <= end_yr)]

region_filter = st.sidebar.multiselect(
    "Filter Regions (Coal Fleet)",
    options=sorted(plants["region"].unique().tolist()),
    default=sorted(plants["region"].unique().tolist()),
)
plants_f = plants[plants["region"].isin(region_filter)]

st.sidebar.divider()
st.sidebar.info(
    "Data Integrity: Financial, Capacity, Generation, Fuel, and Coal Station Roster "
    "are 100% publicly reported NTPC data (FY16–FY26). Plant-level multi-year PLF is "
    "clearly labeled as an Illustrative Sample."
)

# Header Banner
st.markdown("""
<div class="main-banner">
    <h1>NTPC Limited — Power Generation & Business Performance Analytics</h1>
    <p>End-to-End Business Intelligence Portfolio Dashboard | Data Horizon: FY2016–FY2026</p>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# PAGE 1: EXECUTIVE OVERVIEW
# ==============================================================================
if page == "1. Executive Overview":
    latest_fin = fin.iloc[-1]
    latest_gen = gen.iloc[-1]
    prev_gen = gen.iloc[-2]

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Installed Capacity (FY26)", f"{latest_gen['total_capacity_mw']/1000:.2f} GW", f"+{latest_gen['capacity_yoy_pct']:.1f}% YoY")
    c2.metric("Gross Generation (FY26)", f"{latest_gen['total_gross_gen_bu']:.1f} BU", f"{latest_gen['generation_yoy_pct']:.1f}% YoY")
    c3.metric("Consolidated Revenue", format_crore(latest_fin["revenue_cr"]), f"{latest_fin['revenue_yoy_pct']:.1f}% YoY")
    c4.metric("Net Profit (Attributable)", format_crore(latest_fin["net_profit_cr"]), f"+{latest_fin['net_profit_yoy_pct']:.1f}% YoY")
    c5.metric("Renewable Cap Share", f"{latest_gen['renewable_cap_share_pct']:.2f}%", f"+{latest_gen['renewable_cap_share_pct'] - prev_gen['renewable_cap_share_pct']:.2f} pp")

    col_left, col_right = st.columns([1.3, 1.0])
    with col_left:
        st.plotly_chart(plot_financial_trend(fin_f), use_container_width=True)
    with col_right:
        mix_latest = pd.DataFrame({
            "Source": ["Coal", "Gas", "Solar", "Hydro", "Wind"],
            "MW": [
                latest_gen["coal_capacity_mw"], latest_gen["gas_capacity_mw"],
                latest_gen["solar_capacity_mw"], latest_gen["hydro_capacity_mw"] + latest_gen["small_hydro_capacity_mw"],
                latest_gen["wind_capacity_mw"]
            ]
        })
        fig_donut = px.pie(
            mix_latest, values="MW", names="Source", hole=0.5,
            title="FY2026 Installed Capacity Mix (87.8 GW)",
            color_discrete_sequence=["#0B3D91", "#64748B", "#D97706", "#0284C7", "#15803D"]
        )
        fig_donut.update_layout(height=420)
        st.plotly_chart(fig_donut, use_container_width=True)

    st.plotly_chart(plot_generation_trend(gen_f), use_container_width=True)

    st.subheader("Download Executive Summary Dataset")
    st.download_button(
        "Download Cleaned Financials CSV",
        fin_f.to_csv(index=False).encode("utf-8"),
        file_name="ntpc_financials_filtered.csv",
        mime="text/csv",
    )

# ==============================================================================
# PAGE 2: POWER GENERATION ANALYTICS
# ==============================================================================
elif page == "2. Power Generation Analytics":
    st.subheader("Group Power Generation & Capacity Utilization (FY2021–FY2026)")
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Peak Gross Generation", "438.7 BU", "Achieved in FY2025")
    k2.metric("FY26 Coal Generation", f"{gen.iloc[-1]['coal_gen_mu']/1000:.1f} BU", "91.2% of Total")
    k3.metric("FY26 Renewable Gen", f"{gen.iloc[-1]['renewable_gen_mu']/1000:.2f} BU", "+52.0% YoY")
    k4.metric("FY26 Aux Consumption", f"{gen.iloc[-1]['aux_consumption_pct']:.2f}%", "Net: 402.6 BU")

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(plot_capacity_mix(gen_f), use_container_width=True)
    with col2:
        st.plotly_chart(plot_plf_benchmark(ops), use_container_width=True)

    st.dataframe(
        gen_f[["financial_year", "total_capacity_mw", "total_gross_gen_bu", "total_net_gen_bu",
               "thermal_gen_share_pct", "renewable_gen_share_pct", "aux_consumption_pct"]],
        use_container_width=True, hide_index=True
    )

# ==============================================================================
# PAGE 3: FINANCIAL PERFORMANCE
# ==============================================================================
elif page == "3. Financial Performance":
    st.subheader("Consolidated Financial Performance & Capital Structure")
    rev_cagr = compute_cagr(fin["revenue_cr"].iloc[0], fin["revenue_cr"].iloc[-1], len(fin) - 1)
    pat_cagr = compute_cagr(fin["net_profit_cr"].iloc[0], fin["net_profit_cr"].iloc[-1], len(fin) - 1)

    f1, f2, f3, f4 = st.columns(4)
    f1.metric("10-Year Revenue CAGR", f"{rev_cagr:.2f}%", "FY2016–FY2026")
    f2.metric("10-Year Net Profit CAGR", f"{pat_cagr:.2f}%", "FY2016–FY2026")
    f3.metric("FY26 EBITDA Margin", f"{fin.iloc[-1]['ebitda_margin_pct']:.2f}%", "+487 bps vs FY16")
    f4.metric("FY26 Debt-to-Equity", f"{fin.iloc[-1]['debt_to_equity']:.2f}x", "Down from 1.69x (FY20)")

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_financial_trend(fin_f), use_container_width=True)
    with c2:
        st.plotly_chart(plot_margins(fin_f), use_container_width=True)

    st.dataframe(
        fin_f[["financial_year", "revenue_cr", "operating_expenses_cr", "operating_profit_cr",
               "net_profit_cr", "ebitda_margin_pct", "net_profit_margin_pct", "debt_to_equity", "dividend_per_share_inr"]],
        use_container_width=True, hide_index=True
    )

# ==============================================================================
# PAGE 4: RENEWABLE ENERGY ANALYTICS
# ==============================================================================
elif page == "4. Renewable Energy Analytics":
    st.subheader("Energy Transition: Scaling Toward 60 GW Renewables by 2032")
    latest_re = re_df.iloc[-1]
    r1, r2, r3, r4 = st.columns(4)
    r1.metric("FY26 Renewable Capacity", f"{latest_re['renewable_capacity_mw']/1000:.2f} GW", f"+{latest_re['re_capacity_yoy_pct']:.1f}% YoY")
    r2.metric("FY26 Solar Capacity", f"{latest_re['solar_capacity_mw']/1000:.2f} GW", "9.2x since FY21")
    r3.metric("FY26 RE Generation", f"{latest_re['renewable_gen_mu']/1000:.2f} BU", f"+{latest_re['re_generation_yoy_pct']:.1f}% YoY")
    r4.metric("60 GW Target Progress", f"{latest_re['renewable_capacity_mw']/60000*100:.1f}%", "43.9 GW Remaining")

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_renewable_breakdown(re_f), use_container_width=True)
    with c2:
        fig_solar = px.line(
            re_f, x="financial_year", y=["solar_capacity_mw", "hydro_capacity_mw", "wind_capacity_mw"],
            markers=True, title="Renewable Capacity Trajectory by Technology (MW)",
            template="plotly_white", height=400
        )
        st.plotly_chart(fig_solar, use_container_width=True)

    st.dataframe(re_f, use_container_width=True, hide_index=True)

# ==============================================================================
# PAGE 5: PLANT PERFORMANCE
# ==============================================================================
elif page == "5. Plant Performance":
    st.subheader("Official Coal Power Station Fleet & Illustrative Plant Performance")
    p1, p2, p3 = st.columns(3)
    p1.metric("Filtered Coal Stations", f"{len(plants_f)}", "Official NTPC Roster")
    p2.metric("Commissioned Coal Capacity", f"{plants_f['commissioned_capacity_mw'].sum():,.0f} MW", "Selected Regions")
    p3.metric("Largest Station", "Vindhyachal (4,760 MW)", "Madhya Pradesh")

    st.plotly_chart(plot_plant_capacity(plants_f), use_container_width=True)

    st.warning(
        "Illustrative Sample Section: The multi-year plant-by-plant PLF breakdown below uses "
        "official NTPC station names and capacities paired with simulated annual PLF values "
        "calibrated to NTPC's actual fleet PLF for dashboard demonstration."
    )
    yr_sel = st.selectbox("Select Financial Year (Illustrative Plant PLF)", sorted(plant_sample["financial_year"].unique(), reverse=True))
    ps_yr = plant_sample[(plant_sample["financial_year"] == yr_sel) & (plant_sample["region"].isin(region_filter))]
    fig_ps = px.bar(
        ps_yr.sort_values("plf_pct", ascending=True),
        x="plf_pct", y="station_name", color="station_tier", orientation="h",
        title=f"Illustrative Plant Load Factor (%) — {yr_sel}",
        template="plotly_white", height=450
    )
    st.plotly_chart(fig_ps, use_container_width=True)
    st.dataframe(ps_yr, use_container_width=True, hide_index=True)
