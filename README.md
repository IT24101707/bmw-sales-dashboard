# BMW Sales & Market Analysis Dashboard

A multi-part data analysis project exploring BMW's public sample sales data and real stock market performance — built to demonstrate business analyst skills: data acquisition (both static datasets and live APIs), cleaning, aggregation, and interactive dashboard design.

## What's in this project

This project has **two independent analyses**, kept separate because they use genuinely different kinds of data:

### 1. Unit Sales Analysis (2019–2023)
An interactive dashboard exploring a public Kaggle-derived sample dataset of BMW unit sales — by model, country, sales channel, and year.

- `bmw_dashboard_acura_style.html` — interactive dashboard with clickable model tabs, year/channel/country filters (fully combinable), a real-geography world map, and vehicle reference photos for most models
- `bmw_sales.csv` — the raw dataset (5,000 records)
- `fetch_data.py` / `analyze.py` — Python scripts to pull and summarize the data

**Important:** this dataset is a **public practice/sample dataset**, not BMW's real internal sales figures. It's used here to demonstrate analysis and dashboard-building skills.

### 2. Stock Performance Analysis (Real Market Data)
A dashboard built on **genuine, real-time data** — BMW AG's stock price (BMW.DE, Frankfurt/XETRA), pulled live from the Alpha Vantage API.

- `bmw_stock_dashboard.html` — price trend, volume, volatility, best/worst trading days
- `bmw_stock_prices.csv` — 100 days of real OHLCV data
- `fetch_stock_data.py` — Python script that pulls live data from Alpha Vantage

**Note:** Alpha Vantage's free tier doesn't provide fundamental data (market cap, revenue, P/E) for this international listing — only price/volume history, which is what's shown.

## Why two separate dashboards instead of one

Mixing a synthetic practice dataset with real stock market data in a single dashboard risked misrepresenting which numbers are "real" and which are for demonstration purposes. Keeping them clearly separated — and labeling each dashboard honestly — was a deliberate choice, consistent with how a Business Analyst should handle mixed-quality data sources in a real deliverable.

## Key features demonstrated

- API integration (Alpha Vantage) with rate-limit handling and data-quality checks (detecting flat/illiquid stock data and falling back to a better data source)
- Client-side interactive filtering (model, year, channel, country — fully combinable) built in vanilla JavaScript
- Real-geography mapping using actual map projection (not just placeholder icons)
- Transparent handling of data limitations throughout (documented directly in each dashboard, not hidden)

## Tools used

Python (`requests`, `pandas`), Alpha Vantage API, HTML/CSS/JavaScript (SVG-based charts, no external chart libraries)

## Notes

- Vehicle reference photos are used for illustration purposes only.
- API credentials (`.env` file) are excluded from this repo — you'll need your own free Alpha Vantage API key to re-run `fetch_stock_data.py`.
