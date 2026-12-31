import os
import sqlite3
import pandas as pd
import streamlit as st
from sqlalchemy import create_engine, text

st.set_page_config(page_title="F1 SQL Telemetry & Strategy Engine", layout="wide")


def get_db_url() -> str:
    url = os.getenv("DATABASE_URL", "")
    if not url:
        try:
            url = st.secrets.get("DATABASE_URL", "")
        except Exception:
            url = ""
    return url


@st.cache_resource
def init_sqlite_db():
    db_path = "data/f1_telemetry.db"
    conn = sqlite3.connect(db_path, check_same_thread=False)
    df = pd.read_csv("data/f1_laps_raw.csv")
    for c in ["lap", "lap_time", "stint", "s1", "s2", "s3", "life", "pos"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df.to_sql("race_laps", conn, if_exists="replace", index=False)
    return db_path


db_url = get_db_url()
use_postgres = bool(db_url)
sqlite_path = init_sqlite_db()

st.title("F1 SQL Telemetry & Strategy Engine")

queries = {
    "Compound Pace & Degradation Summary": """
        SELECT compound,
               COUNT(*) AS laps,
               ROUND(AVG(lap_time), 3) AS avg_lap_s,
               ROUND(MIN(lap_time), 3) AS best_lap_s,
               ROUND(AVG(life), 1) AS avg_tyre_life
        FROM race_laps
        WHERE lap_time IS NOT NULL AND lap_time < 130 AND compound IS NOT NULL
        GROUP BY compound
        ORDER BY avg_lap_s ASC
    """,
    "Driver Consistency & Pace by Sector": """
        SELECT driver,
               COUNT(*) AS laps,
               ROUND(AVG(lap_time), 3) AS avg_lap_s,
               ROUND(AVG(s1), 3) AS avg_s1,
               ROUND(AVG(s2), 3) AS avg_s2,
               ROUND(AVG(s3), 3) AS avg_s3
        FROM race_laps
        WHERE lap_time IS NOT NULL AND lap_time < 130
        GROUP BY driver
        ORDER BY avg_lap_s ASC
    """,
    "Tyre Stint Degradation Slope (Fresh vs Late)": """
        SELECT compound,
               CASE WHEN life <= 10 THEN 'Fresh (1-10)' ELSE 'Aged (11+)' END AS stint_phase,
               COUNT(*) AS laps,
               ROUND(AVG(lap_time), 3) AS avg_lap_s
        FROM race_laps
        WHERE lap_time IS NOT NULL AND lap_time < 130 AND compound IN ('SOFT', 'MEDIUM', 'HARD')
        GROUP BY compound, stint_phase
        ORDER BY compound, stint_phase
    """,
}

with st.sidebar:
    st.header("SQL Telemetry Engine")
    st.write("Backend: PostgreSQL (env)" if use_postgres else f"Backend: SQLite ({sqlite_path})")
    selected = st.selectbox("Analytical Query", list(queries.keys()))

with st.container(border=True):
    st.subheader(selected)
    sql = queries[selected]
    st.code(sql.strip(), language="sql")
    if use_postgres:
        try:
            engine = create_engine(db_url)
            with engine.connect() as conn:
                res = pd.read_sql(text(sql), conn)
        except Exception:
            with sqlite3.connect(sqlite_path) as conn:
                res = pd.read_sql_query(sql, conn)
    else:
        with sqlite3.connect(sqlite_path) as conn:
            res = pd.read_sql_query(sql, conn)
    st.dataframe(res, use_container_width=True)
