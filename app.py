import streamlit as st
import matplotlib.pyplot as plt

from scr.data_fetcher import get_stock_info, get_stock_history
from scr.news_fetcher import get_news
from scr.financial_analysis import analyze_financials
from scr.ai_agent import generate_ai_insights
from scr.report_generator import generate_report


st.title("📈 Autonomous Equity Research Agent")

ticker = st.text_input("Enter Stock Ticker (e.g., AAPL, TSLA)")

if st.button("Analyze"):

    if ticker:
        # Fetch data
        data = get_stock_info(ticker)
        history = get_stock_history(ticker)
        news = get_news(ticker)

        # Analyze
        analysis = analyze_financials(data)
        ai = generate_ai_insights(data, analysis, news)

        # Report
        report = generate_report(data, analysis, news, ai)

        # Display
        st.subheader("📊 Stock Price Trend")
        fig, ax = plt.subplots()
        ax.plot(history["Close"])
        ax.set_title("1 Year Price Trend")
        st.pyplot(fig)

        st.subheader("📄 Report")
        st.text(report)

    else:
        st.warning("Please enter a stock ticker")