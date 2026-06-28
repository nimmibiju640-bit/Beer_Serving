import urllib.request
urls = [
    'https://api.github.com',
    'https://raw.githubusercontent.com',
    'https://gist.githubusercontent.com',
    'https://datahub.io/core/beer-sample/r/beer-sample.csv',
    'https://archive.ics.uci.edu/ml/machine-learning-databases/00360/AirQualityUCI.zip',
    'https://people.sc.fsu.edu/~jburkardt/data/csv/airtravel.csv'
]
for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
        resp = urllib.request.urlopen(req, timeout=10)
        print(url, resp.status)
    except Exception as e:
        print(url, 'ERROR', type(e).__name__, e)
