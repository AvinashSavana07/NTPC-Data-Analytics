"""
NTPC Power Generation & Business Performance Analytics
Interactive 5-Page Streamlit Dashboard — Unified Fortune 500 Corporate Design
Run locally: streamlit run dashboard/app.py
"""
import base64
import pathlib
import pandas as pd
import streamlit as st
from utils import load_all_datasets, compute_cagr, format_crore
from charts import (
    NAVY, TEAL, AMBER, GREEN,
    plot_financial_trend, plot_capacity_donut, plot_capacity_mix,
    plot_generation_trend, plot_gross_vs_net_area, plot_plf_benchmark,
    plot_margins, plot_revenue_yoy, plot_re_gauge, plot_renewable_breakdown,
    plot_re_capacity_trajectory, plot_re_cuf_trend,
    plot_plant_capacity, plot_region_donut, plot_plant_plf_bar,
)

st.set_page_config(
    page_title="NTPC Limited — Power Generation & Business Analytics",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO_PATH = ROOT / "powerbi" / "assets" / "ntpc_logo.png"

PAGES = [
    "Executive Overview",
    "Power Generation",
    "Financial Performance",
    "Renewable Energy",
    "Plant Performance",
]


def load_logo_data_uri() -> str:
    """Return base64 data URI for the crisp NTPC badge logo, or inline SVG fallback."""
    if LOGO_PATH.exists():
        b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
        return f"data:image/png;base64,{b64}"
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="110" viewBox="0 0 320 110">'
        '<rect x="2" y="2" width="316" height="106" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>'
        '<rect x="16" y="18" width="84" height="74" rx="14" fill="#0B3D91"/>'
        '<text x="58" y="65" text-anchor="middle" font-family="Segoe UI,Arial" font-weight="800" font-size="38" fill="#FFFFFF">N</text>'
        '<text x="120" y="50" font-family="Nirmala UI,Segoe UI" font-weight="700" font-size="28" fill="#0B3D91">एनटीपीसी</text>'
        '<rect x="120" y="58" width="176" height="3" rx="1.5" fill="#0D9488"/>'
        '<text x="118" y="90" font-family="Segoe UI,Arial" font-weight="800" font-size="30" fill="#0B2545">NTPC</text>'
        '<text x="206" y="88" font-family="Segoe UI,Arial" font-weight="700" font-size="13" fill="#475569">LIMITED</text>'
        '</svg>'
    )
    return f"data:image/svg+xml;base64,{base64.b64encode(svg.encode('utf-8')).decode('ascii')}"


# ------------------------------------------------------------------------------
# Unified Fortune 500 Corporate CSS
# ------------------------------------------------------------------------------
st.markdown(
    """
<style>
    /* Global Typography & Cool Light-Gray Canvas */
    html, body, [class*="css"] {
        font-family: "Segoe UI", "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
    }
    [data-testid="stAppViewContainer"], .stApp {
        background-color: #F4F6FA;
    }
    [data-testid="stHeader"] {
        background: rgba(244, 246, 250, 0.85);
        backdrop-filter: blur(6px);
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 1.8rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 100%;
    }

    /* Midnight Navy Sidebar (#0B2545) */
    section[data-testid="stSidebar"] {
        background-color: #0B2545 !important;
        border-right: 1px solid #16325C;
        min-width: 248px;
        max-width: 248px;
    }
    section[data-testid="stSidebar"] > div:first-child {
        padding-top: 1.25rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    .ntpc-brand-wrap {
        text-align: center;
        margin-bottom: 0.9rem;
    }
    .ntpc-logo-img {
        width: 100%;
        max-width: 184px;
        border-radius: 9px;
        filter: drop-shadow(0 6px 14px rgba(0, 0, 0, 0.28));
        display: block;
        margin: 0 auto 0.60rem auto;
    }
    .ntpc-maharatna {
        color: #5EEAD4;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin: 0;
    }
    .ntpc-sidebar-divider {
        height: 1px;
        background: linear-gradient(90deg, rgba(94,234,212,0.05), rgba(94,234,212,0.35), rgba(94,234,212,0.05));
        margin: 0.9rem 0;
    }
    .ntpc-nav-label {
        color: #94A3B8;
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        margin: 0.2rem 0 0.45rem 0.25rem;
    }

    /* Custom Sidebar Navigation Radio -> Pill Buttons with #0D9488 Active Highlight */
    section[data-testid="stSidebar"] div[data-testid="stRadio"] > label {
        display: none;
    }
    section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] {
        gap: 0.35rem;
    }
    section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] label {
        background: transparent;
        border-radius: 8px;
        padding: 0.6rem 0.85rem;
        margin: 0;
        border: 1px solid transparent;
        transition: all 0.15s ease;
        cursor: pointer;
    }
    section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] label:hover {
        background-color: #163A63;
    }
    section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] label p {
        color: #CBD5E1 !important;
        font-size: 0.88rem !important;
        font-weight: 600 !important;
    }
    /* Hide default radio circle */
    section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] label > div:first-child {
        display: none !important;
    }
    /* Active page pill highlight */
    section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
        background-color: #0D9488 !important;
        box-shadow: 0 3px 10px rgba(13, 148, 136, 0.35);
    }
    section[data-testid="stSidebar"] div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }

    /* Sidebar Provenance Note */
    .ntpc-side-note {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.10);
        border-left: 3px solid #2DD4BF;
        border-radius: 8px;
        padding: 0.65rem 0.75rem;
        font-size: 0.72rem;
        line-height: 1.45;
        color: #CBD5E1;
        margin-top: 0.75rem;
    }
    .ntpc-side-note b {
        color: #FFFFFF;
    }

    /* Clean Top Header directly on #F4F6FA canvas */
    .ntpc-page-title {
        color: #0B2545;
        font-size: 1.85rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        line-height: 1.15;
        margin: 0;
    }
    .ntpc-page-subtitle {
        color: #64748B;
        font-size: 0.90rem;
        font-weight: 400;
        margin: 0.30rem 0 0 0;
    }
    .ntpc-badge {
        display: inline-block;
        font-size: 0.70rem;
        font-weight: 700;
        letter-spacing: 0.03em;
        padding: 0.22rem 0.65rem;
        border-radius: 999px;
        margin-top: 0.45rem;
    }
    .ntpc-badge-actual {
        background: #DBEAFE;
        color: #1E40AF;
        border: 1px solid #BFDBFE;
    }
    .ntpc-badge-sample {
        background: #FEF3C7;
        color: #92400E;
        border: 1px solid #FDE68A;
    }

    /* Top-Right Sleek White Rounded Slicer Pill */
    div[data-testid="stSelectbox"] > div > div,
    div[data-testid="stMultiSelect"] > div > div {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06) !important;
        color: #0B2545 !important;
    }
    div[data-testid="stSelectbox"] label p,
    div[data-testid="stMultiSelect"] label p {
        color: #475569 !important;
        font-size: 0.70rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.06em !important;
        text-transform: uppercase !important;
    }

    /* Elevated White KPI Cards with 4px Colored Top Accent Bar & Soft Delta Pill */
    .ntpc-kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1rem 1.15rem 0.95rem 1.15rem;
        box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
        height: 100%;
    }
    .ntpc-kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 22px rgba(15, 23, 42, 0.09);
    }
    .ntpc-kpi-label {
        color: #64748B;
        font-size: 0.70rem;
        font-weight: 700;
        letter-spacing: 0.07em;
        text-transform: uppercase;
        margin: 0 0 0.45rem 0;
    }
    .ntpc-kpi-value {
        color: #0B2545;
        font-size: 1.62rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        line-height: 1.15;
        margin: 0 0 0.50rem 0;
    }
    .ntpc-delta-pill {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
        line-height: 1.25;
    }
    .pill-green { background: #DCFCE7; color: #166534; }
    .pill-blue  { background: #DBEAFE; color: #1E40AF; }
    .pill-amber { background: #FEF3C7; color: #92400E; }
    .pill-red   { background: #FEE2E2; color: #991B1B; }

    /* Elevated White Chart / Table Containers (st.container(border=True)) */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06) !important;
        padding: 0.9rem 1rem 0.65rem 1rem !important;
    }

    /* Footer */
    .ntpc-footer {
        color: #64748B;
        font-size: 0.74rem;
        text-align: center;
        border-top: 1px solid #E2E8F0;
        padding-top: 0.85rem;
        margin-top: 1.4rem;
    }

    /* Download Button Styling */
    div[data-testid="stDownloadButton"] button {
        background: #0B3D91;
        color: #FFFFFF;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.45rem 1rem;
    }
    div[data-testid="stDownloadButton"] button:hover {
        background: #0D9488;
        color: #FFFFFF;
    }

    /* Subtle spacing between sections */
    .ntpc-spacer { height: 1rem; }
</style>
""",
    unsafe_allow_html=True,
)


def render_kpi_card(label: str, value: str, delta: str, accent: str, pill: str = "blue"):
    st.markdown(
        f"""
        <div class="ntpc-kpi-card" style="border-top: 4px solid {accent};">
            <div class="ntpc-kpi-label">{label}</div>
            <div class="ntpc-kpi-value">{value}</div>
            <span class="ntpc-delta-pill pill-{pill}">{delta}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, subtitle: str, badge: str, badge_kind: str = "actual", slicer_fn=None):
    left, right = st.columns([3.2, 1.0], vertical_alignment="center")
    with left:
        st.markdown(
            f"""
            <h1 class="ntpc-page-title">{title}</h1>
            <p class="ntpc-page-subtitle">{subtitle}</p>
            <span class="ntpc-badge ntpc-badge-{badge_kind}">{badge}</span>
            """,
            unsafe_allow_html=True,
        )
    slicer_val = None
    with right:
        if slicer_fn is not None:
            slicer_val = slicer_fn()
    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)
    return slicer_val


@st.cache_data
def get_data():
    return load_all_datasets()


data = get_data()
fin = data["financials"]
gen = data["generation"]
re_df = data["renewable"]
ops = data["operational"]
plants = data["plants"]
plant_sample = data["plant_sample"]

# ------------------------------------------------------------------------------
# Left Midnight Navy Sidebar (#0B2545)
# ------------------------------------------------------------------------------
logo_uri = load_logo_data_uri()
st.sidebar.markdown(
    f"""
    <div class="ntpc-brand-wrap">
        <img src="{logo_uri}" class="ntpc-logo-img" alt="NTPC Limited Logo"/>
        <p class="ntpc-maharatna">A Maharatna Company</p>
    </div>
    <div class="ntpc-sidebar-divider"></div>
    <div class="ntpc-nav-label">Navigation</div>
    """,
    unsafe_allow_html=True,
)

page = st.sidebar.radio("Navigate", PAGES, index=0, label_visibility="collapsed")

st.sidebar.markdown(
    """
    <div class="ntpc-sidebar-divider"></div>
    <div class="ntpc-side-note">
        <b>Data Integrity</b><br/>
        Financials, Capacity, Generation, Fuel &amp; 39 Coal Stations are <b>Actual Reported</b> NTPC disclosures (FY16–FY26). Station-level PLF/PAF is explicitly tagged as <b>Illustrative Sample</b>.
    </div>
    """,
    unsafe_allow_html=True,
)

# Shared FY Dropdown options (used by sleek top-right slicer pill on Pages 1–4)
fy_choices = ["All Years"] + sorted(fin["financial_year"].tolist(), reverse=True)
gen_fy_choices = ["All Years"] + sorted(gen["financial_year"].tolist(), reverse=True)
region_choices = ["All Regions"] + sorted(plants["region"].unique().tolist())


def _fy_pill(choices=fy_choices, key="fy_pill"):
    return st.selectbox("Financial Year", choices, index=0, key=key)


def _reg_pill(key="reg_pill"):
    return st.selectbox("Region Filter", region_choices, index=0, key=key)


# ==============================================================================
# PAGE 1: EXECUTIVE OVERVIEW
# ==============================================================================
if page == "Executive Overview":
    fy_sel = render_page_header(
        "Executive Overview",
        "India's Largest Integrated Power Utility  •  Consolidated Performance (FY2016–FY2026)",
        "ACTUAL REPORTED (FY16–FY26)  •  CALCULATED KPIS",
        "actual",
        lambda: _fy_pill(fy_choices, "p1_fy"),
    )

    fin_sel = fin if fy_sel == "All Years" else fin[fin["financial_year"] == fy_sel]
    gen_sel = gen if fy_sel == "All Years" else gen[gen["financial_year"] == fy_sel]
    latest_fin = fin_sel.iloc[-1] if len(fin_sel) else fin.iloc[-1]
    latest_gen = gen_sel.iloc[-1] if len(gen_sel) else gen.iloc[-1]
    gen_idx = int(gen[gen["financial_year"] == latest_gen["financial_year"]].index[0])
    prev_gen = gen.iloc[max(0, gen_idx - 1)]

    rev_yoy = latest_fin["revenue_yoy_pct"]
    pat_yoy = latest_fin["net_profit_yoy_pct"]
    cap_yoy = latest_gen["capacity_yoy_pct"]
    gen_yoy = latest_gen["generation_yoy_pct"]
    re_pp = latest_gen["renewable_cap_share_pct"] - prev_gen["renewable_cap_share_pct"]

    c1, c2, c3, c4, c5 = st.columns(5, gap="medium")
    with c1:
        delta_txt = f"▲ +{cap_yoy:.1f}% YoY ({latest_gen['financial_year']})" if pd.notna(cap_yoy) else latest_gen["financial_year"]
        render_kpi_card("Installed Capacity", f"{latest_gen['total_capacity_mw']/1000:.2f} GW", delta_txt, NAVY, "green" if pd.notna(cap_yoy) and cap_yoy >= 0 else "blue")
    with c2:
        delta_txt = f"{gen_yoy:+.1f}% YoY ({latest_gen['financial_year']})" if pd.notna(gen_yoy) else latest_gen["financial_year"]
        render_kpi_card("Gross Generation", f"{latest_gen['total_gross_gen_bu']:.1f} BU", delta_txt, TEAL, "green" if pd.notna(gen_yoy) and gen_yoy >= 0 else "amber")
    with c3:
        delta_txt = f"{rev_yoy:+.1f}% YoY ({latest_fin['financial_year']})" if pd.notna(rev_yoy) else latest_fin["financial_year"]
        render_kpi_card("Consolidated Revenue", format_crore(latest_fin["revenue_cr"]), delta_txt, NAVY, "green" if pd.notna(rev_yoy) and rev_yoy >= 0 else "amber")
    with c4:
        delta_txt = f"{pat_yoy:+.1f}% YoY ({latest_fin['financial_year']})" if pd.notna(pat_yoy) else latest_fin["financial_year"]
        render_kpi_card("Net Profit (Attrib.)", format_crore(latest_fin["net_profit_cr"]), delta_txt, GREEN, "green" if pd.notna(pat_yoy) and pat_yoy >= 0 else "red")
    with c5:
        delta_txt = f"+{re_pp:.2f} pp vs prev yr" if gen_idx > 0 else "Baseline FY2021"
        render_kpi_card("RE Capacity Share", f"{latest_gen['renewable_cap_share_pct']:.2f}%", delta_txt, AMBER, "blue")

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)

    col_l, col_m, col_r = st.columns([1.25, 0.95, 1.0], gap="medium")
    with col_l:
        with st.container(border=True):
            st.plotly_chart(plot_financial_trend(fin), width="stretch")
    with col_m:
        with st.container(border=True):
            st.plotly_chart(plot_generation_trend(gen), width="stretch")
    with col_r:
        with st.container(border=True):
            st.plotly_chart(plot_capacity_donut(latest_gen), width="stretch")

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)
    with st.container(border=True):
        d1, d2 = st.columns([3.5, 1.0], vertical_alignment="center")
        d1.markdown(
            "<span style='color:#0B2545;font-weight:700;'>Export Executive Dataset</span><br/>"
            "<span style='color:#64748B;font-size:0.82rem;'>Download cleaned NTPC consolidated financials (FY2016–FY2026) as CSV.</span>",
            unsafe_allow_html=True,
        )
        d2.download_button(
            "Download Financials CSV",
            fin_sel.to_csv(index=False).encode("utf-8"),
            file_name="ntpc_financials_filtered.csv",
            mime="text/csv",
            width="stretch",
        )


# ==============================================================================
# PAGE 2: POWER GENERATION ANALYTICS
# ==============================================================================
elif page == "Power Generation":
    fy_sel = render_page_header(
        "Power Generation Analytics",
        "Fuel-Wise Electricity Output, Installed Mix & All-India Coal PLF Benchmark",
        "ACTUAL REPORTED (FY21–FY26)  •  PLF BENCHMARK (FY16–FY26)",
        "actual",
        lambda: _fy_pill(gen_fy_choices, "p2_fy"),
    )

    gen_sel = gen if fy_sel == "All Years" else gen[gen["financial_year"] == fy_sel]
    ops_sel = ops if fy_sel == "All Years" else ops[ops["financial_year"] == fy_sel]
    latest_g = gen_sel.iloc[-1] if len(gen_sel) else gen.iloc[-1]

    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        render_kpi_card(
            "Gross Generation (Cum.)" if fy_sel == "All Years" else f"Gross Generation ({fy_sel})",
            f"{gen_sel['total_gross_gen_bu'].sum():,.1f} BU",
            "Peak FY25: 438.7 BU" if fy_sel == "All Years" else f"Coal Share: {latest_g['coal_gen_mu']/latest_g['total_gross_gen_mu']*100:.1f}%",
            NAVY, "blue",
        )
    with k2:
        render_kpi_card(
            "Net Generation — ESO",
            f"{gen_sel['total_net_gen_bu'].sum():,.1f} BU",
            f"Latest: {latest_g['total_net_gen_bu']:.1f} BU ({latest_g['financial_year']})",
            TEAL, "green",
        )
    with k3:
        re_bu = gen_sel["renewable_gen_mu"].sum() / 1000.0
        re_yoy = latest_g["re_generation_yoy_pct"]
        render_kpi_card(
            "Renewable Generation",
            f"{re_bu:,.2f} BU",
            f"▲ +{re_yoy:.1f}% YoY ({latest_g['financial_year']})" if pd.notna(re_yoy) else "FY21 Baseline: 13.2 BU",
            GREEN, "green",
        )
    with k4:
        aux_val = gen_sel["aux_consumption_pct"].mean() if fy_sel == "All Years" else latest_g["aux_consumption_pct"]
        render_kpi_card(
            "Auxiliary Consumption %",
            f"{aux_val:.2f}%",
            f"FY26: {gen.iloc[-1]['aux_consumption_pct']:.2f}% (Gross − Net)",
            AMBER, "blue",
        )

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        with st.container(border=True):
            st.plotly_chart(plot_capacity_mix(gen), width="stretch")
    with c2:
        with st.container(border=True):
            st.plotly_chart(plot_plf_benchmark(ops), width="stretch")
    with c3:
        with st.container(border=True):
            st.plotly_chart(plot_gross_vs_net_area(gen), width="stretch")

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(f"<b style='color:#0B2545;font-size:0.98rem;'>Generation Summary Table ({'FY2021–FY2026' if fy_sel == 'All Years' else fy_sel})</b>", unsafe_allow_html=True)
        tbl = gen_sel[[
            "financial_year", "total_capacity_mw", "total_gross_gen_bu", "total_net_gen_bu",
            "thermal_gen_share_pct", "renewable_gen_share_pct", "aux_consumption_pct",
        ]].copy()
        tbl.columns = ["Financial Year", "Installed (MW)", "Gross Gen (BU)", "Net Gen (BU)", "Thermal Share %", "RE Share %", "Aux Cons. %"]
        st.dataframe(tbl, hide_index=True, width="stretch")


# ==============================================================================
# PAGE 3: FINANCIAL PERFORMANCE
# ==============================================================================
elif page == "Financial Performance":
    fy_sel = render_page_header(
        "Financial Performance",
        "Consolidated Profitability, Revenue Growth, Leverage & Shareholder Payouts (FY2016–FY2026)",
        "ACTUAL REPORTED (FY16–FY26)  •  CALCULATED RATIOS",
        "actual",
        lambda: _fy_pill(fy_choices, "p3_fy"),
    )

    fin_sel = fin if fy_sel == "All Years" else fin[fin["financial_year"] == fy_sel]
    latest_f = fin_sel.iloc[-1] if len(fin_sel) else fin.iloc[-1]
    rev_cagr = compute_cagr(fin["revenue_cr"].iloc[0], fin["revenue_cr"].iloc[-1], len(fin) - 1)
    pat_cagr = compute_cagr(fin["net_profit_cr"].iloc[0], fin["net_profit_cr"].iloc[-1], len(fin) - 1)

    f1, f2, f3, f4 = st.columns(4, gap="medium")
    with f1:
        render_kpi_card(
            "10-Year Revenue CAGR" if fy_sel == "All Years" else f"Revenue ({fy_sel})",
            f"{rev_cagr:.2f}%" if fy_sel == "All Years" else format_crore(latest_f["revenue_cr"]),
            "FY16–FY26 (2.38x scale)" if fy_sel == "All Years" else (f"{latest_f['revenue_yoy_pct']:+.1f}% YoY" if pd.notna(latest_f["revenue_yoy_pct"]) else "FY16 Base"),
            NAVY, "blue",
        )
    with f2:
        render_kpi_card(
            "EBITDA Margin",
            f"{latest_f['ebitda_margin_pct']:.2f}%",
            f"▲ +{(latest_f['ebitda_margin_pct'] - fin.iloc[0]['ebitda_margin_pct'])*100:.0f} bps vs FY16",
            TEAL, "green",
        )
    with f3:
        render_kpi_card(
            "10-Year PAT CAGR" if fy_sel == "All Years" else f"Net Margin ({fy_sel})",
            f"{pat_cagr:.2f}%" if fy_sel == "All Years" else f"{latest_f['net_profit_margin_pct']:.2f}%",
            f"FY26 PAT: ₹{fin.iloc[-1]['net_profit_cr']:,.0f} Cr" if fy_sel == "All Years" else format_crore(latest_f["net_profit_cr"]),
            GREEN, "green",
        )
    with f4:
        render_kpi_card(
            "Debt-to-Equity Ratio",
            f"{latest_f['debt_to_equity']:.2f}x",
            "Down from 1.69x (FY20)" if latest_f["debt_to_equity"] < 1.69 else "Peak Leverage Year",
            AMBER, "blue",
        )

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1.05, 0.95, 1.30], gap="medium")
    with c1:
        with st.container(border=True):
            st.plotly_chart(plot_margins(fin), width="stretch")
    with c2:
        with st.container(border=True):
            st.plotly_chart(plot_revenue_yoy(fin), width="stretch")
    with c3:
        with st.container(border=True):
            st.markdown("<b style='color:#0B2545;font-size:0.95rem;'>Consolidated Financial Summary (₹ Cr)</b><br/><span style='color:#64748B;font-size:0.78rem;'>Data bars highlight Revenue &amp; Net Profit scale across FY16–FY26</span>", unsafe_allow_html=True)
            tbl = fin_sel[[
                "financial_year", "revenue_cr", "operating_profit_cr",
                "net_profit_cr", "ebitda_margin_pct", "debt_to_equity", "dividend_per_share_inr",
            ]].copy()
            max_rev = float(fin["revenue_cr"].max())
            max_pat = float(fin["net_profit_cr"].max())
            st.dataframe(
                tbl,
                hide_index=True,
                width="stretch",
                height=316,
                column_config={
                    "financial_year": st.column_config.TextColumn("Year", width="small"),
                    "revenue_cr": st.column_config.ProgressColumn(
                        "Revenue (Cr)", format="₹%,.0f", min_value=0.0, max_value=max_rev,
                    ),
                    "operating_profit_cr": st.column_config.NumberColumn("EBITDA (Cr)", format="₹%,.0f"),
                    "net_profit_cr": st.column_config.ProgressColumn(
                        "Net Profit (Cr)", format="₹%,.0f", min_value=0.0, max_value=max_pat,
                    ),
                    "ebitda_margin_pct": st.column_config.NumberColumn("EBITDA %", format="%.1f%%"),
                    "debt_to_equity": st.column_config.NumberColumn("D/E", format="%.2fx"),
                    "dividend_per_share_inr": st.column_config.NumberColumn("DPS (₹)", format="₹%.2f"),
                },
            )


# ==============================================================================
# PAGE 4: RENEWABLE ENERGY ANALYTICS
# ==============================================================================
elif page == "Renewable Energy":
    fy_sel = render_page_header(
        "Renewable Energy Analytics",
        "Energy Transition Progress: Scaling Solar, Wind & Hydro Toward 60 GW by 2032",
        "ACTUAL REPORTED (FY21–FY26)  •  CALCULATED CUF & SHARES",
        "actual",
        lambda: _fy_pill(gen_fy_choices, "p4_fy"),
    )

    re_sel = re_df if fy_sel == "All Years" else re_df[re_df["financial_year"] == fy_sel]
    latest_re = re_sel.iloc[-1] if len(re_sel) else re_df.iloc[-1]
    prog_pct = latest_re["renewable_capacity_mw"] / 60000.0 * 100.0
    rem_gw = max(0.0, (60000.0 - latest_re["renewable_capacity_mw"]) / 1000.0)

    r1, r2, r3, r4 = st.columns(4, gap="medium")
    with r1:
        yoy = latest_re["re_capacity_yoy_pct"]
        render_kpi_card(
            "Renewable Capacity",
            f"{latest_re['renewable_capacity_mw']/1000:.2f} GW",
            f"▲ +{yoy:.1f}% YoY ({latest_re['financial_year']})" if pd.notna(yoy) else "FY21 Baseline (3.16x by FY26)",
            GREEN, "green",
        )
    with r2:
        render_kpi_card(
            "Solar Capacity",
            f"{latest_re['solar_capacity_mw']/1000:.2f} GW",
            f"{latest_re['solar_share_of_re_cap_pct']:.1f}% of RE Mix (9.2x since FY21)",
            AMBER, "blue",
        )
    with r3:
        re_gen_yoy = latest_re["re_generation_yoy_pct"]
        render_kpi_card(
            "RE Generation",
            f"{re_sel['renewable_gen_mu'].sum()/1000:.2f} BU" if fy_sel == "All Years" else f"{latest_re['renewable_gen_mu']/1000:.2f} BU",
            f"FY26: 32.84 BU (+52.0% YoY)" if fy_sel == "All Years" else (f"▲ +{re_gen_yoy:.1f}% YoY" if pd.notna(re_gen_yoy) else "FY21 Baseline"),
            TEAL, "green",
        )
    with r4:
        render_kpi_card(
            "60 GW Target Progress",
            f"{prog_pct:.1f}%",
            f"{rem_gw:.2f} GW remaining by 2032",
            NAVY, "blue",
        )

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns([0.9, 1.05, 1.05], gap="medium")
    with c1:
        with st.container(border=True):
            st.plotly_chart(plot_re_gauge(latest_re), width="stretch")
    with c2:
        with st.container(border=True):
            st.plotly_chart(plot_renewable_breakdown(re_df), width="stretch")
    with c3:
        with st.container(border=True):
            st.plotly_chart(plot_re_capacity_trajectory(re_df), width="stretch")

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.plotly_chart(plot_re_cuf_trend(re_df), width="stretch")


# ==============================================================================
# PAGE 5: PLANT PERFORMANCE
# ==============================================================================
elif page == "Plant Performance":
    reg_sel = render_page_header(
        "Plant Performance",
        "Official 39-Station Coal Fleet Registry & Illustrative Multi-Year PLF / PAF Breakdown",
        "FLEET REGISTRY: ACTUAL REPORTED  |  STATION PLF: ILLUSTRATIVE SAMPLE",
        "sample",
        lambda: _reg_pill("p5_reg"),
    )

    plants_f = plants if reg_sel == "All Regions" else plants[plants["region"] == reg_sel]
    ps_base = plant_sample if reg_sel == "All Regions" else plant_sample[plant_sample["region"] == reg_sel]
    own_cnt = int((plants_f["ownership_type"] == "Own Station").sum())
    jv_cnt = int((plants_f["ownership_type"] != "Own Station").sum())
    largest_row = plants_f.sort_values("commissioned_capacity_mw", ascending=False).iloc[0] if len(plants_f) else None
    avg_sample_plf = float(ps_base["plf_pct"].mean()) if len(ps_base) else 0.0

    p1, p2, p3, p4 = st.columns(4, gap="medium")
    with p1:
        render_kpi_card("Coal Stations", f"{len(plants_f)}", f"{own_cnt} Own  •  {jv_cnt} JV / Subsidiary", NAVY, "blue")
    with p2:
        render_kpi_card("Commissioned Capacity", f"{plants_f['commissioned_capacity_mw'].sum():,.0f} MW", reg_sel, TEAL, "green")
    with p3:
        render_kpi_card("Avg Sample PLF", f"{avg_sample_plf:.2f}%" if len(ps_base) else "N/A", "Illustrative Sample (FY21–FY26)", AMBER, "amber")
    with p4:
        if largest_row is not None:
            render_kpi_card("Largest Station", f"{largest_row['commissioned_capacity_mw']:,.0f} MW", f"{largest_row['station_name']}, {largest_row['state']}", GREEN, "green")
        else:
            render_kpi_card("Largest Station", "N/A", "No stations in filter", GREEN, "blue")

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1.15, 0.9, 1.05], gap="medium")
    with c1:
        with st.container(border=True):
            st.plotly_chart(plot_plant_capacity(plants_f), width="stretch")
    with c2:
        with st.container(border=True):
            st.plotly_chart(plot_region_donut(plants_f), width="stretch")
    with c3:
        with st.container(border=True):
            yr_opts = sorted(plant_sample["financial_year"].unique(), reverse=True)
            yr_sel = st.selectbox("Sample PLF Year", yr_opts, index=0, key="p5_sample_yr")
            ps_yr = ps_base[ps_base["financial_year"] == yr_sel]
            if len(ps_yr):
                st.plotly_chart(plot_plant_plf_bar(ps_yr, yr_sel), width="stretch")
            else:
                st.info("No illustrative sample PLF rows for the selected region.")

    st.markdown('<div class="ntpc-spacer"></div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown(
            "<b style='color:#0B2545;font-size:0.95rem;'>Official Coal Station Registry (39 Stations) &amp; Illustrative Sample PLF</b><br/>"
            "<span style='color:#92400E;font-size:0.78rem;'>Capacity, State, Entity &amp; Ownership are Actual Reported. Avg Sample PLF % is an Illustrative Sample calibrated to NTPC's actual fleet PLF (15 top stations).</span>",
            unsafe_allow_html=True,
        )
        avg_plf_map = ps_base.groupby("plant_id")["plf_pct"].mean().round(2)
        reg_tbl = plants_f[["station_name", "entity", "ownership_type", "state", "region", "commissioned_capacity_mw", "plant_id"]].copy()
        reg_tbl["sample_plf"] = reg_tbl["plant_id"].map(avg_plf_map)
        reg_tbl = reg_tbl.drop(columns=["plant_id"]).sort_values("commissioned_capacity_mw", ascending=False)
        st.dataframe(
            reg_tbl,
            hide_index=True,
            width="stretch",
            height=340,
            column_config={
                "station_name": st.column_config.TextColumn("Station Name"),
                "entity": st.column_config.TextColumn("Entity"),
                "ownership_type": st.column_config.TextColumn("Ownership"),
                "state": st.column_config.TextColumn("State"),
                "region": st.column_config.TextColumn("Region"),
                "commissioned_capacity_mw": st.column_config.NumberColumn("Coal Cap (MW)", format="%,.0f MW"),
                "sample_plf": st.column_config.NumberColumn("Avg Sample PLF %", format="%.2f%%"),
            },
        )

# ------------------------------------------------------------------------------
# Unified Footer
# ------------------------------------------------------------------------------
st.markdown(
    """
    <div class="ntpc-footer">
        Sources: NTPC Integrated Annual Report FY2025-26 &bull; Sustainability Data Trends FY2025-26 &bull; Official Coal Stations Registry &bull; NSE/BSE Consolidated Filings
    </div>
    """,
    unsafe_allow_html=True,
)
