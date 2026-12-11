"""Plotly chart builders for the NTPC Grid Intelligence dashboard."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


NAVY = "#0B3D91"
TEAL = "#008080"
AMBER = "#D97706"
GREEN = "#15803D"
SKY = "#0284C7"
SLATE = "#64748B"
INK = "#10233F"
MUTED = "#65758B"
GRID = "#E7EDF4"
PAPER = "#FFFFFF"
PALETTE = [NAVY, TEAL, AMBER, GREEN, SKY, SLATE]


def _style(fig, height=370, legend=True):
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor=PAPER,
        plot_bgcolor=PAPER,
        font={"family": "Inter, Segoe UI, Arial, sans-serif", "color": INK, "size": 12},
        margin={"l": 18, "r": 24, "t": 52, "b": 20},
        hoverlabel={"bgcolor": "#102B47", "font_color": "#FFFFFF", "bordercolor": "#102B47"},
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": 1.02,
            "xanchor": "left",
            "x": 0,
            "font": {"size": 10, "color": MUTED},
            "bgcolor": "rgba(255,255,255,0)",
            "itemclick": "toggle",
        } if legend else {"orientation": "h", "y": -0.22},
    )
    fig.update_xaxes(
        showgrid=False,
        showline=False,
        zeroline=False,
        tickfont={"color": MUTED, "size": 10},
        automargin=True,
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        gridwidth=1,
        showline=False,
        zeroline=False,
        tickfont={"color": MUTED, "size": 10},
        automargin=True,
    )
    return fig


def _year_axis(fig):
    fig.update_xaxes(type="category", categoryorder="array")
    return fig


def plot_financial_trend(fin_df):
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
        go.Bar(
            x=fin_df["financial_year"],
            y=fin_df["revenue_cr"],
            name="Revenue",
            marker_color=NAVY,
            opacity=0.9,
            hovertemplate="%{x}<br>Revenue · ₹%{y:,.0f} Cr<extra></extra>",
        ),
        secondary_y=False,
    )
    fig.add_trace(
        go.Scatter(
            x=fin_df["financial_year"],
            y=fin_df["net_profit_cr"],
            name="Net profit",
            mode="lines+markers",
            line={"color": AMBER, "width": 3},
            marker={"size": 7, "line": {"color": "#FFFFFF", "width": 1.5}},
            hovertemplate="%{x}<br>Attributable net profit · ₹%{y:,.0f} Cr<extra></extra>",
        ),
        secondary_y=True,
    )
    _style(fig, 380)
    fig.update_layout(barmode="overlay", bargap=0.42, title={"text": "Revenue and attributable net profit", "x": 0.02, "xanchor": "left", "font": {"size": 15, "color": INK}})
    fig.update_yaxes(title_text="Revenue · ₹ Cr", secondary_y=False, title_font={"size": 10, "color": MUTED}, tickformat="~s")
    fig.update_yaxes(title_text="Net profit · ₹ Cr", secondary_y=True, title_font={"size": 10, "color": MUTED}, showgrid=False, tickformat="~s")
    _year_axis(fig)
    return fig


def plot_capacity_donut(row):
    values = {
        "Coal": row.get("coal_capacity_mw", 0),
        "Gas": row.get("gas_capacity_mw", 0),
        "Solar": row.get("solar_capacity_mw", 0),
        "Hydro": row.get("hydro_capacity_mw", 0) + row.get("small_hydro_capacity_mw", 0),
        "Wind": row.get("wind_capacity_mw", 0),
    }
    labels = list(values)
    fig = go.Figure(go.Pie(
        labels=labels,
        values=list(values.values()),
        hole=0.68,
        sort=False,
        marker={"colors": [NAVY, SLATE, AMBER, SKY, GREEN], "line": {"color": "#FFFFFF", "width": 3}},
        textinfo="label+percent",
        textposition="outside",
        textfont={"size": 10, "color": MUTED},
        hovertemplate="%{label}<br>%{value:,.0f} MW · %{percent}<extra></extra>",
    ))
    total = row.get("total_capacity_mw", sum(values.values()))
    fig.add_annotation(text=f"{total/1000:,.1f}<br><span style='font-size:11px'>GW total</span>", x=0.5, y=0.5, showarrow=False, font={"size": 20, "color": INK})
    fig.update_layout(title={"text": f"{row.get('financial_year', 'Latest')} capacity mix", "x": 0.02, "font": {"size": 15, "color": INK}}, showlegend=False)
    _style(fig, 380, legend=False)
    return fig


def plot_capacity_mix(gen_df):
    sources = [
        ("Coal", "coal_capacity_mw", NAVY),
        ("Gas", "gas_capacity_mw", SLATE),
        ("Solar", "solar_capacity_mw", AMBER),
        ("Hydro", "hydro_capacity_mw", SKY),
        ("Small hydro", "small_hydro_capacity_mw", "#79B8D8"),
        ("Wind", "wind_capacity_mw", GREEN),
    ]
    fig = go.Figure()
    for label, column, color in sources:
        if column in gen_df:
            fig.add_trace(go.Bar(x=gen_df["financial_year"], y=gen_df[column], name=label, marker_color=color, hovertemplate=f"%{{x}}<br>{label} · %{{y:,.0f}} MW<extra></extra>"))
    fig.update_layout(barmode="stack", bargap=0.42, title={"text": "Installed capacity by source", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="MW")
    _style(fig, 375)
    _year_axis(fig)
    return fig


def plot_generation_trend(gen_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=gen_df["financial_year"], y=gen_df["total_gross_gen_bu"], name="Gross generation",
        mode="lines+markers", line={"color": NAVY, "width": 3}, marker={"size": 8},
        fill="tozeroy", fillcolor="rgba(11,61,145,.07)",
        hovertemplate="%{x}<br>Gross · %{y:,.1f} BU<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=gen_df["financial_year"], y=gen_df["total_net_gen_bu"], name="Net generation",
        mode="lines+markers", line={"color": TEAL, "width": 2.5, "dash": "dot"}, marker={"size": 6},
        hovertemplate="%{x}<br>Net · %{y:,.1f} BU<extra></extra>",
    ))
    fig.update_layout(title={"text": "Gross generation and energy sent out", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Billion units · BU")
    _style(fig, 350)
    _year_axis(fig)
    return fig


def plot_generation_mix(gen_df):
    fig = go.Figure()
    sources = [
        ("Coal", "coal_gen_mu", NAVY),
        ("Gas", "gas_gen_mu", SLATE),
        ("Renewables", "renewable_gen_mu", GREEN),
    ]
    for label, column, color in sources:
        fig.add_trace(go.Bar(
            x=gen_df["financial_year"],
            y=gen_df[column] / 1000,
            name=label,
            marker_color=color,
            hovertemplate=f"%{{x}}<br>{label} · %{{y:,.1f}} BU<extra></extra>",
        ))
    fig.update_layout(barmode="stack", bargap=0.4, title={"text": "Gross generation mix", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Billion units · BU")
    _style(fig, 360)
    _year_axis(fig)
    return fig


def plot_renewable_breakdown(re_df):
    fig = go.Figure()
    for label, column, color in [
        ("Solar", "solar_gen_mu", AMBER),
        ("Wind", "wind_gen_mu", GREEN),
        ("Hydro", "hydro_gen_mu", SKY),
    ]:
        fig.add_trace(go.Bar(x=re_df["financial_year"], y=re_df[column] / 1000, name=label, marker_color=color, hovertemplate=f"%{{x}}<br>{label} · %{{y:,.2f}} BU<extra></extra>"))
    fig.update_layout(barmode="stack", bargap=0.4, title={"text": "Renewable generation by technology", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Billion units · BU")
    _style(fig, 365)
    _year_axis(fig)
    return fig


def plot_renewable_capacity(re_df):
    fig = go.Figure()
    for label, column, color in [
        ("Solar", "solar_capacity_mw", AMBER),
        ("Wind", "wind_capacity_mw", GREEN),
        ("Hydro", "hydro_capacity_mw", SKY),
    ]:
        fig.add_trace(go.Scatter(x=re_df["financial_year"], y=re_df[column] / 1000, name=label, mode="lines+markers", line={"color": color, "width": 2.5}, marker={"size": 7}, hovertemplate=f"%{{x}}<br>{label} · %{{y:,.2f}} GW<extra></extra>"))
    fig.update_layout(title={"text": "Renewable capacity buildout", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Gigawatts · GW")
    _style(fig, 365)
    _year_axis(fig)
    return fig


def plot_plf_benchmark(ops_df):
    df = ops_df.dropna(subset=["ntpc_coal_plf_pct", "all_india_coal_plf_pct"])
    fig = go.Figure()
    fig.add_trace(go.Bar(x=df["financial_year"], y=df["ntpc_coal_plf_pct"], name="NTPC coal fleet", marker_color=NAVY, hovertemplate="%{x}<br>NTPC · %{y:.2f}%<extra></extra>"))
    fig.add_trace(go.Bar(x=df["financial_year"], y=df["all_india_coal_plf_pct"], name="All-India coal fleet", marker_color="#B9C8D7", hovertemplate="%{x}<br>All-India · %{y:.2f}%<extra></extra>"))
    fig.update_layout(barmode="group", bargap=0.32, title={"text": "Coal fleet PLF benchmark", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Plant load factor · %")
    _style(fig, 350)
    _year_axis(fig)
    return fig


def plot_margins(fin_df):
    fig = go.Figure()
    for label, column, color, dash in [
        ("EBITDA margin", "ebitda_margin_pct", NAVY, "solid"),
        ("Net profit margin", "net_profit_margin_pct", GREEN, "solid"),
        ("Return on equity", "roe_pct", AMBER, "dot"),
    ]:
        fig.add_trace(go.Scatter(x=fin_df["financial_year"], y=fin_df[column], name=label, mode="lines+markers", line={"color": color, "width": 2.6, "dash": dash}, marker={"size": 6}, hovertemplate=f"%{{x}}<br>{label} · %{{y:.2f}}%<extra></extra>"))
    fig.update_layout(title={"text": "Margins and shareholder returns", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Percent")
    _style(fig, 365)
    _year_axis(fig)
    return fig


def plot_debt_trend(fin_df):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=fin_df["financial_year"], y=fin_df["debt_to_equity"], name="Debt to equity", mode="lines+markers", line={"color": TEAL, "width": 3}, marker={"size": 7}, fill="tozeroy", fillcolor="rgba(0,128,128,.08)", hovertemplate="%{x}<br>Debt to equity · %{y:.2f}×<extra></extra>"))
    fig.update_layout(title={"text": "Debt to equity", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Times", yaxis_range=[0, max(2.0, float(fin_df["debt_to_equity"].max()) * 1.15)])
    _style(fig, 300, legend=False)
    _year_axis(fig)
    return fig


def plot_plant_capacity(plants_df):
    top = plants_df.sort_values("commissioned_capacity_mw", ascending=False).head(15).sort_values("commissioned_capacity_mw")
    fig = px.bar(
        top,
        x="commissioned_capacity_mw",
        y="station_name",
        color="region",
        orientation="h",
        color_discrete_sequence=[NAVY, TEAL, AMBER, SKY, GREEN],
        labels={"commissioned_capacity_mw": "Commissioned capacity · MW", "station_name": "Station", "region": "Region"},
        hover_data={"state": True, "region": True, "commissioned_capacity_mw": ":,.0f"},
    )
    fig.update_layout(title={"text": "Top 15 stations by commissioned capacity", "x": 0.02, "font": {"size": 15, "color": INK}}, showlegend=False, bargap=0.26, xaxis_title="MW", yaxis_title="")
    _style(fig, 470, legend=False)
    return fig


def plot_sample_plf(sample_df):
    ordered = sample_df.sort_values("plf_pct", ascending=True)
    fig = px.bar(
        ordered,
        x="plf_pct",
        y="station_name",
        color="station_tier",
        orientation="h",
        color_discrete_sequence=[TEAL, NAVY, SKY],
        labels={"plf_pct": "Illustrative PLF · %", "station_name": "Station", "station_tier": "Station group"},
        hover_data={"region": True, "commissioned_capacity_mw": ":,.0f", "plf_pct": ":.2f"},
    )
    fig.update_layout(title={"text": "Illustrative station PLF sample", "x": 0.02, "font": {"size": 15, "color": INK}}, showlegend=False, bargap=0.2, xaxis_title="Illustrative PLF · %", yaxis_title="")
    _style(fig, max(390, min(720, 28 * len(ordered) + 110)), legend=False)
    return fig


def plot_fuel_mix(fuel_df):
    fig = go.Figure()
    for label, column, color in [
        ("Domestic acquisition", "domestic_acq_mmt", NAVY),
        ("Captive & other receipts", "captive_and_others_mmt", TEAL),
        ("Imports", "imported_coal_mmt", AMBER),
    ]:
        fig.add_trace(go.Bar(x=fuel_df["financial_year"], y=fuel_df[column], name=label, marker_color=color, hovertemplate=f"%{{x}}<br>{label} · %{{y:,.1f}} MMT<extra></extra>"))
    fig.update_layout(barmode="stack", bargap=0.4, title={"text": "Coal receipts by source", "x": 0.02, "font": {"size": 15, "color": INK}}, yaxis_title="Million metric tonnes · MMT")
    _style(fig, 350)
    _year_axis(fig)
    return fig


def plot_fuel_security(fuel_df):
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Bar(x=fuel_df["financial_year"], y=fuel_df["captive_mine_production_mmt"], name="Captive mine output", marker_color=TEAL, hovertemplate="%{x}<br>Captive output · %{y:.1f} MMT<extra></extra>"), secondary_y=False)
    fig.add_trace(go.Scatter(x=fuel_df["financial_year"], y=fuel_df["imported_share_pct"], name="Imported share of receipts", mode="lines+markers", line={"color": AMBER, "width": 3}, marker={"size": 7}, hovertemplate="%{x}<br>Imported share · %{y:.2f}%<extra></extra>"), secondary_y=True)
    fig.update_layout(title={"text": "Captive production and import share", "x": 0.02, "font": {"size": 15, "color": INK}}, barmode="overlay", bargap=0.45)
    fig.update_yaxes(title_text="Captive output · MMT", secondary_y=False, title_font={"size": 10, "color": MUTED})
    fig.update_yaxes(title_text="Imports as share of receipts · %", secondary_y=True, showgrid=False, title_font={"size": 10, "color": MUTED})
    _style(fig, 350)
    _year_axis(fig)
    return fig
