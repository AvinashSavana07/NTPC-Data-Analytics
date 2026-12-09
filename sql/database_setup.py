"""
NTPC Power Generation & Business Performance Analytics
SQLite Database Setup Script
"""
import pathlib
import sqlite3
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "sql" / "ntpc_analytics.db"
SCHEMA_PATH = ROOT / "sql" / "schema.sql"
PROC = ROOT / "data" / "processed"


def build_database():
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    # Load calendar
    pd.read_csv(PROC / "calendar_dim.csv").to_sql("calendar", conn, if_exists="append", index=False)

    # Load financials
    fin = pd.read_csv(PROC / "ntpc_financials_clean.csv")
    fin_cols = [
        "financial_year", "fy_end_year", "revenue_cr", "operating_profit_cr",
        "operating_expenses_cr", "net_profit_cr", "net_worth_cr", "fixed_assets_cr",
        "total_debt_cr", "group_pat_ar_cr", "group_ebitda_ar_cr", "dividend_per_share_inr",
        "ebitda_margin_pct", "net_profit_margin_pct", "roe_pct", "debt_to_equity",
        "revenue_yoy_pct", "ebitda_yoy_pct", "net_profit_yoy_pct", "asset_turnover",
        "data_type", "source_url"
    ]
    fin[fin_cols].to_sql("ntpc_financials", conn, if_exists="append", index=False)

    # Load installed_capacity & power_generation
    cg = pd.read_csv(PROC / "ntpc_generation_clean.csv")
    cap_cols = [
        "financial_year", "fy_end_year", "total_capacity_mw", "thermal_capacity_mw",
        "coal_capacity_mw", "gas_capacity_mw", "renewable_capacity_mw", "hydro_capacity_mw",
        "small_hydro_capacity_mw", "wind_capacity_mw", "solar_capacity_mw",
        "renewable_cap_share_pct", "thermal_cap_share_pct", "capacity_yoy_pct", "data_type"
    ]
    cg[cap_cols].to_sql("installed_capacity", conn, if_exists="append", index=False)

    gen_cols = [
        "financial_year", "fy_end_year", "total_gross_gen_mu", "total_net_gen_mu",
        "total_gross_gen_bu", "total_net_gen_bu", "thermal_gen_mu", "coal_gen_mu",
        "gas_gen_mu", "renewable_gen_mu", "aux_consumption_pct", "renewable_gen_share_pct",
        "thermal_gen_share_pct", "implied_fleet_utilization_pct", "generation_yoy_pct", "data_type"
    ]
    cg[gen_cols].to_sql("power_generation", conn, if_exists="append", index=False)

    # Load renewable_energy
    pd.read_csv(PROC / "ntpc_renewable_clean.csv").to_sql("renewable_energy", conn, if_exists="append", index=False)

    # Load operational_kpis
    ops = pd.read_csv(PROC / "ntpc_operational_kpis_clean.csv")
    ops_cols = [
        "financial_year", "fy_end_year", "ntpc_coal_plf_pct", "all_india_coal_plf_pct",
        "plf_spread_vs_india_pct", "coal_paf_pct", "trade_receivables_days",
        "group_employees", "men_employees", "women_employees", "women_workforce_pct",
        "biomass_cofired_lakh_mt", "data_type"
    ]
    ops[ops_cols].to_sql("operational_kpis", conn, if_exists="append", index=False)

    # Load fuel_consumption
    fuel = pd.read_csv(PROC / "ntpc_fuel_clean.csv")
    fuel_cols = [
        "financial_year", "fy_end_year", "domestic_acq_mmt", "captive_and_others_mmt",
        "imported_coal_mmt", "total_coal_receipt_mmt", "captive_mine_production_mmt",
        "captive_share_pct", "imported_share_pct", "captive_prod_yoy_pct", "data_type"
    ]
    fuel[fuel_cols].to_sql("fuel_consumption", conn, if_exists="append", index=False)

    # Load plant_details
    pd.read_csv(PROC / "ntpc_plants_clean.csv").to_sql("plant_details", conn, if_exists="append", index=False)

    # Load plant_performance_sample
    pd.read_csv(PROC / "plant_performance_clean.csv").to_sql("plant_performance_sample", conn, if_exists="append", index=False)

    conn.commit()
    tables = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")]
    print(f"Database built at {DB_PATH} with {len(tables)} tables:")
    for t in tables:
        cnt = conn.execute(f"SELECT COUNT(*) FROM {t};").fetchone()[0]
        print(f"  - {t}: {cnt} rows")
    conn.close()


if __name__ == "__main__":
    build_database()
