"""
pages/1_Data.py - Week 11: look at the data, search it and sort it.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_database()

try:
    df = get_all_records(conn)
except Exception:
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()

columns = [c for c in get_columns(conn) if c in df.columns] or list(df.columns)

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", columns)
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text)

# sort
if not df.empty:
    sort_column = st.selectbox("Sort by", df.columns)
    largest_first = st.checkbox("Largest first", value=False)
    df = df.sort_values(sort_column, ascending=not largest_first, na_position="last")

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)
conn.close()