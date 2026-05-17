import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# -----------------------------------
# SETTINGS
# -----------------------------------

TICKER = "AAPL"
START_DATE = "2020-01-01"
END_DATE = "2025-01-01"

# -----------------------------------
# FETCH STOCK DATA
# -----------------------------------

print("Fetching stock data...")

df = yf.download(TICKER, start=START_DATE, end=END_DATE)

# Save raw data
df.to_csv(f"data/{TICKER}_stock_data.csv")

print(df.head())

# -----------------------------------
# DATA CLEANING
# -----------------------------------

print("\nCleaning data...")

df.dropna(inplace=True)

# -----------------------------------
# DAILY RETURNS
# -----------------------------------

print("\nCalculating daily returns...")

df['Daily Return'] = df['Close'].pct_change()

# -----------------------------------
# MOVING AVERAGES
# -----------------------------------

print("\nCalculating moving averages...")

df['SMA20'] = df['Close'].rolling(window=20).mean()
df['SMA50'] = df['Close'].rolling(window=50).mean()

# -----------------------------------
# VOLATILITY
# -----------------------------------

print("\nCalculating volatility...")

volatility = df['Daily Return'].std()

# -----------------------------------
# HIGHEST & LOWEST PRICE
# -----------------------------------

highest_price = df['High'].max()
lowest_price = df['Low'].min()

# -----------------------------------
# SUMMARY REPORT
# -----------------------------------

report = f"""
==================================
STOCK MARKET ANALYSIS REPORT
==================================

Ticker: {TICKER}

Date Range:
{START_DATE} to {END_DATE}

Highest Price: {highest_price}

Lowest Price: {lowest_price}

Volatility:
{volatility}

Average Daily Return:
{df['Daily Return'].mean()}

==================================
"""

print(report)

# Save report
with open(f"reports/{TICKER}_report.txt", "w") as file:
    file.write(report)

# -----------------------------------
# VISUALIZATION
# -----------------------------------

sns.set_style("darkgrid")

# Closing Price Chart
plt.figure(figsize=(12,6))
plt.plot(df['Close'], label='Closing Price')
plt.title(f'{TICKER} Closing Price')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()

plt.savefig(f"images/{TICKER}_closing_price.png")
plt.close()

# Moving Average Chart
plt.figure(figsize=(12,6))
plt.plot(df['Close'], label='Close')
plt.plot(df['SMA20'], label='SMA20')
plt.plot(df['SMA50'], label='SMA50')

plt.title(f'{TICKER} Moving Averages')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()

plt.savefig(f"images/{TICKER}_moving_average.png")
plt.close()

# Daily Return Distribution
plt.figure(figsize=(10,5))
sns.histplot(df['Daily Return'].dropna(), bins=50)

plt.title(f'{TICKER} Daily Returns Distribution')

plt.savefig(f"images/{TICKER}_returns_distribution.png")
plt.close()

print("\nAnalysis completed successfully!")