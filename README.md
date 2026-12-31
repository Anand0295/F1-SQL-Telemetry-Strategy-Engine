# F1 SQL Telemetry & Strategy Engine

**Live 3D Interactive App:** [https://anand0295.github.io/F1-SQL-Telemetry-Strategy-Engine/](https://anand0295.github.io/F1-SQL-Telemetry-Strategy-Engine/)  
**Unified 8-Tab Pit-Wall HQ Portal:** [https://anand0295.github.io/F1-Race-Engineering-Command-Centre/](https://anand0295.github.io/F1-Race-Engineering-Command-Centre/)

## About Dataset

Stores real 2025 Formula 1 race telemetry (`data/f1_laps_raw.csv`, 13,491 laps from `TracingInsights-Archive/2025`) in a normalized relational schema (`schema.sql`) supporting both **PostgreSQL** (`DATABASE_URL`) and local **SQLite**.

## Dataset Features

- **race, driver, lap, lap_time:** Indexed relational timing records.
- **compound, stint, life, s1, s2, s3:** Tyre stint & sector splits queried via SQL.

## Potential Applications

- Querying compound pace, stint degradation slopes, and sector rankings in SQL.

## Learning Objectives

- Design indexed SQL telemetry tables and integrate PostgreSQL/SQLite seamlessly in Streamlit.

## Dataset Characteristics

- **Rows:** 13,491 real 2025 F1 laps
- **Domain:** Motorsport SQL & Strategy Analytics
