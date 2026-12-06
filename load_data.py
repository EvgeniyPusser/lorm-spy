import yfinance as yf

data = yf.download('SPY', start='2016-01-01', end='2026-12-01', multi_level_index=False, progress=False)

print(data.shape) #(2743, 5)
print(data.tail(3))
returns = data['Close'].pct_change()
print(returns.tail(3))
data['range'] = data['High'] - data['Low']
print(data['range'].tail(3))
data['range_pct'] = data['range'] / data['Close'] * 100
print(data['range_pct'].tail(3))
print(returns.head(2))
returns = returns.dropna()
print(returns.shape)
data.to_csv('data/spy.csv')
