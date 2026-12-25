"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = [c for c in df.select_dtypes(exclude="number").columns if c != "row_id"]
if not text_columns:
    text_columns = list(df.columns)

number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns, index=2)
value = (
    st.sidebar.selectbox("Measure (number column)", ["None (Count only)"] + number_columns)
    if number_columns
    else "None (Count only)"
)

# filter
choices = sorted(df[category].dropna().astype(str).unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].astype(str).isin(chosen)].copy()

if value != "None (Count only)":
    df = df.dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
if value != "None (Count only)":
    c2.metric(f"Average {value}", round(df[value].mean(), 2))
    c3.metric(f"Highest {value}", df[value].max())
else:
    c2.metric(f"Unique {category}", df[category].nunique())
    c3.metric("Platforms" if "Platform" in df.columns else "Columns", df["Platform"].nunique() if "Platform" in df.columns else len(df.columns))

# charts
left, right = st.columns(2)
counts = df[category].value_counts()
left.subheader(f"Rows per {category}")
left.bar_chart(counts)

if value != "None (Count only)":
    right.subheader(f"Average {value} per {category}")
    right.bar_chart(df.groupby(category)[value].mean())

    st.subheader(f"Every row: {value}")
    st.line_chart(df[value].reset_index(drop=True))
else:
    if "Release Date" in df.columns:
        releases = pd.to_datetime(df["Release Date"], errors="coerce").dt.year.dropna().value_counts().sort_index()
        right.subheader("Games per Release Year")
        right.bar_chart(releases)
    else:
        right.subheader("Top values")
        right.bar_chart(counts.head(10))