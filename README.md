# Brent & WTI Crude Oil Market Analysis

> **Python · pandas · matplotlib · plotly · FRED API**  
> Price dynamics · Spread analysis · Rolling volatility · Correlation · Market interpretation  
> *Companion project to a Master's thesis on Brent/WTI volatility modelling (GARCH/EGARCH/VaR)*

---

## Overview

This project analyses the price relationship between **Brent** and **WTI** crude oil 
benchmarks using daily spot price data from the U.S. Energy Information Administration 
(FRED API). It covers price dynamics, log returns, Brent-WTI spread, rolling volatility 
and rolling correlation across a multi-year period including the COVID-19 recovery, the 
Russia-Ukraine geopolitical shock and the 2024-2025 OPEC+ cycle.

Built as a portfolio project for roles in **commodity trading, oil market analysis, 
shipping operations, middle office and risk management**.

---

## Key Outputs

| Metric | Description |
|---|---|
| Brent-WTI Spread | Daily differential in USD/bbl — reflects logistics, storage and regional supply/demand |
| Log Returns | Daily log returns for both benchmarks — stationary series for statistical analysis |
| Rolling Volatility | 20-day annualised volatility — identifies stress periods and calm regimes |
| Rolling Correlation | 60-day rolling correlation — measures integration between the two markets |
| Summary Statistics | Mean, std, skewness, kurtosis, min/max for both series |

---

## Sample Charts

<!-- Replace these paths with your actual chart filenames once pushed -->
![Brent vs WTI Prices](charts/sample_brent_wti_prices.png)
*Figure 1 — Brent and WTI daily spot prices (USD/bbl)*

![Brent-WTI Spread](charts/sample_brent_wti_spread.png)
*Figure 2 — Brent-WTI spread: key periods of divergence driven by Cushing logistics, 
shale dynamics and geopolitical factors*

![Rolling Volatility](charts/sample_rolling_volatility.png)
*Figure 3 — 20-day annualised rolling volatility: volatility clustering clearly visible 
around the 2022 geopolitical shock and the 2023-2024 OPEC+ adjustment cycle*

---

## Market Interpretation

**Brent-WTI spread dynamics**  
The spread is not noise — it carries structural information. A widening spread typically 
reflects stronger international crude demand relative to US inland supply, logistics 
constraints at Cushing (Oklahoma), or geopolitical disruptions affecting seaborne flows. 
A narrowing spread often signals US export capacity increases or domestic production 
adjustments. For a shipping or trading operator, monitoring this spread informs cargo 
routing, arbitrage opportunities and freight rate expectations.

**Volatility regimes**  
Rolling volatility reveals distinct regimes across the 2021-2026 period:
- **2022 spike**: Russia-Ukraine conflict → Brent surged above $130/bbl, 
  volatility peaked at multi-year highs
- **2023 stabilisation**: OPEC+ coordinated cuts → reduced uncertainty, 
  volatility compressed
- **2024-2025**: Renewed uncertainty around demand recovery and geopolitical 
  risk → moderate but persistent volatility

**Rolling correlation**  
Brent and WTI maintain high long-run correlation (~0.95+) but show significant 
short-term decoupling during stress periods — particularly around logistics 
disruptions specific to Cushing. This is consistent with academic findings that 
the two markets are integrated but not perfectly homogeneous.

---

## Repository Structure

brent-wti-market-analysis/
│
├── data/
│   └── sample_brent_wti_prices.csv   ← sample data (runs without API)
│
├── notebooks/
│   └── 01_brent_wti_analysis.ipynb   ← full interactive analysis
│
├── src/
│   ├── analysis.py                   ← main analysis pipeline
│   └── download_fred_data.py         ← FRED API downloader
│
├── charts/                           ← exported visualisations
├── outputs/                          ← summary statistics CSV
├── README.md
├── requirements.txt
└── .gitignore
---

## Quickstart

```bash
# Clone
git clone https://github.com/Matt-Doy/brent-wti-market-analysis.git
cd brent-wti-market-analysis

# Install dependencies
python -m venv .venv
source .venv/bin/activate        # Mac/Linux
.venv\Scripts\activate           # Windows
pip install -r requirements.txt

# Run with sample data (no API key needed)
python src/analysis.py --input data/sample_brent_wti_prices.csv --prefix sample

# Download live FRED data and run
python src/download_fred_data.py --output data/brent_wti_prices.csv
python src/analysis.py --input data/brent_wti_prices.csv --prefix fred
```

---

## Data Sources

| Series | Description | Source |
|---|---|---|
| `DCOILBRENTEU` | Brent crude spot price (USD/bbl) | FRED / EIA |
| `DCOILWTICO` | WTI crude spot price at Cushing (USD/bbl) | FRED / EIA |

---

## Tools

`Python` `pandas` `numpy` `matplotlib` `plotly` `Jupyter Notebook`

---

## Related Work

This project is the data exploration companion to a full academic study on Brent/WTI 
volatility modelling:

**"Analyse et modélisation de la volatilité du marché du pétrole : étude comparative 
Brent/WTI (2021-2026)"** — Master's thesis, IAE Nantes (2026)

The thesis extends this analysis with **GARCH(1,1) and EGARCH(1,1) econometric 
modelling** in R, **Value at Risk (VaR) estimation** at 5% confidence level, and 
**Kupiec backtesting** — demonstrating that both benchmarks exhibit high volatility 
persistence (α+β ≈ 0.95) and significant asymmetry in shock responses.

---

## About

Built by **Mattéo Doyen** — Shipping & Trading Graduate (M2, IAE Nantes, 2026).  
Interested in commodity markets, oil & gas, freight analysis and quantitative risk.

[LinkedIn](https://www.linkedin.com/in/mattéo-doyen/) · 
[GitHub Profile](https://github.com/Matt-Doy)
