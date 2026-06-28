import pandas as pd
import urllib.request
import io

url = 'https://raw.githubusercontent.com/akshaybhange/beer_litres/main/beer.csv'
print('Downloading', url)
resp = urllib.request.urlopen(url, timeout=20)
df = pd.read_csv(io.TextIOWrapper(resp, encoding='utf-8'))
print('shape', df.shape)
print('columns:', list(df.columns))
print(df.head())
print('missing values:\n', df.isnull().sum())
print('dtypes:\n', df.dtypes)
