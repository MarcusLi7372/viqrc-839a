"""Reads the 839A GoFundMe page and writes assets/data/donations.json for the donation gauge.
Keeps the old file if GoFundMe can't be read. 'extra' (manual, e.g. WeChat Pay) is preserved."""
import json, re, os, urllib.request, datetime
URL = 'https://www.gofundme.com/f/get-to-worlds-839a'
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'data', 'donations.json')
try:
    old = json.load(open(OUT))
except Exception:
    old = {'raised': 0, 'goal': 2000, 'donations': 0, 'currency': 'CAD', 'extra': 0}
req = urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36', 'Accept-Language': 'en-CA,en;q=0.9'})
try:
    html = urllib.request.urlopen(req, timeout=30).read().decode('utf-8', 'ignore')
    num = lambda pat: re.search(pat, html)
    cur = num(r'"currentAmount":\{[^}]*?"amount":([0-9.]+)')
    goal = num(r'"goalAmount":\{[^}]*?"amount":([0-9.]+)')
    cnt = num(r'"donationCount":([0-9]+)')
    ccy = num(r'"currentAmount":\{[^}]*?"currencyCode":"([A-Z]{3})"')
    if not cur or not goal:
        raise ValueError('amounts not found')
    new = dict(old)
    new.update(raised=float(cur.group(1)), goal=float(goal.group(1)), donations=int(cnt.group(1)) if cnt else old.get('donations', 0),
               currency=ccy.group(1) if ccy else 'CAD')
    if {k: new[k] for k in ('raised', 'goal', 'donations')} != {k: old.get(k) for k in ('raised', 'goal', 'donations')}:
        new['updated'] = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    new.setdefault('extra', 0)
    json.dump(new, open(OUT, 'w'), indent=1)
    print('ok', new)
except Exception as e:
    print('kept old file:', e)
