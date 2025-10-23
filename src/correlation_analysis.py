def correlation_analysis(df):
    cols = [col for col in ['Closed PnL', 'FearGreed'] if col in df.columns]
    corr = df[cols].corr()
    return corr
