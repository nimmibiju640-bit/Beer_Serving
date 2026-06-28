import urllib.request
urls = [
    'https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-28/drinks.csv',
    'https://raw.githubusercontent.com/akshaybhange/beer_litres/main/beer.csv'
]
for url in urls:
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
    try:
        resp = urllib.request.urlopen(req, timeout=10)
        data = resp.read(200)
        print(url, resp.status, data[:100])
    except Exception as e:
        print(url, 'ERROR', type(e).__name__, e)
