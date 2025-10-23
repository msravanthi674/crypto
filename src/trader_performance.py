def compute_metrics(df):
    metrics = (
        df.groupby('Account')
        .agg(avg_pnl=('Closed PnL', 'mean'),
             total_trades=('Coin', 'count'))
        .reset_index()
    )
    return metrics
