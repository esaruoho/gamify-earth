"""Cosmic radiation at Oulu: hourly counts from the Oulu Cosmic Ray Station, April 1964 onwards, one file a year.
Research, education and public non-commercial use only, with credit: https://cosmicrays.oulu.fi/readme.html
usage: python3 cosmic/FI/fetch.py OUTDIR          A finished year already in OUTDIR is not asked for again."""
import datetime, os, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
URL = 'https://cosmicrays.oulu.fi/webform/onlinequery.cgi?'
OUT = sys.argv[1]; NOW = datetime.datetime.now(datetime.timezone.utc)
os.makedirs(OUT, exist_ok=True)


def year(y):
    p = f'{OUT}/{y}.csv'
    if os.path.exists(p) and y < NOW.year:
        return y, 'held'
    q = dict(station='OULU', startday='01', startmonth='01', startyear=y, starttime='00:00', endday='31', endmonth='12', endyear=y, endtime='23:30', resolution=60, outputmode='csv')
    for wait in (5, 20, None):
        try:
            t = urllib.request.urlopen(URL + urllib.parse.urlencode(q), timeout=50).read().decode()
            if not t.startswith('Timestamp,'):
                raise ValueError('not a table: ' + t[:80])
            open(p + '.part', 'w').write(t); os.replace(p + '.part', p)
            return y, t.count('\n') - 1
        except (OSError, ValueError) as e:
            if wait is None:
                return y, f'FAILED {e}'
            time.sleep(wait)


with ThreadPoolExecutor(2) as ex:        # a small university server: two at a time
    R = list(ex.map(year, range(1964, NOW.year + 1)))
print(R); sys.exit(any('FAILED' in str(n) for _, n in R))
