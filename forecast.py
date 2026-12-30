from urllib import error

import pandas as pd
data = pd.read_csv('data/features.csv', index_col='Date', parse_dates=True)
print(data['true_range_pct'].tail(3))
data['forecast'] = data['true_range_pct'].rolling(20).mean().shift(1)
print(data[['true_range_pct', 'forecast']].tail(3))
data['error'] = (data['true_range_pct'] - data['forecast']).abs()
print(data['error'].mean())