import os
import matplotlib.pyplot as plt
import seaborn as sns

def plot_sentiment_trend(sentiment):
    os.makedirs('reports/figures', exist_ok=True)  # Create folder if needed
    plt.figure(figsize=(10, 5))
    sns.lineplot(x=sentiment['date'], y=sentiment['value'])
    plt.title('Bitcoin Market Sentiment Over Time')
    plt.xlabel('Date')
    plt.ylabel('FearGreed Index')
    plt.tight_layout()
    plt.savefig('reports/figures/sentiment_trend.png')
    plt.close()

def plot_pnl_vs_sentiment(df):
    os.makedirs('reports/figures', exist_ok=True)
    plt.figure(figsize=(10, 5))
    sns.scatterplot(x=df['FearGreed'], y=df['Closed PnL'], alpha=0.6)
    plt.title('Trader PnL vs Market Sentiment')
    plt.xlabel('FearGreed Index')
    plt.ylabel('Closed PnL')
    plt.tight_layout()
    plt.savefig('reports/figures/pnl_vs_sentiment.png')
    plt.close()

def plot_correlation_heatmap(df):
    os.makedirs('reports/figures', exist_ok=True)
    plt.figure(figsize=(6, 6))
    cols = [col for col in ['Closed PnL', 'FearGreed'] if col in df.columns]
    corr = df[cols].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm')
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig('reports/figures/correlation_heatmap.png')
    plt.close()
