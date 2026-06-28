import urllib.request, json
urls = [
    'https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-01-28/drinks.csv',
    'https://raw.githubusercontent.com/akshaybhange/beer_litres/main/beer.csv',
    'https://api.github.com/repos/rfordatascience/tidytuesday/contents/data/2020/2020-01-28/drinks.csv',
    'https://api.github.com/repos/akshaybhange/beer_litres/contents/beer.csv'
]
for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/vnd.github.v3+json'})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read(500)
            print('URL:', url)
            print('status', resp.status)
            print(data[:200])
    except Exception as e:
        print('URL:', url)
        print('ERROR', type(e).__name__, e)
        print()
