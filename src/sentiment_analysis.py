import pandas as pd

def categorize_sentiment(df):
    bins = [0, 20, 40, 60, 80, 100]
    labels = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    df['SentimentCategory'] = pd.cut(df['value'], bins=bins, labels=labels)
    df['FearGreed'] = df['value']
    return df
