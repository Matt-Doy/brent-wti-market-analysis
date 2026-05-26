"""Download Brent and WTI crude oil spot prices from FRED.

FRED series used:
- DCOILBRENTEU: Crude Oil Prices: Brent - Europe
- DCOILWTICO: Crude Oil Prices: West Texas Intermediate (WTI) - Cushing, Oklahoma

The script saves a clean CSV with Date, Brent, WTI columns.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

FRED_BRENT_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU"
FRED_WTI_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILWTICO"


def download_series(url: str, value_name: str) -> pd.DataFrame:
    """Download one FRED series and return a clean DataFrame."""
    df = pd.read_csv(url)
    df = df.rename(columns={"observation_date": "Date", df.columns[1]: value_name})
    df["Date"] = pd.to_datetime(df["Date"])
    df[value_name] = pd.to_numeric(df[value_name], errors="coerce")
    return df[["Date", value_name]]


def build_dataset() -> pd.DataFrame:
    """Download, merge and clean Brent and WTI data."""
    brent = download_series(FRED_BRENT_URL, "Brent")
    wti = download_series(FRED_WTI_URL, "WTI")

    df = pd.merge(brent, wti, on="Date", how="inner")
    df = df.sort_values("Date")
    df = df.dropna(subset=["Brent", "WTI"])
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="Download Brent and WTI prices from FRED.")
    parser.add_argument("--output", default="data/brent_wti_prices.csv", help="Output CSV path")
    args = parser.parse_args()

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df = build_dataset()
    df.to_csv(output_path, index=False)

    print(f"Saved {len(df):,} rows to {output_path}")
    print(df.tail())


if __name__ == "__main__":
    main()
