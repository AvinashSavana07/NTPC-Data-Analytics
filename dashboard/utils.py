"""
Data loading and KPI helper utilities for the NTPC Streamlit Dashboard.
"""
import pathlib
import sqlite3
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROC = ROOT / "data" / "processed"
DB_PATH = ROOT / "sql" / "ntpc_analytics.db"


def load_all_datasets() -> dict:
    """Load cleaned CSV datasets into a dictionary of DataFrames."""
    return {
        "financials": pd.read_csv(PROC / "ntpc_financials_clean.csv"),
        "generation": pd.read_csv(PROC / "ntpc_generation_clean.csv"),
        "renewable": pd.read_csv(PROC / "ntpc_renewable_clean.csv"),
        "operational": pd.read_csv(PROC / "ntpc_operational_kpis_clean.csv"),
        "fuel": pd.read_csv(PROC / "ntpc_fuel_clean.csv"),
        "plants": pd.read_csv(PROC / "ntpc_plants_clean.csv"),
        "plant_sample": pd.read_csv(PROC / "plant_performance_clean.csv"),
    }


def run_sql_query(query: str) -> pd.DataFrame:
    """Execute a read-only SQL query against the SQLite warehouse."""
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn)


def compute_cagr(start_val: float, end_val: float, periods: int) -> float:
    if start_val <= 0 or end_val <= 0 or periods <= 0:
        return 0.0
    return round(((end_val / start_val) ** (1.0 / periods) - 1.0) * 100.0, 2)


def format_crore(val: float) -> str:
    return f"₹{val:,.0f} Cr"
