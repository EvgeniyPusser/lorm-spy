import pandas as pd
data = pd.read_csv('data/spy.csv', index_col='Date', parse_dates=True)
print(data.shape)
data['return'] = data['Close'].pct_change()
print(data.shape)
data = data.dropna()
print(data.shape)
print(data.head(1))
last_date = data.index[-1]
print(last_date)
age = (pd.Timestamp.today() - last_date).days
print(age)
MAX_AGE = 4
if age > MAX_AGE:
    print('WARNING: data is', age, 'days old')
gaps = data.index.to_series().diff().dt.days
print(gaps.tail(3))
max_gap = gaps.max()
print(max_gap)
if max_gap > MAX_AGE:
    print('WARNING: gap of', max_gap, 'days in data')
