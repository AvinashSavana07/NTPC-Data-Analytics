"""
Plotly chart builders with NTPC corporate styling for the Streamlit dashboard.
"""
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

NAVY = "#0B3D91"
TEAL = "#008080"
AMBER = "#D97706"
GREEN = "#15803D"
SLATE = "#64748B"
CORAL = "#DC2626"


def plot_financial_trend(fin_df):
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
        go.Bar(x=fin_df["financial_year"], y=fin_df["revenue_cr"], name="Revenue (₹ Cr)", marker_color=NAVY),
        secondary_y=False,
    )
    fig.add_trace(
        go.Bar(x=fin_df["financial_year"], y=fin_df["operating_profit_cr"], name="EBITDA (₹ Cr)", marker_color=TEAL),
        secondary_y=False,
    )
    fig.add_trace(
        go.Scatter(
            x=fin_df["financial_year"], y=fin_df["net_profit_cr"],
            name="Net Profit (₹ Cr)", mode="lines+markers",
            line=dict(color=AMBER, width=3), marker=dict(size=8)
        ),
        secondary_y=True,
    )
    fig.update_layout(
        title="Revenue, EBITDA & Net Profit Trend (₹ Crore)",
        barmode="group", template="plotly_white", height=420,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    fig.update_yaxes(title_text="Revenue & EBITDA (₹ Cr)", secondary_y=False)
    fig.update_yaxes(title_text="Net Profit (₹ Cr)", secondary_y=True)
    return fig


def plot_capacity_mix(gen_df):
    fig = go.Figure()
    fig.add_trace(go.Bar(x=gen_df["financial_year"], y=gen_df["coal_capacity_mw"], name="Coal", marker_color=NAVY))
    fig.add_trace(go.Bar(x=gen_df["financial_year"], y=gen_df["gas_capacity_mw"], name="Gas", marker_color=SLATE))
    fig.add_trace(go.Bar(x=gen_df["financial_year"], y=gen_df["solar_capacity_mw"], name="Solar", marker_color=AMBER))
    fig.add_trace(go.Bar(x=gen_df["financial_year"], y=gen_df["hydro_capacity_mw"], name="Hydro", marker_color="#0284C7"))
    fig.add_trace(go.Bar(x=gen_df["financial_year"], y=gen_df["wind_capacity_mw"], name="Wind", marker_color=GREEN))
    fig.update_layout(
        title="Installed Capacity by Energy Source (MW)",
        barmode="stack", template="plotly_white", height=400,
        yaxis_title="Capacity (MW)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig


def plot_generation_trend(gen_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=gen_df["financial_year"], y=gen_df["total_gross_gen_bu"],
        name="Gross Generation (BU)", mode="lines+markers+text",
        text=gen_df["total_gross_gen_bu"].round(1), textposition="top center",
        line=dict(color=NAVY, width=3)
    ))
    fig.add_trace(go.Scatter(
        x=gen_df["financial_year"], y=gen_df["total_net_gen_bu"],
        name="Net Generation (BU)", mode="lines+markers",
        line=dict(color=TEAL, width=2.5, dash="dash")
    ))
    fig.update_layout(
        title="Group Gross vs. Net Power Generation (Billion Units)",
        template="plotly_white", height=400, yaxis_title="Billion Units (BU)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig


def plot_renewable_breakdown(re_df):
    fig = go.Figure()
    fig.add_trace(go.Bar(x=re_df["financial_year"], y=re_df["solar_gen_mu"], name="Solar (MU)", marker_color=AMBER))
    fig.add_trace(go.Bar(x=re_df["financial_year"], y=re_df["hydro_gen_mu"], name="Hydro (MU)", marker_color="#0284C7"))
    fig.add_trace(go.Bar(x=re_df["financial_year"], y=re_df["wind_gen_mu"], name="Wind (MU)", marker_color=GREEN))
    fig.update_layout(
        title="Renewable Generation by Source (Million Units)",
        barmode="stack", template="plotly_white", height=400, yaxis_title="Generation (MU)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig


def plot_plf_benchmark(ops_df):
    df = ops_df.dropna(subset=["all_india_coal_plf_pct"])
    fig = go.Figure()
    fig.add_trace(go.Bar(x=df["financial_year"], y=df["ntpc_coal_plf_pct"], name="NTPC Coal PLF (%)", marker_color=NAVY))
    fig.add_trace(go.Bar(x=df["financial_year"], y=df["all_india_coal_plf_pct"], name="All-India Coal PLF (%)", marker_color="#94A3B8"))
    fig.update_layout(
        title="NTPC Coal PLF vs. All-India Benchmark (%)",
        barmode="group", template="plotly_white", height=400, yaxis_title="PLF (%)"
    )
    return fig


def plot_margins(fin_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=fin_df["financial_year"], y=fin_df["ebitda_margin_pct"], name="EBITDA Margin (%)", mode="lines+markers", line=dict(color=NAVY, width=2.8)))
    fig.add_trace(go.Scatter(x=fin_df["financial_year"], y=fin_df["net_profit_margin_pct"], name="Net Profit Margin (%)", mode="lines+markers", line=dict(color=GREEN, width=2.8)))
    fig.add_trace(go.Scatter(x=fin_df["financial_year"], y=fin_df["roe_pct"], name="ROE (%)", mode="lines+markers", line=dict(color=AMBER, width=2.2, dash="dot")))
    fig.update_layout(
        title="Profitability Margins & Return on Equity (%)",
        template="plotly_white", height=390, yaxis_title="Percentage (%)"
    )
    return fig


def plot_plant_capacity(plants_df):
    top = plants_df.sort_values("commissioned_capacity_mw", ascending=False).head(15)
    fig = px.bar(
        top.iloc[::-1], x="commissioned_capacity_mw", y="station_name",
        color="region", orientation="h",
        title="Top 15 Official NTPC Coal Power Stations (MW)",
        labels={"commissioned_capacity_mw": "Commissioned Capacity (MW)", "station_name": "Station"},
        template="plotly_white", height=480
    )
    return fig
