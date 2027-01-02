"""The ozone layer above Finland: the world ozone archive's daily file, NASA's satellite values for three Finnish places, and the air pressure at Sodankylä. No key.
usage: python3 ozone/FI/fetch.py OUTDIR          About 20 MB and four minutes. Files already there are not asked for again, so delete those you want fresh."""
import datetime as D, gzip, io, os, re, sys, threading, time, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
WOUDC = 'https://woudc.org/archive/Summaries/TotalOzone/Daily_Summary/o3tot.zip'
OMI = 'https://avdc.gsfc.nasa.gov/pub/data/satellite/Aura/OMI/V03/L2OVP/OMTO3/aura_omi_l2ovp_omto3_col4_v8.5_{}.txt'
FMI = 'https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id=fmi::observations::weather::hourly::simple&fmisid=101932&parameters=PA_PT1H_AVG&starttime={}T00:00:00Z&endtime={}T23:00:00Z'
OUT = sys.argv[1]; LOCK, NEXT = threading.Lock(), [0.]


def get(u, pause=0):
    for k in range(5):
        with LOCK: t = max(time.time(), NEXT[0]); NEXT[0] = t + pause
        time.sleep(max(0, t - time.time()))
        try: return urllib.request.urlopen(u, timeout=90).read()
        except OSError as e:
            if k == 4: raise
            time.sleep(60 if getattr(e, 'code', 0) == 429 else 8 * (k + 1))


def month(a):
    p = f'{OUT}/pressure/{a:%Y-%m}.csv'
    if os.path.exists(p): return
    t = get(FMI.format(a, min((a + D.timedelta(days=32)).replace(day=1) - D.timedelta(days=1), D.date.today())), .5).decode()
    R = re.findall(r'<BsWfs:Time>([^<]+)</BsWfs:Time>.*?<BsWfs:ParameterValue>([^<]+)<', t, re.S); open(p, 'w').writelines(f'{x},{v}\n' for x, v in R if v != 'NaN')


if __name__ == '__main__':
    for n in ('omi', 'pressure'): os.makedirs(f'{OUT}/{n}', exist_ok=True)
    p = OUT + '/o3tot.zip'
    if not os.path.exists(p): open(p, 'wb').write(get(WOUDC))
    for n in ('sodankyla_262', 'jokioinen_404', 'helsinki_659'):
        p = f'{OUT}/omi/{n}.txt'
        if not os.path.exists(p): open(p, 'wb').write(get(OMI.format(n)))
    with ThreadPoolExecutor(4) as X: list(X.map(month, [D.date(y, m, 1) for y in range(1990, 2027) for m in range(1, 13)]))
    print('pressure: months with values', sum(os.path.getsize(f'{OUT}/pressure/{f}') > 0 for f in os.listdir(OUT + '/pressure')))
