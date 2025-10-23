import streamlit as st
from src.data_preprocessing import load_data, merge_datasets
from src.sentiment_analysis import categorize_sentiment
from src.trader_performance import compute_metrics
from src.correlation_analysis import correlation_analysis
from src.visualization import plot_sentiment_trend, plot_pnl_vs_sentiment, plot_correlation_heatmap
import matplotlib.pyplot as plt

def main():
    st.title("Crypto Trader Performance & Sentiment Analysis")

    sentiment, trades = load_data('data/raw/fear_greed_index.csv', 'data/raw/historical_data.csv')
    sentiment = categorize_sentiment(sentiment)
    merged = merge_datasets(sentiment, trades)
    metrics = compute_metrics(merged)
    st.subheader("Trader Performance Metrics")
    st.dataframe(metrics.head(20))
    corr = correlation_analysis(merged)
    st.subheader("Correlation Matrix")
    st.write(corr)

    plot_sentiment_trend(sentiment)
    st.image('reports/figures/sentiment_trend.png')
    plot_pnl_vs_sentiment(merged)
    st.image('reports/figures/pnl_vs_sentiment.png')
    plot_correlation_heatmap(merged)
    st.image('reports/figures/correlation_heatmap.png')

if __name__ == "__main__":
    main()
