import urllib.request
urls = [
    'https://example.com',
    'https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-28/drinks.csv',
    'https://raw.githubusercontent.com/akshaybhange/beer_litres/main/beer.csv'
]
for url in urls:
    try:
        resp = urllib.request.urlopen(url, timeout=10)
        print(url, resp.status, len(resp.read(100)))
    except Exception as e:
        print(url, 'ERROR', type(e).__name__, e)
