import pandas as pd
data = pd.read_csv('data/spy.csv', index_col='Date', parse_dates=True)
data['return'] = data['Close'].pct_change()
print(data['return'].tail(3))
data['vol_20'] = data['return'].rolling(20).std()
print(data['vol_20'].tail(3))
print(data['vol_20'].head(22))
data['prev_close'] = data['Close'].shift(1)
print(data[['Close', 'prev_close']].tail(3))
print(data[['prev_close', 'High', 'Low']].tail(3))
top = data[['High', 'prev_close']].max(axis=1)
print(top.tail(3))
bottom = data[['Low', 'prev_close']].min(axis=1)
print(bottom.tail(3))
data['true_range'] = top - bottom
print(data['true_range'].tail(3))
data['gap'] = data['true_range'] - data['range']
print(data[['range', 'true_range', 'gap']].tail(3))
