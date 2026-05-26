# Brent-WTI Market Analysis

## Overview

This project analyzes the relationship between Brent and WTI crude oil prices. It focuses on price dynamics, daily returns, historical volatility, spread analysis and rolling correlation.

The project is designed as a portfolio project for roles in commodity trading, market analysis, shipping, freight analysis, middle office, risk and data analysis.

## Business Context

Brent and WTI are two major crude oil benchmarks. The Brent-WTI spread can reflect regional supply-demand imbalances, logistics constraints, crude quality differences, storage conditions and market expectations.

For a Shipping & Trading profile, this project demonstrates the ability to connect Python-based data analysis with real market interpretation.

## Data Sources

The Python downloader uses FRED series based on U.S. Energy Information Administration spot price data:

- `DCOILBRENTEU`: Crude Oil Prices: Brent - Europe
- `DCOILWTICO`: Crude Oil Prices: West Texas Intermediate (WTI) - Cushing, Oklahoma

A small synthetic sample dataset is included in `data/sample_brent_wti_prices.csv` only so that the code can run immediately without downloading data.

## Tools Used

- Python
- pandas
- numpy
- matplotlib
- plotly
- Jupyter Notebook

## Key Features

- Download Brent and WTI daily price data from FRED
- Clean and merge time series
- Calculate Brent-WTI spread
- Calculate daily returns and log returns
- Calculate rolling volatility
- Calculate rolling correlation
- Generate professional charts
- Export summary statistics

## Repository Structure

```text
brent-wti-market-analysis/
│
├── data/
│   └── sample_brent_wti_prices.csv
│
├── notebooks/
│   └── 01_brent_wti_analysis.ipynb
│
├── src/
│   ├── analysis.py
│   └── download_fred_data.py
│
├── charts/
│   ├── sample_brent_wti_prices.png
│   ├── sample_brent_wti_spread.png
│   └── sample_rolling_volatility.png
│
├── outputs/
│   └── sample_summary_statistics.csv
│
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/brent-wti-market-analysis.git
cd brent-wti-market-analysis
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate      # Mac/Linux
.venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the analysis with the included sample data

```bash
python src/analysis.py --input data/sample_brent_wti_prices.csv --prefix sample
```

### 5. Download official FRED data

```bash
python src/download_fred_data.py --output data/brent_wti_prices.csv
python src/analysis.py --input data/brent_wti_prices.csv --prefix fred
```

## Main Metrics

The project calculates:

- Brent-WTI spread
- Daily percentage returns
- Log returns
- 20-day and 60-day moving averages
- 20-day annualized volatility
- 60-day rolling correlation
- Summary statistics

## Example Interpretation

A widening Brent-WTI spread may indicate stronger international crude prices relative to U.S. inland crude prices, potentially linked to logistics constraints, export dynamics, regional inventories or geopolitical factors.

A rising rolling volatility can indicate greater uncertainty in oil markets, which is relevant for risk monitoring, hedging decisions and trading strategy discussion.

## Portfolio Relevance

This project demonstrates:

- practical Python skills;
- ability to work with market data;
- understanding of commodities benchmarks;
- capacity to produce clear market visuals;
- link between data analysis and trading interpretation.

## Next Improvements

Possible future extensions:

- add Dubai crude or gasoline/diesel prices;
- add event annotations for major oil market shocks;
- add a Streamlit dashboard;
- compare Brent-WTI spread with inventories or freight rates;
- add VaR and GARCH volatility modelling.
