"""Brent-WTI Market Analysis.

Run example:
python src/analysis.py --input data/sample_brent_wti_prices.csv --prefix sample
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

TRADING_DAYS = 252


def load_prices(path: str | Path) -> pd.DataFrame:
    """Load Brent and WTI price data from CSV."""
    df = pd.read_csv(path)
    required_columns = {"Date", "Brent", "WTI"}

    missing = required_columns.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["Date"] = pd.to_datetime(df["Date"])
    df["Brent"] = pd.to_numeric(df["Brent"], errors="coerce")
    df["WTI"] = pd.to_numeric(df["WTI"], errors="coerce")
    df = df.dropna(subset=["Date", "Brent", "WTI"])
    df = df.sort_values("Date").set_index("Date")
    return df


def enrich_market_data(df: pd.DataFrame) -> pd.DataFrame:
    """Add spreads, returns, volatility and rolling correlation."""
    df = df.copy()

    df["Spread_Brent_WTI"] = df["Brent"] - df["WTI"]
    df["Brent_Return"] = df["Brent"].pct_change()
    df["WTI_Return"] = df["WTI"].pct_change()
    df["Brent_Log_Return"] = np.log(df["Brent"] / df["Brent"].shift(1))
    df["WTI_Log_Return"] = np.log(df["WTI"] / df["WTI"].shift(1))

    df["Brent_MA_20"] = df["Brent"].rolling(20).mean()
    df["WTI_MA_20"] = df["WTI"].rolling(20).mean()
    df["Brent_MA_60"] = df["Brent"].rolling(60).mean()
    df["WTI_MA_60"] = df["WTI"].rolling(60).mean()

    df["Brent_Vol_20d"] = df["Brent_Return"].rolling(20).std() * np.sqrt(TRADING_DAYS)
    df["WTI_Vol_20d"] = df["WTI_Return"].rolling(20).std() * np.sqrt(TRADING_DAYS)
    df["Rolling_Corr_60d"] = df["Brent_Return"].rolling(60).corr(df["WTI_Return"])

    return df


def save_summary(df: pd.DataFrame, output_dir: Path, prefix: str) -> None:
    """Save summary statistics as CSV."""
    summary_cols = [
        "Brent",
        "WTI",
        "Spread_Brent_WTI",
        "Brent_Return",
        "WTI_Return",
        "Brent_Vol_20d",
        "WTI_Vol_20d",
        "Rolling_Corr_60d",
    ]
    summary = df[summary_cols].describe().T
    summary.to_csv(output_dir / f"{prefix}_summary_statistics.csv")


def plot_prices(df: pd.DataFrame, charts_dir: Path, prefix: str) -> None:
    plt.figure(figsize=(11, 6))
    plt.plot(df.index, df["Brent"], label="Brent")
    plt.plot(df.index, df["WTI"], label="WTI")
    plt.title("Brent vs WTI Crude Oil Prices")
    plt.xlabel("Date")
    plt.ylabel("USD per barrel")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(charts_dir / f"{prefix}_brent_wti_prices.png", dpi=150)
    plt.close()


def plot_spread(df: pd.DataFrame, charts_dir: Path, prefix: str) -> None:
    plt.figure(figsize=(11, 6))
    plt.plot(df.index, df["Spread_Brent_WTI"], label="Brent-WTI Spread")
    plt.axhline(0, linestyle="--", linewidth=1)
    plt.title("Brent-WTI Spread")
    plt.xlabel("Date")
    plt.ylabel("USD per barrel")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(charts_dir / f"{prefix}_brent_wti_spread.png", dpi=150)
    plt.close()


def plot_volatility(df: pd.DataFrame, charts_dir: Path, prefix: str) -> None:
    plt.figure(figsize=(11, 6))
    plt.plot(df.index, df["Brent_Vol_20d"], label="Brent 20-day annualized volatility")
    plt.plot(df.index, df["WTI_Vol_20d"], label="WTI 20-day annualized volatility")
    plt.title("Rolling Historical Volatility")
    plt.xlabel("Date")
    plt.ylabel("Annualized volatility")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(charts_dir / f"{prefix}_rolling_volatility.png", dpi=150)
    plt.close()


def plot_correlation(df: pd.DataFrame, charts_dir: Path, prefix: str) -> None:
    plt.figure(figsize=(11, 6))
    plt.plot(df.index, df["Rolling_Corr_60d"], label="60-day rolling correlation")
    plt.title("Rolling Correlation: Brent vs WTI Returns")
    plt.xlabel("Date")
    plt.ylabel("Correlation")
    plt.ylim(-1, 1)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(charts_dir / f"{prefix}_rolling_correlation.png", dpi=150)
    plt.close()


def print_market_takeaways(df: pd.DataFrame) -> None:
    latest = df.dropna().iloc[-1]
    avg_spread = df["Spread_Brent_WTI"].mean()
    latest_spread = latest["Spread_Brent_WTI"]
    latest_corr = latest["Rolling_Corr_60d"]

    print("\nMarket summary")
    print("--------------")
    print(f"Latest Brent price: {latest['Brent']:.2f} USD/bbl")
    print(f"Latest WTI price: {latest['WTI']:.2f} USD/bbl")
    print(f"Latest Brent-WTI spread: {latest_spread:.2f} USD/bbl")
    print(f"Average Brent-WTI spread in sample: {avg_spread:.2f} USD/bbl")
    print(f"Latest 60-day rolling correlation: {latest_corr:.2f}")

    if latest_spread > avg_spread:
        print("Interpretation: the latest spread is above its sample average, suggesting a relatively stronger Brent price versus WTI.")
    else:
        print("Interpretation: the latest spread is below its sample average, suggesting a relatively narrower Brent-WTI differential.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze Brent and WTI crude oil prices.")
    parser.add_argument("--input", default="data/sample_brent_wti_prices.csv", help="Input CSV with Date, Brent, WTI columns")
    parser.add_argument("--prefix", default="sample", help="Prefix for output files")
    args = parser.parse_args()

    charts_dir = Path("charts")
    outputs_dir = Path("outputs")
    charts_dir.mkdir(exist_ok=True)
    outputs_dir.mkdir(exist_ok=True)

    df = load_prices(args.input)
    df = enrich_market_data(df)

    save_summary(df, outputs_dir, args.prefix)
    plot_prices(df, charts_dir, args.prefix)
    plot_spread(df, charts_dir, args.prefix)
    plot_volatility(df, charts_dir, args.prefix)
    plot_correlation(df, charts_dir, args.prefix)
    print_market_takeaways(df)

    print(f"\nCharts saved to: {charts_dir.resolve()}")
    print(f"Summary saved to: {outputs_dir.resolve()}")


if __name__ == "__main__":
    main()
