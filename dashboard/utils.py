"""Shared data loading and formatting helpers for the NTPC dashboard."""

import pathlib
import sqlite3

import pandas as pd


ROOT = pathlib.Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"
DB_PATH = ROOT / "sql" / "ntpc_analytics.db"

DATASETS = {
    "financials": "ntpc_financials_clean.csv",
    "generation": "ntpc_generation_clean.csv",
    "renewable": "ntpc_renewable_clean.csv",
    "operational": "ntpc_operational_kpis_clean.csv",
    "fuel": "ntpc_fuel_clean.csv",
    "plants": "ntpc_plants_clean.csv",
    "plant_sample": "plant_performance_clean.csv",
}


def load_all_datasets() -> dict:
    """Load the cleaned project tables from ``data/processed``."""
    return {name: pd.read_csv(PROCESSED / filename) for name, filename in DATASETS.items()}


def run_sql_query(query: str) -> pd.DataFrame:
    """Execute a query against the local SQLite analytics database."""
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn)


def latest_row(frame: pd.DataFrame):
    """Return the last year in a filtered frame, or ``None`` when it is empty."""
    if frame is None or frame.empty:
        return None
    if "fy_end_year" in frame:
        frame = frame.sort_values("fy_end_year")
    return frame.iloc[-1]


def compute_cagr(start_val: float, end_val: float, periods: int) -> float:
    if pd.isna(start_val) or pd.isna(end_val) or start_val <= 0 or end_val <= 0 or periods <= 0:
        return 0.0
    return round(((end_val / start_val) ** (1.0 / periods) - 1.0) * 100.0, 2)


def format_crore(value) -> str:
    if value is None or pd.isna(value):
        return "—"
    return f"₹{value:,.0f} Cr"


def format_gw(value) -> str:
    if value is None or pd.isna(value):
        return "—"
    return f"{value / 1000:,.2f} GW"
