import urllib.request
urls = ['http://127.0.0.1:8000/',
        'http://127.0.0.1:8000/about.html',
        'http://127.0.0.1:8000/joblist.html',
        'http://127.0.0.1:8000/jobdetail.html',
        'http://127.0.0.1:8000/contact.html',
        'http://127.0.0.1:8000/404.html']

for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'smoke-test'})
        with urllib.request.urlopen(req, timeout=5) as r:
            content = r.read().decode('utf-8', errors='replace')
            print('\n' + '='*80)
            print('URL:', u)
            print('HTTP:', r.status)
            print('Content preview:')
            print(content[:800])
    except Exception as e:
        print('\n' + '='*80)
        print('URL:', u)
        print('ERROR:', repr(e))
