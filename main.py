from src.data_preprocessing import load_data, merge_datasets
from src.sentiment_analysis import categorize_sentiment
from src.trader_performance import compute_metrics
from src.correlation_analysis import correlation_analysis
from src.visualization import plot_sentiment_trend, plot_pnl_vs_sentiment, plot_correlation_heatmap

def main():
    sentiment, trades = load_data('data/raw/fear_greed_index.csv', 'data/raw/historical_data.csv')
    sentiment = categorize_sentiment(sentiment)
    merged = merge_datasets(sentiment, trades)
    metrics = compute_metrics(merged)
    metrics.to_csv('data/processed/trader_metrics.csv', index=False)
    corr = correlation_analysis(merged)
    print("Correlation matrix:\n", corr)
    plot_sentiment_trend(sentiment)
    plot_pnl_vs_sentiment(merged)
    plot_correlation_heatmap(merged)

if __name__ == "__main__":
    main()
