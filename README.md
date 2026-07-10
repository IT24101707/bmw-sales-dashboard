# 🚗 BMW Sales & Market Analysis Dashboard

A multi-part data analysis project exploring BMW's public sample sales data and real stock market performance — built to demonstrate Business Analyst skills in data acquisition (static datasets & live APIs), data cleaning, aggregation, analysis, and interactive dashboard design.

---

## 📌 What's in this project

This repository contains **two independent analyses**, kept separate because they use different types of data sources.

---

## 📊 1. Unit Sales Analysis (2019–2023)

An interactive dashboard exploring a public Kaggle-derived sample dataset of BMW unit sales by model, country, sales channel, and year.

### 📁 Files
- 📄 `bmw_dashboard_acura_style.html` – Interactive dashboard with:
  - 🚘 Clickable model tabs
  - 📅 Year filter
  - 🌍 Country filter
  - 🛒 Sales channel filter
  - 🗺️ Real-world geographic map
  - 📸 Vehicle reference photos
- 📄 `bmw_sales.csv` – Raw dataset (5,000 records)
- 🐍 `fetch_data.py` – Data collection script
- 🐍 `analyze.py` – Data analysis & summary script

> **⚠️ Note:** This is a **public practice/sample dataset**, **not BMW's official internal sales data**. It is used purely to demonstrate dashboard development and data analysis skills.

---

## 📈 2. Stock Performance Analysis (Real Market Data)

A dashboard built using **live market data** from **BMW AG (BMW.DE – Frankfurt/XETRA)** via the Alpha Vantage API.

### 📁 Files
- 📄 `bmw_stock_dashboard.html` – Interactive stock dashboard
- 📄 `bmw_stock_prices.csv` – 100 days of real OHLCV market data
- 🐍 `fetch_stock_data.py` – Live data retrieval script

### 📊 Dashboard Features
- 📉 Price trend
- 📊 Trading volume
- 📈 Volatility analysis
- 🟢 Best trading days
- 🔴 Worst trading days

> **ℹ️ Note:** Alpha Vantage's free API does not provide company fundamentals (Market Cap, Revenue, P/E Ratio) for this international listing, so this dashboard focuses on historical price and volume data.

---

## 💡 Why Two Separate Dashboards?

Combining a **sample sales dataset** with **real stock market data** in one dashboard could mislead users regarding which figures are authentic.

Keeping them separate ensures:

- ✅ Data transparency
- ✅ Clear distinction between sample and live data
- ✅ Honest reporting practices
- ✅ Better Business Analyst documentation standards

---

## ✨ Key Features Demonstrated

- 🔌 API integration using Alpha Vantage
- ⚡ Rate-limit handling
- 🧹 Data cleaning & validation
- 📊 Interactive filtering (Model, Year, Country, Sales Channel)
- 🗺️ Real-world geographic visualization
- 📉 SVG-based interactive charts
- 📑 Transparent documentation of data limitations

---

## 🛠️ Tools & Technologies

- 🐍 Python
- 📊 Pandas
- 🌐 Requests
- 🔗 Alpha Vantage API
- 🌍 HTML5
- 🎨 CSS3
- ⚙️ Vanilla JavaScript
- 📈 SVG Charts

---

## 📝 Notes

- 🚘 Vehicle reference photos are included for illustration purposes only.
- 🔑 API credentials (`.env`) are excluded from this repository.
- 🆓 You'll need your own free Alpha Vantage API key to run `fetch_stock_data.py`.

---

## 🎯 Purpose

This project was created to demonstrate practical Business Analyst and Data Analytics skills, including:

- 📥 Data acquisition
- 🧹 Data preparation
- 📊 Dashboard development
- 📈 Business insight generation
- 📑 Transparent reporting
- 💻 Front-end dashboard implementation
