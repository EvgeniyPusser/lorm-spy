import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('data/spy.csv', index_col='Date', parse_dates=True)
data['return'] = data['Close'].pct_change()
# print( .(data['return'].tail(3))
data['vol_20'] = data['return'].rolling(20).std()
# print( .(data['vol_20'].tail(3))
# print( .(data['vol_20'].head(22))
data['prev_close'] = data['Close'].shift(1)
# print( .(data[['Close', 'prev_close']].tail(3))
# print( .(data[['prev_close', 'High', 'Low']].tail(3))
top = data[['High', 'prev_close']].max(axis=1)
# print( .(top.tail(3))
bottom = data[['Low', 'prev_close']].min(axis=1)
# print( .(bottom.tail(3))
data['true_range'] = top - bottom
# print( .(data['true_range'].tail(3))
data['gap'] = data['true_range'] - data['range']
# print(data[['range', 'true_range', 'gap']].tail(3))
data['atr_14'] = data['true_range'].rolling(14).mean()
# print(data['atr_14'].tail(3))
events = pd.read_csv('data/events.csv', parse_dates=['Date'])
# print(events.head(3))
data['is_event'] = data.index.isin(events['Date'])
# print(data['is_event'].head(17))
# print(data.groupby('is_event')['true_range'].mean())
data['true_range_pct'] = data['true_range'] / data['prev_close'] * 100
print(data.groupby('is_event')['true_range_pct'].mean())
data.to_csv('data/features.csv')
plt.subplot(2, 1, 1)
plt.plot(data['Close'])
plt.title('SPY close price, $')
plt.subplot(2, 1, 2)
plt.plot(data['vol_20'])
plt.title('20-day volatility')
plt.tight_layout()
plt.show()

