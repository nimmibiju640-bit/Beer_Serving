import urllib.request
urls = [
    'https://raw.githubusercontent.com/github/gitignore/main/Python.gitignore',
    'https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-28/drinks.csv',
    'https://raw.githubusercontent.com/akshaybhange/beer_litres/main/beer.csv',
    'https://raw.githubusercontent.com/fivethirtyeight/data/master/alcohol-consumption/drinks.csv'
]
for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=15) as resp:
            print(url, resp.status, len(resp.read(100)))
    except Exception as e:
        print(url, 'ERROR', type(e).__name__, e)
