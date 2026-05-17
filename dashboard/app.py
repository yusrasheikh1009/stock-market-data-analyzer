import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go

from ta.trend import SMAIndicator
from ta.momentum import RSIIndicator

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Stock Analyzer Pro",
    layout="wide",
    page_icon="📊"
)

# -----------------------------
# STOCK LIST
# -----------------------------
stocks = {
    "Apple": "AAPL",
    "Microsoft": "MSFT",
    "Amazon": "AMZN",
    "Google": "GOOGL",
    "Tesla": "TSLA",
    "Meta": "META",
    "NVIDIA": "NVDA",
    "Netflix": "NFLX",
    "Infosys": "INFY",
    "TCS": "TCS.NS",
    "Reliance": "RELIANCE.NS"
}

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("📊 Stock Selector")

company = st.sidebar.selectbox("Choose Company", list(stocks.keys()))
ticker = stocks[company]

chart_type = st.sidebar.selectbox(
    "📈 Chart Type",
    ["Line Chart (Simple)", "Candlestick (Pro Trading View)"]
)

start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2020-01-01"))
end_date = st.sidebar.date_input("End Date", pd.to_datetime("today"))

st.title(f"📈 {company} Stock Analysis Dashboard")

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data(ticker, start, end):
    return yf.download(ticker, start=start, end=end)

df = load_data(ticker, start_date, end_date)

if df.empty:
    st.error("No data found")
    st.stop()

df = df.dropna()

# ensure 1D close
close = df["Close"]
if isinstance(close, pd.DataFrame):
    close = close.iloc[:, 0]

# -----------------------------
# INDICATORS
# -----------------------------
df["SMA20"] = SMAIndicator(close, window=20).sma_indicator()
df["SMA50"] = SMAIndicator(close, window=50).sma_indicator()
df["RSI"] = RSIIndicator(close, window=14).rsi()

# -----------------------------
# SAFE LAST ROW FIX
# -----------------------------
latest = df.iloc[-1]

def safe(x):
    return float(np.array(x).item())

close_price = safe(latest["Close"])
sma20 = safe(latest["SMA20"])
sma50 = safe(latest["SMA50"])
rsi = safe(latest["RSI"])

# -----------------------------
# SIGNAL LOGIC
# -----------------------------
signal = "HOLD"

if sma20 > sma50 and rsi < 70:
    signal = "BUY"
elif sma20 < sma50 or rsi > 70:
    signal = "SELL"

# -----------------------------
# METRICS
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Price", f"{close_price:.2f}")
col2.metric("📊 RSI", f"{rsi:.2f}")
col3.metric("📈 SMA Trend", f"{(sma20 - sma50):.2f}")
col4.metric("📌 Signal", signal)

st.markdown("---")

# =====================================================
# 📈 CHART SECTION (USER CAN SWITCH TYPE)
# =====================================================

st.subheader("📈 Price vs Moving Averages")

# -----------------------------
# OPTION 1: SIMPLE LINE CHART
# -----------------------------
if chart_type == "Line Chart (Simple)":

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["Close"],
        name="Close Price",
        line=dict(color="#60A5FA", width=3)
    ))

    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["SMA20"],
        name="SMA 20",
        line=dict(color="#22C55E", width=2)
    ))

    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["SMA50"],
        name="SMA 50",
        line=dict(color="#F59E0B", width=2)
    ))

    fig.update_layout(
        template="plotly_dark",
        height=600,
        title="Simple Trend View (Easy Understanding)"
    )

    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# OPTION 2: CANDLESTICK (PRO)
# -----------------------------
else:

    fig = go.Figure()

    # Candlestick chart
    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        name="Candlestick"
    ))

    # Moving averages
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["SMA20"],
        name="SMA 20",
        line=dict(color="lime", width=2)
    ))

    fig.add_trace(go.Scatter(
        x=df.index,
        y=df["SMA50"],
        name="SMA 50",
        line=dict(color="orange", width=2)
    ))

    fig.update_layout(
        template="plotly_dark",
        height=600,
        title="Professional Trading View (Candlestick + MA)"
    )

    st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# RSI CHART
# -----------------------------
st.subheader("📊 RSI Indicator")

rsi_fig = go.Figure()

rsi_fig.add_trace(go.Scatter(
    x=df.index,
    y=df["RSI"],
    name="RSI",
    line=dict(color="#A855F7", width=3)
))

rsi_fig.add_hline(y=70, line_dash="dash", line_color="red")
rsi_fig.add_hline(y=30, line_dash="dash", line_color="green")

rsi_fig.update_layout(
    template="plotly_dark",
    height=350
)

st.plotly_chart(rsi_fig, use_container_width=True)

# -----------------------------
# INSIGHTS
# -----------------------------
st.subheader("🧠 Market Insights")

trend = "Bullish 📈" if signal == "BUY" else "Bearish 📉"

st.success(f"""
Company: {company} ({ticker})

Signal: {signal}

Trend: {trend}

RSI: {rsi:.2f}
""")

# -----------------------------
# RAW DATA
# -----------------------------
st.subheader("📄 Data Preview")
st.dataframe(df.tail(20))