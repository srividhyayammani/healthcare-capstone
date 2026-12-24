"""Streamlit dashboard for the local healthcare SQLite database."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "healthcare.db"

st.set_page_config(page_title="Healthcare Analytics", page_icon="🏥", layout="wide")
st.title("Healthcare Capstone Dashboard")
st.caption("Educational analytics only; not intended for clinical decision-making.")

if not DB_PATH.exists():
    st.warning("Database not found. Run: python setup_database.py")
    st.stop()

engine = create_engine(f"sqlite:///{DB_PATH}")
try:
    with engine.connect() as conn:
        depts = pd.read_sql_query(
            text("SELECT DISTINCT dept FROM visits WHERE dept IS NOT NULL ORDER BY dept"),
            conn,
        )["dept"].tolist()
        date_bounds = pd.read_sql_query(
            text("SELECT MIN(date(visit_date)) AS min_date, MAX(date(visit_date)) AS max_date FROM visits"),
            conn,
        )
except Exception as exc:
    st.error(f"Could not read the healthcare database: {exc}")
    st.stop()

if not depts or date_bounds.empty or pd.isna(date_bounds.loc[0, "min_date"]):
    st.warning("The visits table has no usable department or visit-date values.")
    st.stop()

min_date = pd.to_datetime(date_bounds.loc[0, "min_date"]).date()
max_date = pd.to_datetime(date_bounds.loc[0, "max_date"]).date()
selected_depts = st.sidebar.multiselect("Department", depts, default=depts)
date_range = st.sidebar.date_input(
    "Visit date range", value=(min_date, max_date),
    min_value=min_date, max_value=max_date,
)

if not selected_depts:
    st.info("Select at least one department to display the analysis.")
    st.stop()
if not isinstance(date_range, (tuple, list)) or len(date_range) != 2:
    st.info("Select both a start date and an end date.")
    st.stop()

start_date, end_date = date_range
if start_date > end_date:
    st.error("Start date must be on or before end date.")
    st.stop()

placeholders = ", ".join(f":dept_{i}" for i in range(len(selected_depts)))
params = {f"dept_{i}": dept for i, dept in enumerate(selected_depts)}
params.update({"start_date": start_date.isoformat(), "end_date": end_date.isoformat()})
where_clause = (
    f"dept IN ({placeholders}) "
    "AND date(visit_date) BETWEEN :start_date AND :end_date"
)

try:
    with engine.connect() as conn:
        monthly = pd.read_sql_query(text(f"""
            SELECT strftime('%Y-%m', visit_date) AS month, COUNT(*) AS visits
            FROM visits WHERE {where_clause}
            GROUP BY month ORDER BY month
        """), conn, params=params)
        diagnoses = pd.read_sql_query(text(f"""
            SELECT diag_desc, COUNT(*) AS visit_count
            FROM visits WHERE {where_clause}
            GROUP BY diag_desc ORDER BY visit_count DESC LIMIT 10
        """), conn, params=params)
        summary = pd.read_sql_query(text(f"""
            SELECT COUNT(*) AS visits, COUNT(DISTINCT patient_id) AS patients,
                   ROUND(AVG(cost), 2) AS average_cost,
                   ROUND(SUM(cost), 2) AS total_cost
            FROM visits WHERE {where_clause}
        """), conn, params=params)
finally:
    engine.dispose()

if summary.empty or int(summary.loc[0, "visits"] or 0) == 0:
    st.info("No visits match the selected filters.")
    st.stop()

row = summary.iloc[0]
a, b, c, d = st.columns(4)
a.metric("Visits", f"{int(row['visits']):,}")
b.metric("Patients", f"{int(row['patients']):,}")
c.metric("Average visit cost", f"{row['average_cost']:,.2f}" if pd.notna(row["average_cost"]) else "N/A")
d.metric("Total visit cost", f"{row['total_cost']:,.2f}" if pd.notna(row["total_cost"]) else "N/A")

if not monthly.empty:
    st.plotly_chart(
        px.line(monthly, x="month", y="visits", markers=True, title="Monthly visits"),
        use_container_width=True,
    )
if not diagnoses.empty:
    st.subheader("Top diagnoses")
    st.dataframe(diagnoses, use_container_width=True, hide_index=True)
