import pandas as pd

def load_data(fear_greed_path, trades_path):
    sentiment = pd.read_csv(fear_greed_path)
    trades = pd.read_csv(trades_path)

    # Ensure correct dtypes
    sentiment['date'] = pd.to_datetime(sentiment['date'])
    trades['Timestamp IST'] = pd.to_datetime(trades['Timestamp IST'], format='%d-%m-%Y %H:%M')

    return sentiment, trades

def merge_datasets(sentiment, trades):
    # Merge on date only (ignore time for day-level sentiment)
    trades['merge_date'] = trades['Timestamp IST'].dt.date
    sentiment['merge_date'] = sentiment['date'].dt.date

    merged = pd.merge(trades, sentiment, on='merge_date', how='left')
    return merged
