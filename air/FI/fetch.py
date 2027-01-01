"""Air quality in Finland: hourly values from the towns' and the Finnish Meteorological Institute's stations. CC BY 4.0, no key.
usage: python3 air/FI/fetch.py OUTDIR [first year]          One file a week: OUTDIR/NETWORK/YYYY-MM-DD.csv.gz. Finished weeks already there are not asked for again.
The service allows 1,000 requests in 5 minutes for each address, so this asks at most 2 a second, 4 at a time."""
import datetime as D, gzip, os, re, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
U = 'https://opendata.fmi.fi/wfs?service=WFS&version=2.0.0&request=getFeature&storedquery_id={}::observations::airquality::hourly::multipointcoverage&parameters={}&bbox=19,59,32,71&starttime={}T00:00:00Z&endtime={}T23:00:00Z'
WHAT = ['PM25_PT1H_avg', 'PM10_PT1H_avg', 'NO2_PT1H_avg', 'O3_PT1H_avg']
OUT, FIRST = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1985
LOCK, NEXT = threading.Lock(), [0.]


def turn():
    with LOCK:
        t = max(time.time(), NEXT[0]); NEXT[0] = t + .5
    time.sleep(max(0, t - time.time()))


def week(a):
    net, d = a; p = f'{OUT}/{net}/{d}.csv.gz'
    if os.path.exists(p) and d + D.timedelta(days=6) < D.date.today():
        return 0
    for k in range(5):
        turn()
        try:
            t = urllib.request.urlopen(U.format(net, ','.join(WHAT), d, d + D.timedelta(days=6)), timeout=90).read().decode(); break
        except (OSError, ValueError) as e:
            if k == 4:
                return f'FAILED {net} {d} {e}'
            time.sleep(60 if getattr(e, 'code', 0) == 429 else 8 * (k + 1))
    q, v = re.search(r'<gmlcov:positions>(.*?)</', t, re.S), re.search(r'doubleOrNilReasonTupleList>(.*?)</', t, re.S); R = []
    if q:
        P, V = ([x.split() for x in m.group(1).split('\n') if x.strip()] for m in (q, v)); assert len(P) == len(V)
        names = re.findall(r'<swe:field name="([^"]+)"', t); assert names == WHAT, names
        R = [f"{la},{lo},{s},{','.join('' if x == 'NaN' else x for x in z)}" for (la, lo, s), z in zip(P, V) if any(x != 'NaN' for x in z)]
    N = {tuple(f'{float(x):.5f}' for x in c.split()[:2]) + (n.strip(),) for n, c in re.findall(r'<gml:name>([^<]+)</gml:name>\s*<gml:pos>([^<]+)</gml:pos>', t)}
    with LOCK:
        with open(f'{OUT}/places.csv', 'a') as f: f.writelines(f'{net};{a};{b};{n}\n' for a, b, n in sorted(N))
    with gzip.open(p + '.part', 'wt') as f:
        f.write('lat,lon,epoch,pm25,pm10,no2,o3\n' + '\n'.join(R) + '\n')
    os.replace(p + '.part', p); return len(R)


if __name__ == '__main__':
    for n in ('urban', 'fmi'): os.makedirs(f'{OUT}/{n}', exist_ok=True)
    a, end, W = D.date(1994, 1, 1) - D.timedelta(days=7 * ((D.date(1994, 1, 1) - D.date(FIRST, 1, 1)).days // 7)), D.date.today() - D.timedelta(days=1), []
    while a <= end: W += [(n, a) for n in ('urban', 'fmi')]; a += D.timedelta(days=7)
    with ThreadPoolExecutor(4) as X: R = list(X.map(week, W))
    bad = [r for r in R if isinstance(r, str)]; print(len(W), 'weeks,', sum(r for r in R if not isinstance(r, str)), 'rows,', len(bad), 'failed', bad[:5]); sys.exit(bool(bad))
