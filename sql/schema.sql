-- NTPC Power Generation & Business Performance Analytics
-- Relational Database Schema (SQLite 3)

DROP TABLE IF EXISTS plant_performance_sample;
DROP TABLE IF EXISTS plant_details;
DROP TABLE IF EXISTS fuel_consumption;
DROP TABLE IF EXISTS renewable_energy;
DROP TABLE IF EXISTS power_generation;
DROP TABLE IF EXISTS installed_capacity;
DROP TABLE IF EXISTS operational_kpis;
DROP TABLE IF EXISTS ntpc_financials;
DROP TABLE IF EXISTS calendar;

CREATE TABLE calendar (
    financial_year TEXT PRIMARY KEY,
    fy_end_year INTEGER NOT NULL UNIQUE,
    fy_start_date TEXT NOT NULL,
    fy_end_date TEXT NOT NULL,
    period_label TEXT NOT NULL,
    is_post_covid INTEGER NOT NULL
);

CREATE TABLE ntpc_financials (
    financial_year TEXT PRIMARY KEY REFERENCES calendar(financial_year),
    fy_end_year INTEGER NOT NULL,
    revenue_cr REAL NOT NULL,
    operating_profit_cr REAL NOT NULL,
    operating_expenses_cr REAL NOT NULL,
    net_profit_cr REAL NOT NULL,
    net_worth_cr REAL NOT NULL,
    fixed_assets_cr REAL NOT NULL,
    total_debt_cr REAL NOT NULL,
    group_pat_ar_cr REAL,
    group_ebitda_ar_cr REAL,
    dividend_per_share_inr REAL,
    ebitda_margin_pct REAL,
    net_profit_margin_pct REAL,
    roe_pct REAL,
    debt_to_equity REAL,
    revenue_yoy_pct REAL,
    ebitda_yoy_pct REAL,
    net_profit_yoy_pct REAL,
    asset_turnover REAL,
    data_type TEXT NOT NULL,
    source_url TEXT
);

CREATE TABLE installed_capacity (
    financial_year TEXT PRIMARY KEY REFERENCES calendar(financial_year),
    fy_end_year INTEGER NOT NULL,
    total_capacity_mw REAL NOT NULL,
    thermal_capacity_mw REAL NOT NULL,
    coal_capacity_mw REAL NOT NULL,
    gas_capacity_mw REAL NOT NULL,
    renewable_capacity_mw REAL NOT NULL,
    hydro_capacity_mw REAL NOT NULL,
    small_hydro_capacity_mw REAL NOT NULL,
    wind_capacity_mw REAL NOT NULL,
    solar_capacity_mw REAL NOT NULL,
    renewable_cap_share_pct REAL,
    thermal_cap_share_pct REAL,
    capacity_yoy_pct REAL,
    data_type TEXT NOT NULL
);

CREATE TABLE power_generation (
    financial_year TEXT PRIMARY KEY REFERENCES calendar(financial_year),
    fy_end_year INTEGER NOT NULL,
    total_gross_gen_mu REAL NOT NULL,
    total_net_gen_mu REAL NOT NULL,
    total_gross_gen_bu REAL NOT NULL,
    total_net_gen_bu REAL NOT NULL,
    thermal_gen_mu REAL NOT NULL,
    coal_gen_mu REAL NOT NULL,
    gas_gen_mu REAL NOT NULL,
    renewable_gen_mu REAL NOT NULL,
    aux_consumption_pct REAL,
    renewable_gen_share_pct REAL,
    thermal_gen_share_pct REAL,
    implied_fleet_utilization_pct REAL,
    generation_yoy_pct REAL,
    data_type TEXT NOT NULL
);

CREATE TABLE renewable_energy (
    financial_year TEXT PRIMARY KEY REFERENCES calendar(financial_year),
    fy_end_year INTEGER NOT NULL,
    renewable_capacity_mw REAL NOT NULL,
    solar_capacity_mw REAL NOT NULL,
    wind_capacity_mw REAL NOT NULL,
    hydro_capacity_mw REAL NOT NULL,
    small_hydro_capacity_mw REAL NOT NULL,
    renewable_gen_mu REAL NOT NULL,
    solar_gen_mu REAL NOT NULL,
    wind_gen_mu REAL NOT NULL,
    hydro_gen_mu REAL NOT NULL,
    small_hydro_gen_mu REAL NOT NULL,
    renewable_cap_share_pct REAL,
    renewable_gen_share_pct REAL,
    re_capacity_yoy_pct REAL,
    re_generation_yoy_pct REAL,
    solar_share_of_re_cap_pct REAL,
    solar_share_of_re_gen_pct REAL,
    solar_cuf_pct REAL,
    wind_cuf_pct REAL,
    data_type TEXT NOT NULL
);

CREATE TABLE operational_kpis (
    financial_year TEXT PRIMARY KEY REFERENCES calendar(financial_year),
    fy_end_year INTEGER NOT NULL,
    ntpc_coal_plf_pct REAL,
    all_india_coal_plf_pct REAL,
    plf_spread_vs_india_pct REAL,
    coal_paf_pct REAL,
    trade_receivables_days REAL,
    group_employees INTEGER,
    men_employees INTEGER,
    women_employees INTEGER,
    women_workforce_pct REAL,
    biomass_cofired_lakh_mt REAL,
    data_type TEXT NOT NULL
);

CREATE TABLE fuel_consumption (
    financial_year TEXT PRIMARY KEY REFERENCES calendar(financial_year),
    fy_end_year INTEGER NOT NULL,
    domestic_acq_mmt REAL NOT NULL,
    captive_and_others_mmt REAL NOT NULL,
    imported_coal_mmt REAL NOT NULL,
    total_coal_receipt_mmt REAL NOT NULL,
    captive_mine_production_mmt REAL NOT NULL,
    captive_share_pct REAL,
    imported_share_pct REAL,
    captive_prod_yoy_pct REAL,
    data_type TEXT NOT NULL
);

CREATE TABLE plant_details (
    plant_id TEXT PRIMARY KEY,
    station_name TEXT NOT NULL,
    ownership_type TEXT NOT NULL,
    entity TEXT NOT NULL,
    state TEXT NOT NULL,
    region TEXT NOT NULL,
    commissioned_capacity_mw REAL NOT NULL,
    energy_source TEXT NOT NULL,
    data_type TEXT NOT NULL,
    source_url TEXT
);

CREATE TABLE plant_performance_sample (
    financial_year TEXT NOT NULL REFERENCES calendar(financial_year),
    fy_end_year INTEGER NOT NULL,
    plant_id TEXT NOT NULL REFERENCES plant_details(plant_id),
    station_name TEXT NOT NULL,
    state TEXT NOT NULL,
    region TEXT NOT NULL,
    commissioned_capacity_mw REAL NOT NULL,
    station_tier TEXT NOT NULL,
    plf_pct REAL NOT NULL,
    paf_pct REAL NOT NULL,
    gross_generation_mu REAL NOT NULL,
    net_generation_mu REAL NOT NULL,
    aux_consumption_pct REAL NOT NULL,
    data_type TEXT NOT NULL,
    PRIMARY KEY (financial_year, plant_id)
);
