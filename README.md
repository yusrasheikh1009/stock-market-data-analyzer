# 📈 Stock Market Data Analyzer (Python + AI + Dashboard Project)

## 📌 Overview
This project is a Stock Market Data Analyzer that collects historical stock data, processes financial indicators, and generates insights using Python.

It is designed to simulate a real-world financial analytics system used in fintech companies, trading platforms, and investment research firms.

The system supports multiple stocks such as Apple, Microsoft, Amazon, Tesla, Google, and Indian stocks like Infosys, TCS, and Reliance.

It helps users understand stock trends, risk levels, and potential buy/sell signals using technical indicators.

---

## 🎯 Problem Statement
Stock market data is complex, noisy, and difficult to interpret manually. Investors often struggle to identify trends, risks, and entry/exit points.

This project solves this by using data analysis and machine learning-style indicators to simplify decision-making and provide visual insights.

---

## 🚀 Key Features
- 📊 Multi-stock analysis (US + Indian markets)
- 📈 Price trend visualization
- 📉 Moving Averages (SMA 20 & SMA 50)
- ⚡ RSI (Relative Strength Index)
- 🔥 Buy / Sell / Hold signal generation
- 📊 Returns and volatility analysis
- 📡 Interactive Streamlit dashboard
- 🎯 Candlestick + Line chart toggle
- 🧠 Smart trend detection logic
- 💹 Real-time data from Yahoo Finance

---

## 🔄 System Workflow
Stock Selection → Data Fetching (Yahoo Finance) → Data Cleaning → Indicator Calculation → Signal Generation → Visualization → Dashboard Output

---

## 🧠 Tech Stack
Python, Pandas, NumPy, yfinance, Scikit-learn (optional), Plotly, Streamlit, Matplotlib, Seaborn, TA-Lib (or ta library), Git & GitHub

---

## 📊 Indicators Used
- SMA 20 (Short-term trend)
- SMA 50 (Long-term trend)
- RSI (Momentum indicator)
- Daily Returns
- Volatility (Risk measurement)

---

## 📸 Screenshots
Price Chart → shows stock movement over time 
![alt text](<Screenshot 2026-05-17 082421.png>) 

RSI Chart → overbought/oversold detection  
![alt text](<Screenshot 2026-05-17 082445.png>) 

Signal Output → BUY / SELL / HOLD recommendation  
![alt text](<Screenshot 2026-05-17 082529.png>)

---

## 🖥️ How to Run Project

git clone https://github.com/your-username/Stock-Market-Data-Analyzer.git  
cd Stock-Market-Data-Analyzer  
pip install -r requirements.txt  
streamlit run dashboard/app.py  
open http://localhost:8501  

---

## 💡 Real-World Applications
- 📊 Investment research tools  
- 💹 Trading dashboards  
- 🏦 Fintech analytics platforms  
- 📈 Portfolio management systems  
- 🤖 Algorithmic trading research  

---
## 📁 Project Structure
Stock-Market-Data-Analyzer/
│
├── data/
│   ├── stocks.csv
│   └── raw_data/                 # optional downloaded historical data
│
├── dashboard/
│   └── app.py                    # Streamlit dashboard (main UI)
│
├── src/
│   ├── data_loader.py           # fetch stock data (yfinance)
│   ├── indicators.py           # SMA, RSI, MACD calculations
│   ├── strategy.py             # BUY / SELL / HOLD logic
│   ├── visualization.py        # plotting functions (Plotly/Matplotlib)
│   └── utils.py                # helper functions (cleaning, conversions)
│
├── outputs/
│   ├── charts/
│   │   ├── price_chart.png
│   │   ├── rsi_chart.png
│   │   └── sma_chart.png
│   │
│   ├── reports/
│   │   └── analysis_report.pdf
│   │
│   └── signals.csv
│
├── images/
│   ├── dashboard_preview.png
│   ├── candlestick_view.png
│   └── signal_example.png
│
├── main.py                      # optional entry point
├── requirements.txt
├── README.md
└── .gitignore

## 🎯 Conclusion
This project demonstrates how Python can be used to analyze stock market data, detect trends, and generate actionable insights.

It combines data analysis, visualization, and financial indicators to simulate a real-world trading analytics system.

It is suitable for Data Analyst, Python Developer, and FinTech portfolio projects.

---

## 👨‍💻 Author
Yusra Sheikh Ashfaq