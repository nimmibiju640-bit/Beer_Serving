import urllib.request, json
base = 'https://api.github.com/repos/rfordatascience/tidytuesday/contents'
paths = [
    'data/2020/2020-01-28',
    'data/2020/2020-01-28',
    'data',
    ''
]
for path in paths:
    url = base + ('/' + path if path else '')
    req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0', 'Accept':'application/vnd.github.v3+json'})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            text = resp.read().decode('utf-8')
            print('URL:', url, 'status', resp.status)
            js = json.loads(text)
            if isinstance(js, list):
                print('items:', len(js))
                for item in js[:20]:
                    print('-', item.get('name'), item.get('type'))
            else:
                print('keys:', list(js.keys()))
    except Exception as e:
        print('ERROR', url, type(e).__name__, e)
        print()
