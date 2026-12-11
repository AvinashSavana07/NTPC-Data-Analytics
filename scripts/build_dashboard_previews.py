"""Build the five-page, data-backed NTPC dashboard preview PDF and page images."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch, Rectangle
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
SCREENSHOTS = ROOT / "screenshots"
POWERBI = ROOT / "powerbi"

NAVY = "#0B2C50"
BLUE = "#0B3D91"
TEAL = "#008080"
AMBER = "#D97706"
GREEN = "#15803D"
SKY = "#0284C7"
SLATE = "#64748B"
INK = "#10233F"
MUTED = "#65758B"
GRID = "#E7EDF4"
CANVAS = "#F2F5F9"
WHITE = "#FFFFFF"
PALETTE = [BLUE, TEAL, AMBER, GREEN, SKY, SLATE]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "text.color": INK,
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
})


def load_data():
    return {
        "financials": pd.read_csv(PROCESSED / "ntpc_financials_clean.csv"),
        "generation": pd.read_csv(PROCESSED / "ntpc_generation_clean.csv"),
        "renewable": pd.read_csv(PROCESSED / "ntpc_renewable_clean.csv"),
        "operational": pd.read_csv(PROCESSED / "ntpc_operational_kpis_clean.csv"),
        "fuel": pd.read_csv(PROCESSED / "ntpc_fuel_clean.csv"),
        "plants": pd.read_csv(PROCESSED / "ntpc_plants_clean.csv"),
        "sample": pd.read_csv(PROCESSED / "plant_performance_clean.csv"),
    }


def crore(value):
    return f"₹{value:,.0f} Cr"


def gw(value):
    return f"{value / 1000:,.2f} GW"


def pct_change(frame, column):
    if len(frame) < 2 or frame.iloc[-2][column] == 0:
        return None
    return (frame.iloc[-1][column] / frame.iloc[-2][column] - 1) * 100


def base_page(title, subtitle, page_num):
    fig = plt.figure(figsize=(16, 9), dpi=120, facecolor=CANVAS)
    fig.add_artist(Rectangle((0, 0.87), 1, 0.13, transform=fig.transFigure, color=NAVY, zorder=0))
    fig.text(0.055, 0.968, "NTPC  /  GRID INTELLIGENCE", color="#8BD4D0", fontsize=8, fontweight="bold", va="top", ha="left")
    fig.text(0.055, 0.938, title, color=WHITE, fontsize=21, fontweight="bold", va="top", ha="left")
    fig.text(0.055, 0.892, subtitle, color="#C9D7E6", fontsize=9, va="bottom", ha="left")
    fig.text(0.945, 0.943, f"{page_num:02d}  /  05", color=WHITE, fontsize=10, fontweight="bold", va="center", ha="right")
    fig.text(0.055, 0.026, "Source: NTPC annual reports, Sustainability Data Trends and official coal station register", color=MUTED, fontsize=7, va="center")
    fig.text(0.945, 0.026, "DATA-BACKED PORTFOLIO PREVIEW", color=MUTED, fontsize=7, va="center", ha="right")
    return fig


def add_kpis(fig, items):
    x0, gap, y, h = 0.055, 0.014, 0.69, 0.14
    w = (0.89 - 3 * gap) / 4
    for i, (label, value, note, color) in enumerate(items):
        x = x0 + i * (w + gap)
        fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.005,rounding_size=0.012", transform=fig.transFigure, facecolor=WHITE, edgecolor="#DFE7F0", linewidth=0.8))
        fig.patches.append(Rectangle((x, y + h - 0.006), w, 0.006, transform=fig.transFigure, color=color))
        fig.text(x + 0.015, y + h - 0.026, label.upper(), color=MUTED, fontsize=7, fontweight="bold", va="top")
        fig.text(x + 0.015, y + 0.058, value, color=INK, fontsize=16, fontweight="bold", va="center")
        fig.text(x + 0.015, y + 0.021, note, color=MUTED, fontsize=7, va="center")


def panel(fig, x, y, w, h, title, subtitle=""):
    bg = fig.add_axes([x, y, w, h], zorder=0)
    bg.set_axis_off()
    bg.patch.set_visible(False)
    bg.add_patch(FancyBboxPatch((0.005, 0.01), 0.99, 0.98, boxstyle="round,pad=0.005,rounding_size=0.045", transform=bg.transAxes, facecolor=WHITE, edgecolor="#DFE7F0", linewidth=0.8))
    fig.text(x + 0.016, y + h - 0.029, title, color=INK, fontsize=10, fontweight="bold", va="top")
    if subtitle:
        fig.text(x + 0.016, y + h - 0.053, subtitle, color=MUTED, fontsize=7, va="top")
    ax = fig.add_axes([x + 0.035, y + 0.035, w - 0.07, h - 0.105], zorder=2)
    ax.set_facecolor("none")
    for side in ["top", "right", "left", "bottom"]:
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="both", colors=MUTED, length=0, pad=4)
    ax.grid(axis="y", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)
    return ax


def panel_axes(fig, items):
    return [panel(fig, *item) for item in items]


def finish(fig, path):
    fig.savefig(path, dpi=120, facecolor=CANVAS, bbox_inches=None)
    plt.close(fig)


def page_overview(d):
    f = d["financials"]
    g = d["generation"]
    r = d["renewable"]
    f26, g26 = f.iloc[-1], g.iloc[-1]
    f_yoy = pct_change(f, "revenue_cr")
    g_yoy = pct_change(g, "total_gross_gen_bu")
    fig = base_page("Executive overview", "Financial scale, operating output and current capacity mix | FY2016-FY2026", 1)
    add_kpis(fig, [
        ("Installed capacity", gw(g26.total_capacity_mw), f"{g26.capacity_yoy_pct:+.1f}% vs prior year", BLUE),
        ("Gross generation", f"{g26.total_gross_gen_bu:.1f} BU", f"{g_yoy:+.1f}% vs prior year", TEAL),
        ("Consolidated revenue", crore(f26.revenue_cr), f"{f_yoy:+.1f}% vs prior year", AMBER),
        ("Renewables in capacity", f"{g26.renewable_cap_share_pct:.2f}%", f"{g26.renewable_gen_share_pct:.2f}% of generation", GREEN),
    ])
    ax_rev = panel(fig, 0.055, 0.37, 0.43, 0.28, "Earnings growth", "Revenue and attributable net profit | INR crore")
    years = f.financial_year.tolist()
    ax_rev.bar(years, f.revenue_cr / 1000, color=BLUE, width=0.58, label="Revenue (₹000 Cr)")
    ax_rev.set_ylabel("Revenue | ₹000 Cr")
    ax_rev.tick_params(axis="x", rotation=35)
    ax_rev.set_xticks(range(len(years)), years, rotation=35, ha="right")
    ax_pat = ax_rev.twinx()
    ax_pat.plot(years, f.net_profit_cr / 1000, color=AMBER, marker="o", linewidth=2.2, markersize=4, label="Net profit (₹000 Cr)")
    ax_pat.set_ylabel("Net profit | ₹000 Cr")
    ax_pat.grid(False)
    lines, labels = ax_rev.get_legend_handles_labels()
    lines2, labels2 = ax_pat.get_legend_handles_labels()
    ax_rev.legend(lines + lines2, labels + labels2, frameon=False, fontsize=7, loc="upper left", ncol=2)

    ax_mix = panel(fig, 0.505, 0.37, 0.44, 0.28, "Installed capacity mix", f"{g26.financial_year} | group capacity")
    mix_labels = ["Coal", "Gas", "Solar", "Hydro", "Wind"]
    mix_values = [g26.coal_capacity_mw, g26.gas_capacity_mw, g26.solar_capacity_mw, g26.hydro_capacity_mw + g26.small_hydro_capacity_mw, g26.wind_capacity_mw]
    ax_mix.pie(mix_values, labels=None, colors=[BLUE, SLATE, AMBER, SKY, GREEN], startangle=90, counterclock=False, wedgeprops={"width": 0.36, "edgecolor": WHITE, "linewidth": 2})
    ax_mix.text(0, 0, f"{g26.total_capacity_mw/1000:.1f}\nGW", ha="center", va="center", color=INK, fontsize=13, fontweight="bold")
    ax_mix.axis("equal")
    percentages = [value / sum(mix_values) * 100 for value in mix_values]
    legend = "   ".join(f"{label} {share:.0f}%" for label, share in zip(mix_labels, percentages))
    fig.text(0.525, 0.385, legend, color=MUTED, fontsize=6.5, ha="left")

    ax_gen = panel(fig, 0.055, 0.08, 0.89, 0.25, "Power delivered", "Gross generation and energy sent out | billion units")
    ax_gen.plot(g.financial_year, g.total_gross_gen_bu, color=BLUE, marker="o", linewidth=2.4, label="Gross generation")
    ax_gen.plot(g.financial_year, g.total_net_gen_bu, color=TEAL, marker="o", linewidth=2, linestyle="--", label="Net generation")
    ax_gen.set_ylabel("BU")
    ax_gen.legend(frameon=False, fontsize=8, ncol=2)
    ax_gen.set_xticks(range(len(g)), g.financial_year)
    return fig


def page_generation(d):
    g = d["generation"]
    ops = d["operational"].loc[d["operational"]["fy_end_year"] >= 2021].dropna(subset=["ntpc_coal_plf_pct", "all_india_coal_plf_pct"])
    g26, o26 = g.iloc[-1], ops.iloc[-1]
    fig = base_page("Power generation", "Generation mix, delivered output and coal fleet utilization | FY2021-FY2026", 2)
    spread = o26.ntpc_coal_plf_pct - o26.all_india_coal_plf_pct
    add_kpis(fig, [
        ("Gross generation", f"{g26.total_gross_gen_bu:.1f} BU", f"{g26.generation_yoy_pct:+.1f}% vs prior year", BLUE),
        ("Net generation", f"{g26.total_net_gen_bu:.1f} BU", f"{g26.aux_consumption_pct:.2f}% auxiliary use", TEAL),
        ("Renewable generation", f"{g26.renewable_gen_mu/1000:.2f} BU", f"{g26.re_generation_yoy_pct:+.1f}% vs prior year", GREEN),
        ("Coal fleet PLF", f"{o26.ntpc_coal_plf_pct:.2f}%", f"+{spread:.2f} pp vs all-India", AMBER),
    ])
    ax_mix = panel(fig, 0.055, 0.37, 0.43, 0.28, "Gross generation by source", "BU | annual group generation")
    x = np.arange(len(g))
    coal, gas, re = g.coal_gen_mu / 1000, g.gas_gen_mu / 1000, g.renewable_gen_mu / 1000
    ax_mix.bar(x, coal, color=BLUE, label="Coal")
    ax_mix.bar(x, gas, bottom=coal, color=SLATE, label="Gas")
    ax_mix.bar(x, re, bottom=coal + gas, color=GREEN, label="Renewables")
    ax_mix.set_xticks(x, g.financial_year)
    ax_mix.tick_params(axis="x", rotation=30)
    ax_mix.set_ylabel("BU")
    ax_mix.legend(frameon=False, fontsize=7, ncol=3)

    ax_plf = panel(fig, 0.505, 0.37, 0.44, 0.28, "Coal fleet utilization", "NTPC vs all-India PLF | percent")
    x = np.arange(len(ops))
    width = 0.34
    ax_plf.bar(x - width / 2, ops.ntpc_coal_plf_pct, width, color=BLUE, label="NTPC")
    ax_plf.bar(x + width / 2, ops.all_india_coal_plf_pct, width, color="#AFC1D1", label="All-India")
    ax_plf.set_ylim(50, 90)
    ax_plf.set_xticks(x, ops.financial_year)
    ax_plf.tick_params(axis="x", rotation=30)
    ax_plf.set_ylabel("PLF | %")
    ax_plf.legend(frameon=False, fontsize=7, ncol=2)

    ax_cap = panel(fig, 0.055, 0.08, 0.43, 0.25, "Installed capacity mix", "MW")
    series = [("Coal", "coal_capacity_mw", BLUE), ("Gas", "gas_capacity_mw", SLATE), ("Solar", "solar_capacity_mw", AMBER), ("Hydro", "hydro_capacity_mw", SKY), ("Wind", "wind_capacity_mw", GREEN)]
    bottom = np.zeros(len(g))
    for label, col, color in series:
        vals = g[col].to_numpy()
        ax_cap.bar(g.financial_year, vals, bottom=bottom, color=color, label=label)
        bottom += vals
    ax_cap.tick_params(axis="x", rotation=30)
    ax_cap.set_ylabel("MW")
    ax_cap.legend(frameon=False, fontsize=7, ncol=5, loc="upper left")

    ax_trend = panel(fig, 0.505, 0.08, 0.44, 0.25, "Generation and energy sent out", "BU")
    ax_trend.plot(g.financial_year, g.total_gross_gen_bu, marker="o", color=BLUE, linewidth=2.4, label="Gross")
    ax_trend.plot(g.financial_year, g.total_net_gen_bu, marker="o", color=TEAL, linewidth=2, linestyle="--", label="Net")
    ax_trend.set_ylabel("BU")
    ax_trend.legend(frameon=False, fontsize=7, ncol=2)
    return fig


def page_financials(d):
    f = d["financials"]
    f26 = f.iloc[-1]
    rev_cagr = ((f26.revenue_cr / f.iloc[0].revenue_cr) ** (1 / (len(f) - 1)) - 1) * 100
    fig = base_page("Financial performance", "Earnings quality, margin expansion and balance sheet discipline | FY2016-FY2026", 3)
    add_kpis(fig, [
        ("FY2026 revenue", crore(f26.revenue_cr), f"{f26.revenue_yoy_pct:+.1f}% YoY", BLUE),
        ("FY2026 net profit", crore(f26.net_profit_cr), f"{f26.net_profit_yoy_pct:+.1f}% YoY", TEAL),
        ("EBITDA margin", f"{f26.ebitda_margin_pct:.2f}%", "FY2026", AMBER),
        ("Debt to equity", f"{f26.debt_to_equity:.2f}x", f"{rev_cagr:.2f}% revenue CAGR since FY2016", GREEN),
    ])
    ax_rev = panel(fig, 0.055, 0.37, 0.43, 0.28, "Revenue and net profit", "INR crore | annual reported results")
    x = np.arange(len(f))
    ax_rev.bar(x, f.revenue_cr / 1000, color=BLUE, label="Revenue | ₹000 Cr")
    ax_rev.set_xticks(x, f.financial_year, rotation=45, ha="right")
    ax_rev.set_ylabel("Revenue | ₹000 Cr")
    ax_pat = ax_rev.twinx()
    ax_pat.plot(x, f.net_profit_cr / 1000, color=AMBER, marker="o", linewidth=2.1, label="Net profit | ₹000 Cr")
    ax_pat.set_ylabel("Net profit | ₹000 Cr")
    ax_pat.grid(False)
    lines, labels = ax_rev.get_legend_handles_labels()
    lines2, labels2 = ax_pat.get_legend_handles_labels()
    ax_rev.legend(lines + lines2, labels + labels2, frameon=False, fontsize=7, loc="upper left", ncol=2)

    ax_margin = panel(fig, 0.505, 0.37, 0.44, 0.28, "Profitability trend", "Percent")
    for name, col, color in [("EBITDA margin", "ebitda_margin_pct", BLUE), ("Net profit margin", "net_profit_margin_pct", GREEN), ("ROE", "roe_pct", AMBER)]:
        ax_margin.plot(f.financial_year, f[col], marker="o", markersize=3, linewidth=2, color=color, label=name)
    ax_margin.set_xticks(range(len(f)), f.financial_year, rotation=45, ha="right")
    ax_margin.set_ylabel("%")
    ax_margin.legend(frameon=False, fontsize=7, ncol=3, loc="upper left")

    ax_debt = panel(fig, 0.055, 0.08, 0.34, 0.25, "Capital structure", "Debt to equity | times")
    ax_debt.plot(f.financial_year, f.debt_to_equity, color=TEAL, marker="o", linewidth=2.5)
    ax_debt.set_xticks(range(len(f)), f.financial_year, rotation=45, ha="right")
    ax_debt.set_ylabel("x")
    ax_debt.set_ylim(0, max(2.0, f.debt_to_equity.max() * 1.15))

    ax_table = panel(fig, 0.415, 0.08, 0.53, 0.25, "Selected annual results", "Reported and calculated values")
    ax_table.axis("off")
    idx = sorted(set([0, min(4, len(f) - 1), len(f) - 2, len(f) - 1]))
    subset = f.iloc[idx]
    table_data = [[r.financial_year, f"{r.revenue_cr/1000:,.1f}", f"{r.net_profit_cr/1000:,.1f}", f"{r.ebitda_margin_pct:.1f}%", f"{r.debt_to_equity:.2f}x"] for _, r in subset.iterrows()]
    tbl = ax_table.table(cellText=table_data, colLabels=["FY", "Revenue\n₹000 Cr", "PAT\n₹000 Cr", "EBITDA\nmargin", "Debt /\nequity"], cellLoc="center", colLoc="center", loc="center", bbox=[0, 0.02, 1, 0.95])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(7)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor("#E3EAF1")
        if r == 0:
            cell.set_facecolor(NAVY)
            cell.get_text().set_color(WHITE)
            cell.get_text().set_fontweight("bold")
        else:
            cell.set_facecolor(WHITE if r % 2 else "#F6F8FB")
            cell.get_text().set_color(INK)
    return fig


def page_renewables(d):
    r = d["renewable"]
    r26 = r.iloc[-1]
    progress = r26.renewable_capacity_mw / 60000 * 100
    rem = 60 - r26.renewable_capacity_mw / 1000
    fig = base_page("Renewable energy", "Capacity buildout, output by technology and progress toward 60 GW by 2032", 4)
    add_kpis(fig, [
        ("Renewable capacity", gw(r26.renewable_capacity_mw), f"{r26.re_capacity_yoy_pct:+.1f}% vs prior year", GREEN),
        ("Solar capacity", gw(r26.solar_capacity_mw), f"{r26.solar_share_of_re_cap_pct:.1f}% of renewables", AMBER),
        ("Renewable generation", f"{r26.renewable_gen_mu/1000:.2f} BU", f"{r26.re_generation_yoy_pct:+.1f}% vs prior year", TEAL),
        ("60 GW target progress", f"{progress:.1f}%", f"{rem:.2f} GW remaining", BLUE),
    ])
    ax_cap = panel(fig, 0.055, 0.37, 0.43, 0.28, "Renewable capacity buildout", "GW by technology")
    for name, col, color in [("Solar", "solar_capacity_mw", AMBER), ("Wind", "wind_capacity_mw", GREEN), ("Hydro", "hydro_capacity_mw", SKY)]:
        ax_cap.plot(r.financial_year, r[col] / 1000, marker="o", markersize=4, linewidth=2.2, color=color, label=name)
    ax_cap.set_xticks(range(len(r)), r.financial_year, rotation=30)
    ax_cap.set_ylabel("GW")
    ax_cap.legend(frameon=False, fontsize=7, ncol=3)

    ax_gen = panel(fig, 0.505, 0.37, 0.44, 0.28, "Renewable generation", "BU by technology")
    x = np.arange(len(r))
    solar, wind, hydro = r.solar_gen_mu / 1000, r.wind_gen_mu / 1000, r.hydro_gen_mu / 1000
    ax_gen.bar(x, solar, color=AMBER, label="Solar")
    ax_gen.bar(x, wind, bottom=solar, color=GREEN, label="Wind")
    ax_gen.bar(x, hydro, bottom=solar + wind, color=SKY, label="Hydro")
    ax_gen.set_xticks(x, r.financial_year, rotation=30)
    ax_gen.set_ylabel("BU")
    ax_gen.legend(frameon=False, fontsize=7, ncol=3)

    ax_total = panel(fig, 0.055, 0.08, 0.54, 0.25, "Renewables in the group portfolio", "Capacity share and generation share | percent")
    ax_total.plot(r.financial_year, r.renewable_cap_share_pct, marker="o", linewidth=2.4, color=BLUE, label="Capacity share")
    ax_total.plot(r.financial_year, r.renewable_gen_share_pct, marker="o", linewidth=2.4, color=TEAL, label="Generation share")
    ax_total.set_xticks(range(len(r)), r.financial_year, rotation=30)
    ax_total.set_ylabel("%")
    ax_total.legend(frameon=False, fontsize=7, ncol=2)

    ax_target = panel(fig, 0.615, 0.08, 0.33, 0.25, "Toward the 2032 ambition", f"{r26.financial_year} renewable capacity vs 60 GW")
    ax_target.barh([0], [60], color="#E5EBF1", height=0.28)
    ax_target.barh([0], [r26.renewable_capacity_mw / 1000], color=GREEN, height=0.28)
    ax_target.set_xlim(0, 60)
    ax_target.set_yticks([])
    ax_target.set_xlabel("GW")
    ax_target.text(r26.renewable_capacity_mw / 2000, 0, f"{r26.renewable_capacity_mw/1000:.2f} GW", ha="center", va="center", color=WHITE, fontsize=8, fontweight="bold")
    ax_target.text(59, 0.27, "60 GW", ha="right", color=MUTED, fontsize=7)
    return fig


def page_coal_fleet(d):
    plants = d["plants"]
    sample = d["sample"]
    total = plants.commissioned_capacity_mw.sum()
    largest = plants.sort_values("commissioned_capacity_mw", ascending=False).iloc[0]
    year = int(sample.fy_end_year.max())
    s = sample.loc[sample.fy_end_year == year].sort_values("plf_pct", ascending=True)
    region = plants.groupby("region").commissioned_capacity_mw.sum().sort_values()
    fig = base_page("Coal fleet", "Official station capacity and regional footprint | sample station PLF is illustrative", 5)
    add_kpis(fig, [
        ("Official coal stations", f"{len(plants)}", "NTPC and JV / subsidiary roster", BLUE),
        ("Commissioned capacity", f"{total:,.0f} MW", f"{total/1000:.2f} GW", TEAL),
        ("Largest station", largest.station_name, f"{largest.commissioned_capacity_mw:,.0f} MW | {largest.state}", AMBER),
        ("Regions represented", f"{plants.region.nunique()}", "Official station register", GREEN),
    ])
    ax_top = panel(fig, 0.055, 0.37, 0.54, 0.28, "Largest coal stations", "Commissioned capacity | MW")
    top = plants.nlargest(12, "commissioned_capacity_mw").sort_values("commissioned_capacity_mw")
    ax_top.barh(top.station_name, top.commissioned_capacity_mw, color=BLUE)
    ax_top.set_xlabel("MW")
    ax_top.tick_params(axis="y", labelsize=7)

    ax_region = panel(fig, 0.615, 0.37, 0.33, 0.28, "Regional footprint", "Commissioned capacity | MW")
    ax_region.barh(region.index, region.values, color=[NAVY, BLUE, TEAL, SKY, AMBER][: len(region)])
    ax_region.set_xlabel("MW")
    ax_region.tick_params(axis="y", labelsize=8)

    ax_sample = panel(fig, 0.055, 0.08, 0.54, 0.25, "Illustrative station PLF sample", f"{year} | demonstration values, not official plant results")
    ax_sample.barh(s.station_name, s.plf_pct, color=TEAL)
    ax_sample.set_xlim(0, 100)
    ax_sample.set_xlabel("Illustrative PLF | %")
    ax_sample.tick_params(axis="y", labelsize=6)

    ax_note = panel(fig, 0.615, 0.08, 0.33, 0.25, "Data integrity", "How to read this page")
    ax_note.axis("off")
    notes = [
        ("ACTUAL REPORTED", "Station names, states and commissioned capacities follow the NTPC coal station register."),
        ("ILLUSTRATIVE SAMPLE", "Plant-level annual PLF values are synthetic examples calibrated to fleet results."),
        ("REPORTED BENCHMARK", "Use the Power Generation page for NTPC and all-India fleet PLF."),
    ]
    ypos = 0.86
    for label, desc in notes:
        ax_note.text(0.02, ypos, label, color=TEAL if label == "ACTUAL REPORTED" else AMBER, fontweight="bold", fontsize=7, va="top", transform=ax_note.transAxes)
        ax_note.text(0.02, ypos - 0.08, desc, color=MUTED, fontsize=7, va="top", wrap=True, transform=ax_note.transAxes)
        ypos -= 0.29
    return fig


def main():
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    POWERBI.mkdir(parents=True, exist_ok=True)
    d = load_data()
    pages = [
        page_overview(d),
        page_generation(d),
        page_financials(d),
        page_renewables(d),
        page_coal_fleet(d),
    ]
    names = [
        "pbi_01_executive_overview.png",
        "pbi_02_power_generation.png",
        "pbi_03_financial_performance.png",
        "pbi_04_renewable_energy.png",
        "pbi_05_plant_performance.png",
    ]
    images = []
    for fig, name in zip(pages, names):
        path = SCREENSHOTS / name
        finish(fig, path)
        images.append(path)

    pdf_path = POWERBI / "NTPC_Dashboard.pdf"
    page_width, page_height = 960, 540
    pdf = canvas.Canvas(str(pdf_path), pagesize=(page_width, page_height), pageCompression=1)
    for path in images:
        pdf.drawImage(ImageReader(str(path)), 0, 0, width=page_width, height=page_height, preserveAspectRatio=False, mask="auto")
        pdf.showPage()
    pdf.setTitle("NTPC Grid Intelligence - Dashboard Preview")
    pdf.setAuthor("NTPC Data Analytics Project")
    pdf.save()
    print(f"Wrote {pdf_path}")
    for path in images:
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
