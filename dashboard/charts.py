"""
Plotly chart builders with the unified NTPC corporate design system
for the 5-page Streamlit dashboard.
"""
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Unified NTPC Corporate Palette
NAVY_DARK = "#0B2545"
NAVY = "#0B3D91"
TEAL = "#0D9488"
AMBER = "#D97706"
GREEN = "#15803D"
SKY = "#0284C7"
SLATE = "#64748B"
GRID = "#E2E8F0"
CORAL = "#DC2626"
FONT_FAMILY = "Segoe UI, Inter, -apple-system, BlinkMacSystemFont, sans-serif"


def _apply_ntpc_layout(
    fig: go.Figure,
    title: str,
    subtitle: str = "",
    height: int = 380,
    y_title: str = None,
    x_title: str = None,
    barmode: str = None,
    legend_y: float = -0.22,
    hovermode: str = "x unified",
) -> go.Figure:
    title_html = f"<b style='color:{NAVY_DARK};'>{title}</b>"
    if subtitle:
        title_html += f"<br><span style='font-size:11.5px;font-weight:400;color:{SLATE};'>{subtitle}</span>"

    layout_kwargs = dict(
        title=dict(text=title_html, x=0.0, xanchor="left", y=0.96, yanchor="top", font=dict(size=14.5, family=FONT_FAMILY, color=NAVY_DARK)),
        font=dict(family=FONT_FAMILY, size=11.5, color="#334155"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        height=height,
        margin=dict(l=16, r=16, t=68, b=54),
        hovermode=hovermode,
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor=GRID,
            font=dict(family=FONT_FAMILY, size=11.5, color=NAVY_DARK),
        ),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=legend_y,
            xanchor="left",
            x=0.0,
            title_text="",
            font=dict(size=11, color="#334155"),
        ),
    )
    if barmode:
        layout_kwargs["barmode"] = barmode
    fig.update_layout(**layout_kwargs)

    fig.update_xaxes(
        showgrid=False,
        showline=True,
        linecolor=GRID,
        tickfont=dict(size=10.5, color="#475569"),
        title_text=x_title or "",
        title_font=dict(size=11, color=SLATE),
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        gridwidth=1,
        griddash="dot",
        showline=False,
        zeroline=True,
        zerolinecolor="#CBD5E1",
        tickfont=dict(size=10.5, color=SLATE),
        title_text=y_title or "",
        title_font=dict(size=11, color=SLATE),
    )
    return fig


def plot_financial_trend(fin_df):
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(
        go.Bar(
            x=fin_df["financial_year"], y=fin_df["revenue_cr"],
            name="Revenue (₹ Cr)", marker_color=NAVY, marker_line_width=0,
            hovertemplate="₹%{y:,.0f} Cr<extra>Revenue</extra>",
        ),
        secondary_y=False,
    )
    fig.add_trace(
        go.Bar(
            x=fin_df["financial_year"], y=fin_df["operating_profit_cr"],
            name="EBITDA (₹ Cr)", marker_color=TEAL, marker_line_width=0,
            hovertemplate="₹%{y:,.0f} Cr<extra>EBITDA</extra>",
        ),
        secondary_y=False,
    )
    fig.add_trace(
        go.Scatter(
            x=fin_df["financial_year"], y=fin_df["net_profit_cr"],
            name="Net Profit (₹ Cr)", mode="lines+markers",
            line=dict(color=AMBER, width=2.8),
            marker=dict(size=6.5, color=AMBER, line=dict(color="#FFFFFF", width=1.5)),
            hovertemplate="₹%{y:,.0f} Cr<extra>Net Profit</extra>",
        ),
        secondary_y=True,
    )
    _apply_ntpc_layout(
        fig,
        "Revenue, EBITDA & Net Profit (₹ Crore)",
        "Consolidated FY2016–FY2026  •  Both axes anchored at ₹0",
        height=390,
        barmode="group",
    )
    fig.update_yaxes(
        title_text="Revenue & EBITDA (₹ Cr)", rangemode="tozero",
        tickformat=",.0f", secondary_y=False,
    )
    fig.update_yaxes(
        title_text="Net Profit (₹ Cr)", rangemode="tozero", showgrid=False,
        tickformat=",.0f", secondary_y=True,
    )
    return fig


def plot_capacity_donut(latest_gen):
    mix_df = {
        "Source": ["Coal", "Gas", "Solar", "Hydro", "Wind"],
        "MW": [
            latest_gen["coal_capacity_mw"],
            latest_gen["gas_capacity_mw"],
            latest_gen["solar_capacity_mw"],
            latest_gen["hydro_capacity_mw"] + latest_gen["small_hydro_capacity_mw"],
            latest_gen["wind_capacity_mw"],
        ],
    }
    total_gw = latest_gen["total_capacity_mw"] / 1000.0
    fy_lbl = latest_gen["financial_year"]
    fig = go.Figure(
        data=[
            go.Pie(
                labels=mix_df["Source"],
                values=mix_df["MW"],
                hole=0.62,
                marker=dict(
                    colors=[NAVY, SLATE, AMBER, SKY, GREEN],
                    line=dict(color="#FFFFFF", width=2),
                ),
                textinfo="percent",
                textfont=dict(size=11, color="#FFFFFF", family=FONT_FAMILY),
                hovertemplate="<b>%{label}</b>: %{value:,.0f} MW (%{percent})<extra></extra>",
                sort=False,
            )
        ]
    )
    _apply_ntpc_layout(
        fig,
        f"{fy_lbl} Installed Capacity Mix",
        f"Group operational fleet: {total_gw:.2f} GW",
        height=390,
        hovermode="closest",
        legend_y=-0.10,
    )
    fig.update_layout(
        margin=dict(l=12, r=12, t=68, b=46),
        annotations=[
            dict(
                text=f"<b style='font-size:18px;color:{NAVY_DARK};'>{total_gw:.1f} GW</b><br><span style='font-size:10px;color:{SLATE};'>{fy_lbl}</span>",
                x=0.5, y=0.5, font=dict(family=FONT_FAMILY), showarrow=False,
            )
        ],
    )
    return fig


def plot_capacity_mix(gen_df):
    fig = go.Figure()
    for col, name, color in [
        ("coal_capacity_mw", "Coal", NAVY),
        ("gas_capacity_mw", "Gas", SLATE),
        ("solar_capacity_mw", "Solar", AMBER),
        ("hydro_capacity_mw", "Hydro", SKY),
        ("wind_capacity_mw", "Wind", GREEN),
    ]:
        fig.add_trace(
            go.Bar(
                x=gen_df["financial_year"], y=gen_df[col], name=name,
                marker_color=color, marker_line_width=0,
                hovertemplate=f"%{{y:,.0f}} MW<extra>{name}</extra>",
            )
        )
    _apply_ntpc_layout(
        fig,
        "Installed Capacity Mix by Source (MW)",
        "Coal, Gas, Solar, Hydro & Wind fleet trajectory",
        height=390,
        y_title="MW",
        barmode="stack",
    )
    fig.update_yaxes(rangemode="tozero", tickformat=",.0f")
    return fig


def plot_generation_trend(gen_df):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=gen_df["financial_year"], y=gen_df["total_gross_gen_bu"],
            name="Gross Generation (BU)", mode="lines+markers+text",
            text=[f"{v:.1f}" for v in gen_df["total_gross_gen_bu"]],
            textposition="top center",
            textfont=dict(size=10, color=NAVY_DARK),
            line=dict(color=NAVY, width=2.8),
            marker=dict(size=6.5, color=NAVY, line=dict(color="#FFFFFF", width=1.5)),
            hovertemplate="%{y:.2f} BU<extra>Gross Gen</extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=gen_df["financial_year"], y=gen_df["total_net_gen_bu"],
            name="Net Generation (BU)", mode="lines+markers",
            line=dict(color=TEAL, width=2.4, dash="dash"),
            marker=dict(size=5.5, color=TEAL, line=dict(color="#FFFFFF", width=1.2)),
            hovertemplate="%{y:.2f} BU<extra>Net Gen (ESO)</extra>",
        )
    )
    max_y = float(gen_df["total_gross_gen_bu"].max()) * 1.18 if len(gen_df) else 500
    _apply_ntpc_layout(
        fig,
        "Group Gross vs. Net Power Generation (BU)",
        "Billion Units (TWh)  •  Delta reflects ~6.9% auxiliary consumption",
        height=370,
        y_title="Billion Units (BU)",
    )
    fig.update_yaxes(range=[0, max_y])
    return fig


def plot_gross_vs_net_area(gen_df):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=gen_df["financial_year"], y=gen_df["total_gross_gen_bu"],
            name="Gross Gen (BU)", mode="lines+markers",
            line=dict(color=NAVY, width=2.5), fill="tozeroy",
            fillcolor="rgba(11, 61, 145, 0.14)",
            hovertemplate="%{y:.2f} BU<extra>Gross</extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=gen_df["financial_year"], y=gen_df["total_net_gen_bu"],
            name="Net Gen — ESO (BU)", mode="lines+markers",
            line=dict(color=TEAL, width=2.5), fill="tozeroy",
            fillcolor="rgba(13, 148, 136, 0.22)",
            hovertemplate="%{y:.2f} BU<extra>Net (ESO)</extra>",
        )
    )
    max_y = float(gen_df["total_gross_gen_bu"].max()) * 1.16 if len(gen_df) else 500
    _apply_ntpc_layout(
        fig,
        "Gross vs. Net Generation Area (BU)",
        "Auxiliary consumption averages 6.86% (FY21–FY26)",
        height=380,
        y_title="BU",
    )
    fig.update_yaxes(range=[0, max_y])
    return fig


def plot_plf_benchmark(ops_df):
    df = ops_df.dropna(subset=["all_india_coal_plf_pct"]).copy()
    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=df["financial_year"], y=df["ntpc_coal_plf_pct"],
            name="NTPC Coal PLF (%)", marker_color=NAVY,
            text=[f"{v:.1f}%" for v in df["ntpc_coal_plf_pct"]],
            textposition="outside", textfont=dict(size=9.5, color=NAVY_DARK),
            hovertemplate="%{y:.2f}%<extra>NTPC Coal PLF</extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=df["financial_year"], y=df["all_india_coal_plf_pct"],
            name="All-India Coal PLF (%)", mode="lines+markers",
            line=dict(color=AMBER, width=2.6),
            marker=dict(size=6.5, color=AMBER, line=dict(color="#FFFFFF", width=1.4)),
            hovertemplate="%{y:.2f}%<extra>All-India PLF</extra>",
        )
    )
    _apply_ntpc_layout(
        fig,
        "NTPC vs. All-India Coal PLF (%)",
        "Disclosed CEA benchmark years  •  +6.5 to +18.7 pp spread",
        height=390,
        y_title="PLF (%)",
    )
    fig.update_yaxes(range=[0, 96])
    return fig


def plot_margins(fin_df):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=fin_df["financial_year"], y=fin_df["ebitda_margin_pct"],
            name="EBITDA Margin (%)", mode="lines+markers",
            line=dict(color=NAVY, width=2.6), marker=dict(size=6),
            hovertemplate="%{y:.2f}%<extra>EBITDA Margin</extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=fin_df["financial_year"], y=fin_df["net_profit_margin_pct"],
            name="Net Profit Margin (%)", mode="lines+markers",
            line=dict(color=GREEN, width=2.6), marker=dict(size=6),
            hovertemplate="%{y:.2f}%<extra>Net Margin</extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=fin_df["financial_year"], y=fin_df["roe_pct"],
            name="ROE (%)", mode="lines+markers",
            line=dict(color=AMBER, width=2.2, dash="dot"), marker=dict(size=5.5),
            hovertemplate="%{y:.2f}%<extra>ROE</extra>",
        )
    )
    _apply_ntpc_layout(
        fig,
        "Profitability Margins & ROE (%)",
        "EBITDA peaked 34.1% (FY21); Net Margin record 13.2% (FY26)",
        height=380,
        y_title="%",
    )
    fig.update_yaxes(range=[0, 42])
    return fig


def plot_revenue_yoy(fin_df):
    df = fin_df.dropna(subset=["revenue_yoy_pct"]).copy()
    colors = [GREEN if v >= 0 else CORAL for v in df["revenue_yoy_pct"]]
    fig = go.Figure(
        go.Bar(
            x=df["financial_year"], y=df["revenue_yoy_pct"],
            marker_color=colors, name="YoY Growth (%)",
            text=[f"{v:+.1f}%" for v in df["revenue_yoy_pct"]],
            textposition="outside", textfont=dict(size=9.5, color=NAVY_DARK),
            hovertemplate="%{y:+.2f}%<extra>Revenue YoY</extra>",
        )
    )
    min_y = min(-4.0, float(df["revenue_yoy_pct"].min()) - 4.0) if len(df) else -5.0
    max_y = max(10.0, float(df["revenue_yoy_pct"].max()) + 6.5) if len(df) else 40.0
    _apply_ntpc_layout(
        fig,
        "Consolidated Revenue YoY Growth (%)",
        "FY2023 surge (+32.8%)  •  FY2026 flat (-0.4%)",
        height=380,
        y_title="YoY (%)",
        hovermode="closest",
    )
    fig.update_layout(showlegend=False)
    fig.update_yaxes(range=[min_y, max_y])
    return fig


def plot_re_gauge(latest_re):
    gw = latest_re["renewable_capacity_mw"] / 1000.0
    fy_lbl = latest_re["financial_year"]
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=gw,
            number=dict(suffix=" GW", font=dict(size=32, color=NAVY_DARK, family=FONT_FAMILY), valueformat=".2f"),
            gauge=dict(
                axis=dict(range=[0, 60], tickwidth=1, tickcolor=SLATE, dtick=15, tickfont=dict(size=10.5, color=SLATE)),
                bar=dict(color=GREEN, thickness=0.72),
                bgcolor="#F1F5F9",
                borderwidth=0,
                steps=[
                    dict(range=[0, 20], color="#E2E8F0"),
                    dict(range=[20, 40], color="#E8EEF5"),
                    dict(range=[40, 60], color="#EEF2F7"),
                ],
                threshold=dict(line=dict(color=NAVY, width=3), thickness=0.82, value=60),
            ),
        )
    )
    _apply_ntpc_layout(
        fig,
        "Progress to 60 GW Target (2032)",
        f"{fy_lbl}: {gw:.2f} GW ({gw / 60 * 100:.1f}%)  •  {max(0.0, 60 - gw):.2f} GW remaining",
        height=380,
        hovermode="closest",
    )
    fig.update_layout(margin=dict(l=28, r=28, t=72, b=24), showlegend=False)
    return fig


def plot_renewable_breakdown(re_df):
    fig = go.Figure()
    for col, name, color in [
        ("solar_gen_mu", "Solar (MU)", AMBER),
        ("hydro_gen_mu", "Hydro (MU)", SKY),
        ("wind_gen_mu", "Wind (MU)", GREEN),
    ]:
        fig.add_trace(
            go.Bar(
                x=re_df["financial_year"], y=re_df[col], name=name,
                marker_color=color, marker_line_width=0,
                hovertemplate=f"%{{y:,.0f}} MU<extra>{name}</extra>",
            )
        )
    _apply_ntpc_layout(
        fig,
        "Renewable Generation Mix (MU)",
        "Solar jumped 10.5x to 15,447 MU (FY26; excl. 95 MU small hydro)",
        height=380,
        y_title="Million Units (MU)",
        barmode="stack",
    )
    fig.update_yaxes(rangemode="tozero", tickformat=",.0f")
    return fig


def plot_re_capacity_trajectory(re_df):
    fig = go.Figure()
    for col, name, color in [
        ("solar_capacity_mw", "Solar (MW)", AMBER),
        ("hydro_capacity_mw", "Hydro (MW)", SKY),
        ("wind_capacity_mw", "Wind (MW)", GREEN),
    ]:
        fig.add_trace(
            go.Scatter(
                x=re_df["financial_year"], y=re_df[col], name=name,
                mode="lines+markers", line=dict(color=color, width=2.6),
                marker=dict(size=6),
                hovertemplate=f"%{{y:,.0f}} MW<extra>{name}</extra>",
            )
        )
    _apply_ntpc_layout(
        fig,
        "RE Capacity Trajectory (MW)",
        "Solar 9.2x  •  Wind 5.5x  •  Hydro +750 MW in FY26",
        height=380,
        y_title="MW",
    )
    fig.update_yaxes(rangemode="tozero", tickformat=",.0f")
    return fig


def plot_re_cuf_trend(re_df):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=re_df["financial_year"], y=re_df["solar_cuf_pct"],
            name="Solar CUF (%)", mode="lines+markers",
            line=dict(color=AMBER, width=2.6), marker=dict(size=6.5),
            hovertemplate="%{y:.2f}%<extra>Solar CUF</extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=re_df["financial_year"], y=re_df["wind_cuf_pct"],
            name="Wind CUF (%)", mode="lines+markers",
            line=dict(color=GREEN, width=2.6), marker=dict(size=6.5),
            hovertemplate="%{y:.2f}%<extra>Wind CUF</extra>",
        )
    )
    _apply_ntpc_layout(
        fig,
        "Solar vs. Wind CUF Trend (%)",
        "FY25 wind dip reflects 2.8x mid-year capacity addition (213 → 596 MW)",
        height=360,
        y_title="CUF (%)",
    )
    fig.update_yaxes(range=[0, 28])
    return fig


def plot_plant_capacity(plants_df):
    top = plants_df.sort_values("commissioned_capacity_mw", ascending=False).head(15)
    region_colors = {
        "Western": NAVY,
        "Eastern": TEAL,
        "Northern": GREEN,
        "Southern": SKY,
        "International": AMBER,
        "North-Eastern": SLATE,
    }
    fig = px.bar(
        top.iloc[::-1],
        x="commissioned_capacity_mw",
        y="station_name",
        color="region",
        orientation="h",
        color_discrete_map=region_colors,
        text=top.iloc[::-1]["commissioned_capacity_mw"].map(lambda v: f"{v:,.0f}"),
        labels={"commissioned_capacity_mw": "MW", "station_name": "", "region": "Region"},
    )
    fig.update_traces(
        textposition="outside",
        textfont=dict(size=9.5, color=NAVY_DARK),
        hovertemplate="<b>%{y}</b>: %{x:,.0f} MW<extra></extra>",
    )
    max_x = float(top["commissioned_capacity_mw"].max()) * 1.22 if len(top) else 5500
    _apply_ntpc_layout(
        fig,
        "Top 15 Coal Stations by Capacity (MW)",
        "Official commissioned capacity (Actual Reported)",
        height=440,
        x_title="Commissioned Capacity (MW)",
        hovermode="closest",
        legend_y=-0.16,
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID, griddash="dot", range=[0, max_x], tickformat=",.0f")
    fig.update_yaxes(showgrid=False)
    return fig


def plot_region_donut(plants_df):
    reg = plants_df.groupby("region", as_index=False)["commissioned_capacity_mw"].sum().sort_values("commissioned_capacity_mw", ascending=False)
    total_mw = float(reg["commissioned_capacity_mw"].sum())
    fig = go.Figure(
        data=[
            go.Pie(
                labels=reg["region"],
                values=reg["commissioned_capacity_mw"],
                hole=0.60,
                marker=dict(
                    colors=[NAVY, TEAL, GREEN, SKY, AMBER, SLATE],
                    line=dict(color="#FFFFFF", width=2),
                ),
                textinfo="percent",
                textfont=dict(size=10.5, color="#FFFFFF", family=FONT_FAMILY),
                hovertemplate="<b>%{label}</b>: %{value:,.0f} MW (%{percent})<extra></extra>",
                sort=False,
            )
        ]
    )
    _apply_ntpc_layout(
        fig,
        "Coal Capacity by Region (MW)",
        "Regional distribution of filtered fleet",
        height=440,
        hovermode="closest",
        legend_y=-0.10,
    )
    fig.update_layout(
        margin=dict(l=12, r=12, t=68, b=50),
        annotations=[
            dict(
                text=f"<b style='font-size:17px;color:{NAVY_DARK};'>{total_mw:,.0f}</b><br><span style='font-size:10px;color:{SLATE};'>MW</span>",
                x=0.5, y=0.5, font=dict(family=FONT_FAMILY), showarrow=False,
            )
        ],
    )
    return fig


def plot_plant_plf_bar(ps_yr, yr_sel: str):
    df = ps_yr.sort_values("plf_pct", ascending=True)
    fig = px.bar(
        df,
        x="plf_pct",
        y="station_name",
        color="station_tier",
        orientation="h",
        color_discrete_map={"Pithead Super Thermal": NAVY, "Regional Thermal": TEAL},
        text=df["plf_pct"].map(lambda v: f"{v:.1f}%"),
        labels={"plf_pct": "PLF (%)", "station_name": "", "station_tier": "Tier"},
    )
    fig.update_traces(
        textposition="outside",
        textfont=dict(size=9.5, color=NAVY_DARK),
        hovertemplate="<b>%{y}</b>: %{x:.2f}% PLF<extra></extra>",
    )
    _apply_ntpc_layout(
        fig,
        f"Illustrative Sample PLF (%) — {yr_sel}",
        "Pithead vs. Regional thermal tiers (calibrated sample)",
        height=440,
        x_title="PLF (%)",
        hovermode="closest",
        legend_y=-0.16,
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID, griddash="dot", range=[0, 108])
    fig.update_yaxes(showgrid=False)
    return fig
