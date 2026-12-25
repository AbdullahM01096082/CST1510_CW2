"""
fetch_data.py - Week 8: get data from an API and save it as DATA/popular_games.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# ---- Settings: the only part you change for your own data ------------------

URL = "https://www.freetogame.com/api/games"
PARAMS = {}
RECORDS_KEY = None                  # API already returns a list of records

KEEP = ["title", "release_date", "genre", "platform", "publisher"]   # raw column names
MUST_HAVE = ["title"]               # raw column names to check for missing values
RENAME = {                          # raw column name -> output column name
    "title": "NAME",
    "release_date": "Release Date",
    "genre": "GENRE",
    "platform": "Platform",
    "publisher": "Publisher",
}

RAW_FILE = Path(__file__).parent / "DATA" / "popular_games.csv"

# ---- The functions ------------------------------------------------------------


def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Keep, clean, format, and rename the columns."""
    missing = [col for col in KEEP if col not in df.columns]
    if missing:
        raise KeyError(f"Missing expected columns from API response: {missing}")

    df = df[KEEP].copy()
    df = df.dropna(subset=MUST_HAVE)

    parsed_dates = pd.to_datetime(df["release_date"], errors="coerce")
    df["release_date"] = parsed_dates.dt.strftime("%Y-%m-%d").fillna(df["release_date"])

    df = df.rename(columns=RENAME)
    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        print(table.head())
        save_data(table, RAW_FILE)