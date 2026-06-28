import pandas as pd
import urllib.request
import io
url = 'https://raw.githubusercontent.com/fivethirtyeight/data/master/alcohol-consumption/drinks.csv'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=15) as resp:
    df = pd.read_csv(io.TextIOWrapper(resp, encoding='utf-8'))
print(df.head())
print('shape', df.shape)
print('columns', list(df.columns))
print('dtypes\n', df.dtypes)
print('missing values\n', df.isnull().sum())
