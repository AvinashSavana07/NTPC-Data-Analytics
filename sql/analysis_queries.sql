-- =============================================================================
-- NTPC Power Generation & Business Performance Analytics
-- 27 Business & Analytical SQL Queries (SQLite 3)
-- =============================================================================

-- Q01: 11-Year Revenue, EBITDA, and Net Profit Trend
SELECT financial_year, revenue_cr, operating_profit_cr, net_profit_cr, ebitda_margin_pct, net_profit_margin_pct FROM ntpc_financials ORDER BY fy_end_year;

-- Q02: Year-over-Year Revenue and Net Profit Growth Using LAG()
SELECT financial_year, revenue_cr, ROUND((revenue_cr - LAG(revenue_cr) OVER (ORDER BY fy_end_year)) * 100.0 / LAG(revenue_cr) OVER (ORDER BY fy_end_year), 2) AS calc_rev_yoy_pct, net_profit_cr, ROUND((net_profit_cr - LAG(net_profit_cr) OVER (ORDER BY fy_end_year)) * 100.0 / LAG(net_profit_cr) OVER (ORDER BY fy_end_year), 2) AS calc_pat_yoy_pct FROM ntpc_financials ORDER BY fy_end_year;

-- Q03: Top 3 Highest-Performing Years by Revenue and Net Profit
SELECT financial_year, revenue_cr, net_profit_cr, RANK() OVER (ORDER BY revenue_cr DESC) AS rev_rank, RANK() OVER (ORDER BY net_profit_cr DESC) AS pat_rank FROM ntpc_financials ORDER BY net_profit_cr DESC LIMIT 5;

-- Q04: Cumulative (Running Total) Revenue and Net Profit Over 11 Years
SELECT financial_year, revenue_cr, ROUND(SUM(revenue_cr) OVER (ORDER BY fy_end_year), 2) AS cumulative_revenue_cr, net_profit_cr, ROUND(SUM(net_profit_cr) OVER (ORDER BY fy_end_year), 2) AS cumulative_pat_cr FROM ntpc_financials ORDER BY fy_end_year;

-- Q05: Profit Margin Expansion & Operating Expense Ratio
SELECT financial_year, revenue_cr, operating_expenses_cr, ROUND(operating_expenses_cr * 100.0 / revenue_cr, 2) AS opex_ratio_pct, ebitda_margin_pct, net_profit_margin_pct FROM ntpc_financials ORDER BY fy_end_year;

-- Q06: Pre-COVID vs Post-COVID Financial Performance Comparison
SELECT CASE WHEN c.is_post_covid = 1 THEN 'Post-COVID (FY22-FY26)' ELSE 'Pre/During-COVID (FY16-FY21)' END AS era, COUNT(*) AS years, ROUND(AVG(f.revenue_cr), 2) AS avg_revenue_cr, ROUND(AVG(f.operating_profit_cr), 2) AS avg_ebitda_cr, ROUND(AVG(f.net_profit_cr), 2) AS avg_pat_cr, ROUND(AVG(f.net_profit_margin_pct), 2) AS avg_pat_margin_pct FROM ntpc_financials f JOIN calendar c ON f.financial_year = c.financial_year GROUP BY c.is_post_covid;

-- Q07: Capital Structure — Debt-to-Equity, ROE, and Fixed Asset Turnover
SELECT financial_year, net_worth_cr, total_debt_cr, debt_to_equity, roe_pct, asset_turnover FROM ntpc_financials ORDER BY fy_end_year;

-- Q08: Dividend Per Share Progression (FY2017–FY2026)
SELECT financial_year, dividend_per_share_inr, ROUND(dividend_per_share_inr - LAG(dividend_per_share_inr) OVER (ORDER BY fy_end_year), 2) AS yoy_change_inr FROM ntpc_financials WHERE dividend_per_share_inr IS NOT NULL ORDER BY fy_end_year;

-- Q09: Annual Gross & Net Power Generation with Auxiliary Consumption %
SELECT financial_year, total_gross_gen_bu, total_net_gen_bu, aux_consumption_pct, generation_yoy_pct FROM power_generation ORDER BY fy_end_year;

-- Q10: Installed Capacity Expansion by Fuel Category (FY2021–FY2026)
SELECT financial_year, total_capacity_mw, coal_capacity_mw, gas_capacity_mw, renewable_capacity_mw, capacity_yoy_pct FROM installed_capacity ORDER BY fy_end_year;

-- Q11: Annual Net Capacity Additions (MW) Using Window LAG()
SELECT financial_year, total_capacity_mw, ROUND(total_capacity_mw - LAG(total_capacity_mw) OVER (ORDER BY fy_end_year), 2) AS net_mw_added, ROUND(renewable_capacity_mw - LAG(renewable_capacity_mw) OVER (ORDER BY fy_end_year), 2) AS re_mw_added FROM installed_capacity ORDER BY fy_end_year;

-- Q12: Thermal vs Renewable Generation Share Evolution
SELECT financial_year, thermal_gen_mu, renewable_gen_mu, thermal_gen_share_pct, renewable_gen_share_pct FROM power_generation ORDER BY fy_end_year;

-- Q13: Renewable Energy Capacity Breakdown (Solar, Wind, Hydro)
SELECT financial_year, renewable_capacity_mw, solar_capacity_mw, wind_capacity_mw, hydro_capacity_mw, solar_share_of_re_cap_pct, re_capacity_yoy_pct FROM renewable_energy ORDER BY fy_end_year;

-- Q14: Renewable Energy Generation Growth & Implied CUF (Solar vs Wind)
SELECT financial_year, renewable_gen_mu, solar_gen_mu, wind_gen_mu, hydro_gen_mu, solar_cuf_pct, wind_cuf_pct, re_generation_yoy_pct FROM renewable_energy ORDER BY fy_end_year;

-- Q15: Progress Toward NTPC's 60 GW Renewable Energy 2032 Target
SELECT financial_year, renewable_capacity_mw, ROUND(renewable_capacity_mw * 100.0 / 60000.0, 2) AS pct_of_60gw_target, ROUND(60000.0 - renewable_capacity_mw, 2) AS remaining_mw_to_60gw FROM renewable_energy ORDER BY fy_end_year;

-- Q16: NTPC Coal PLF vs All-India Coal PLF Benchmark Outperformance
SELECT financial_year, ntpc_coal_plf_pct, all_india_coal_plf_pct, plf_spread_vs_india_pct, coal_paf_pct FROM operational_kpis WHERE ntpc_coal_plf_pct IS NOT NULL ORDER BY fy_end_year;

-- Q17: Revenue Realization per Billion Unit (BU) Generated
SELECT g.financial_year, g.total_gross_gen_bu, f.revenue_cr, ROUND(f.revenue_cr / g.total_gross_gen_bu, 2) AS revenue_cr_per_bu, ROUND(f.net_profit_cr / g.total_gross_gen_bu, 2) AS pat_cr_per_bu FROM power_generation g JOIN ntpc_financials f ON g.financial_year = f.financial_year ORDER BY g.fy_end_year;

-- Q18: Workforce Productivity — Revenue & Generation per Employee
SELECT o.financial_year, o.group_employees, o.women_workforce_pct, ROUND(f.revenue_cr / o.group_employees, 2) AS revenue_cr_per_emp, ROUND(g.total_gross_gen_mu / o.group_employees, 2) AS gen_mu_per_emp FROM operational_kpis o JOIN ntpc_financials f ON o.financial_year = f.financial_year JOIN power_generation g ON o.financial_year = g.financial_year WHERE o.group_employees IS NOT NULL ORDER BY o.fy_end_year;

-- Q19: Coal Supply Security — Domestic ACQ vs Captive vs Imported Coal
SELECT financial_year, total_coal_receipt_mmt, domestic_acq_mmt, captive_and_others_mmt, imported_coal_mmt, captive_share_pct, imported_share_pct FROM fuel_consumption ORDER BY fy_end_year;

-- Q20: Captive Coal Mine Production Growth & Running Total (MMT)
SELECT financial_year, captive_mine_production_mmt, captive_prod_yoy_pct, ROUND(SUM(captive_mine_production_mmt) OVER (ORDER BY fy_end_year), 2) AS cumulative_captive_mmt FROM fuel_consumption ORDER BY fy_end_year;

-- Q21: Working Capital Efficiency — Trade Receivables Days Reduction
SELECT financial_year, trade_receivables_days, trade_receivables_days - LAG(trade_receivables_days) OVER (ORDER BY fy_end_year) AS yoy_days_change FROM operational_kpis WHERE trade_receivables_days IS NOT NULL ORDER BY fy_end_year;

-- Q22: Official NTPC Coal Fleet — Capacity by Ownership Type
SELECT ownership_type, COUNT(*) AS station_count, SUM(commissioned_capacity_mw) AS total_mw, ROUND(AVG(commissioned_capacity_mw), 1) AS avg_station_mw, ROUND(SUM(commissioned_capacity_mw) * 100.0 / (SELECT SUM(commissioned_capacity_mw) FROM plant_details), 2) AS pct_share FROM plant_details GROUP BY ownership_type;

-- Q23: Regional Distribution of NTPC Coal Power Capacity (Official)
SELECT region, COUNT(*) AS station_count, SUM(commissioned_capacity_mw) AS total_mw, ROUND(SUM(commissioned_capacity_mw) * 100.0 / (SELECT SUM(commissioned_capacity_mw) FROM plant_details), 2) AS regional_share_pct FROM plant_details GROUP BY region ORDER BY total_mw DESC;

-- Q24: Top 10 Largest NTPC Coal Power Stations by Commissioned Capacity
SELECT DENSE_RANK() OVER (ORDER BY commissioned_capacity_mw DESC) AS cap_rank, station_name, state, region, ownership_type, commissioned_capacity_mw FROM plant_details ORDER BY commissioned_capacity_mw DESC LIMIT 10;

-- Q25: State-Wise Coal Capacity Concentration (Top 8 States)
SELECT state, COUNT(*) AS plants, SUM(commissioned_capacity_mw) AS total_mw FROM plant_details GROUP BY state ORDER BY total_mw DESC LIMIT 8;

-- Q26: [Illustrative Sample] Top Performing Plants by Average PLF & Generation (FY21–FY26)
SELECT station_name, state, station_tier, commissioned_capacity_mw, ROUND(AVG(plf_pct), 2) AS avg_plf_pct, ROUND(SUM(gross_generation_mu) / 1000.0, 2) AS total_6yr_gen_bu, RANK() OVER (ORDER BY AVG(plf_pct) DESC) AS plf_rank FROM plant_performance_sample GROUP BY plant_id ORDER BY avg_plf_pct DESC LIMIT 10;

-- Q27: [Illustrative Sample] Pithead Super Thermal vs Regional Thermal PLF Comparison
SELECT financial_year, station_tier, COUNT(*) AS stations, ROUND(AVG(plf_pct), 2) AS avg_plf_pct, ROUND(AVG(paf_pct), 2) AS avg_paf_pct, ROUND(SUM(gross_generation_mu) / 1000.0, 2) AS total_gen_bu FROM plant_performance_sample GROUP BY financial_year, station_tier ORDER BY fy_end_year, station_tier;
