# Brent & WTI Crude Oil Market Analysis

> **Python · pandas · matplotlib · plotly · FRED API**  
> Price dynamics · Spread analysis · Rolling volatility · Rolling correlation · Market interpretation  
> *Companion project to a Master's thesis on Brent/WTI volatility modelling — GARCH/EGARCH/VaR*

---

## Overview

This project analyses the price relationship between **Brent** and **WTI** crude oil
benchmarks using daily spot price data sourced from the U.S. Energy Information
Administration via the FRED API. It covers price dynamics, log returns, the Brent-WTI
spread, rolling volatility and rolling correlation across the 2021–2026 period — one
of the most volatile episodes in modern oil market history.

The analysis spans:
- The **post-COVID demand recovery** (2021)
- The **Russia-Ukraine geopolitical shock** (2022) — Brent above $130/bbl
- The **OPEC+ coordinated production cut cycle** (2023)
- The **2024-2025 demand uncertainty and Middle East risk** period

Built as a portfolio project for roles in **commodity trading, oil market analysis,
shipping operations, risk management and energy data analytics**.

---

## Key Outputs

| Metric | Description |
|---|---|
| **Brent-WTI Spread** | Daily differential in USD/bbl — reflects logistics, storage and regional supply/demand |
| **Daily Log Returns** | Stationary return series for both benchmarks — input to statistical analysis |
| **20-day Rolling Volatility** | Annualised — identifies stress regimes and calm periods |
| **60-day Rolling Correlation** | Measures co-movement and periods of decoupling |
| **Summary Statistics** | Mean, std, skewness, kurtosis, min/max — confirms non-normality of returns |

---

## Sample Charts

![Brent vs WTI Prices](charts/sample_brent_wti_prices.png)
*Figure 1 — Brent and WTI daily spot prices (USD/bbl), 2021–2026*

![Brent-WTI Spread](charts/sample_brent_wti_spread.png)
*Figure 2 — Brent-WTI spread: periods of divergence driven by Cushing logistics,
US shale dynamics and geopolitical factors*

![Rolling Volatility](charts/sample_rolling_volatility.png)
*Figure 3 — 20-day annualised rolling volatility: clustering clearly visible
around the 2022 geopolitical shock and the 2023–2024 OPEC+ adjustment cycle*

---

## Market Interpretation

### Brent-WTI Spread Dynamics

The Brent-WTI spread is not noise — it carries structural information about market
integration and regional supply/demand balances:

- **Positive spread (Brent > WTI)**: typically reflects stronger international crude
  demand, logistical constraints at Cushing, Oklahoma, or disruptions to seaborne flows.
  During the 2022 Russia-Ukraine shock, the spread widened sharply as European buyers
  scrambled for non-Russian barrels — pushing Brent premiums above $10/bbl.
- **Narrowing spread**: often signals US export capacity increases (post-2015 export ban
  removal), domestic production growth, or inventory drawdowns at Cushing.

For a shipping or trading operator, spread dynamics inform cargo routing, arbitrage
opportunities and freight rate expectations on trans-Atlantic and East/West flows.

### Volatility Regimes

The 2021–2026 period reveals **three distinct volatility regimes**:

| Period | Driver | Volatility Regime |
|---|---|---|
| 2021 | COVID recovery, demand uncertainty | Moderate, declining |
| 2022 | Russia-Ukraine shock, energy crisis | **Extreme spike** — multi-year high |
| 2023 | OPEC+ stabilisation cuts | Compressed, range-bound |
| 2024-2025 | Demand outlook uncertainty, Middle East | Moderate, elevated |

The **persistence of volatility** — once elevated, it takes months to normalise —
is a key stylised fact confirmed by GARCH estimation (see Related Work below).

### Rolling Correlation

Brent and WTI maintain a **long-run correlation of ~0.95+**, confirming high market
integration. However, short-term decoupling episodes are significant — particularly
around Cushing-specific constraints (pipeline capacity, export logistics) and
geopolitical shocks affecting one benchmark more than the other.

This is consistent with the academic finding that while the two markets are largely
integrated, they are **not perfectly homogeneous at all times** — a distinction that
matters for hedging and spread trading strategies.

---

## Business Context

Understanding Brent and WTI dynamics is fundamental for:

- **Physical traders**: pricing FOB, CIF and delivered cargo contracts against the
  right benchmark for the relevant region
- **Risk managers**: VaR estimation, stress testing and hedge ratio calculation
- **Shipping operators**: freight rate expectations (Brent drives VLCC rates on
  Middle East Gulf routes; WTI drives Gulf Coast Aframax activity)
- **Bunker traders**: crude price is the primary driver of VLSFO/HSFO/MGO prices

---

## Data Sources

| FRED Series | Description | Source |
|---|---|---|
| `DCOILBRENTEU` | Brent crude spot price (USD/bbl) | EIA / FRED |
| `DCOILWTICO` | WTI crude spot price at Cushing, Oklahoma (USD/bbl) | EIA / FRED |

A sample synthetic dataset (`data/sample_brent_wti_prices.csv`) is included so the
code runs immediately without downloading data.

---

## Repository Structure

```
brent-wti-market-analysis/
│
├── data/
│   └── sample_brent_wti_prices.csv   ← sample data (runs without API key)
│
├── notebooks/
│   └── 01_brent_wti_analysis.ipynb   ← full interactive analysis walkthrough
│
├── src/
│   ├── analysis.py                   ← main analysis pipeline
│   └── download_fred_data.py         ← FRED API data downloader
│
├── charts/                           ← exported visualisations (PNG)
├── outputs/                          ← summary statistics (CSV)
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Main Metrics Computed

- Brent-WTI spread (daily, USD/bbl)
- Daily percentage returns and log returns
- 20-day and 60-day moving averages
- 20-day annualised rolling volatility
- 60-day rolling correlation
- Summary statistics (mean, std, skewness, kurtosis, min, max)

---

## Quickstart

### 1. Clone the repository

```bash
git clone https://github.com/Matt-Doy/brent-wti-market-analysis.git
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

### 4. Run with sample data (no API key required)

```bash
python src/analysis.py --input data/sample_brent_wti_prices.csv --prefix sample
```

### 5. Download live FRED data and run full analysis

```bash
python src/download_fred_data.py --output data/brent_wti_prices.csv
python src/analysis.py --input data/brent_wti_prices.csv --prefix fred
```

### 6. Open the interactive notebook

```bash
jupyter notebook notebooks/01_brent_wti_analysis.ipynb
```

---

## Tools

`Python` `pandas` `numpy` `matplotlib` `plotly` `Jupyter Notebook`

---

## Example Interpretation

> A widening Brent-WTI spread in early 2022 reflected the market's immediate
> reassessment of European energy security following the Russia-Ukraine conflict.
> With Russian crude exports threatened, international buyers scrambled for
> non-Russian Brent-priced barrels, pushing the spread above $10/bbl — a level
> not seen since the Cushing logistics constraints of 2011-2013.
>
> The rolling volatility spike of that period (annualised 20-day vol > 60%)
> is clearly captured in the charts, confirming that geopolitical shocks generate
> volatility clusters that persist for several months before normalising.

---

## Related Work — GARCH/EGARCH Volatility Modelling

This project covers **exploratory and descriptive analysis**. The full quantitative
modelling study is the subject of an academic thesis:

**"Analyse et modélisation de la volatilité du marché du pétrole :
étude comparative Brent/WTI (2021–2026)"**  
Master's thesis — IAE Nantes, School of Management (2026)

The thesis extends this analysis with:
- **GARCH(1,1) and EGARCH(1,1)** econometric estimation in R
- **Value at Risk (VaR) at 5%** confidence level
- **Kupiec backtesting** of VaR models
- **Asymmetry analysis**: negative shocks increase volatility more than positive shocks
- **Key findings**: α+β ≈ 0.95 for both benchmarks (high persistence);
  significant asymmetric shock response (EGARCH γ significant);
  VaR model passes Kupiec test (p > 0.49)

---

## Portfolio Relevance

This project demonstrates:

- Applied Python skills on real financial market data
- Understanding of crude oil benchmarks and their market dynamics
- Ability to produce clear, interpretable market visualisations
- Capacity to connect data outputs to economic and market narratives
- Foundation in energy price risk — directly relevant to commodity trading,
  shipping operations, risk management and energy analytics roles

---

## Related Projects

→ [shipping-voyage-estimate-tool](https://github.com/Matt-Doy/shipping-voyage-estimate-tool) — voyage P&L and TCE calculation  
→ [commodity-trading-sql-analysis](https://github.com/Matt-Doy/commodity-trading-sql-analysis) — SQL for trading operations data  
→ [brazilian-soybean-export-dashboard](https://github.com/Matt-Doy/brazilian-soybean-export-dashboard) — South American commodity flow analysis

---

## About

Built by **Mattéo Doyen** — Shipping & Trading Graduate (M2, IAE Nantes, 2026).  
Interested in commodity markets, oil & gas, freight analysis and quantitative risk.

[LinkedIn](https://www.linkedin.com/in/mattéo-doyen/) · [GitHub](https://github.com/Matt-Doy)
