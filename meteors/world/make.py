"""The Global Meteor Network's yearly files, cut into countries. needs numpy, pandas, shapely.
usage: python3 meteors/world/make.py FOLDER          FOLDER: 2018.txt.gz ... the yearly files of globalmeteornetwork.org/data/traj_summary_data/
Writes FOLDER/out/XX.csv.gz (every meteor whose path's middle is over the country), and waiting.csv and showers.csv beside this file.
You do not need the yearly files: the finished countries are on the project's release page. Please take those, and spare the network's server."""
import glob, gzip, json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd, shapely
from shapely.geometry import Polygon
from shapely.ops import unary_union
H = os.path.dirname(os.path.abspath(__file__)); B = json.load(open(H + '/../../data/borders.json', encoding='utf-8'))
USE = {0: 'id', 2: 'time', 4: 'shower', 15: 'speed_km_s', 63: 'lat1', 65: 'lon1', 67: 'height1_km', 69: 'lat2', 71: 'lon2', 73: 'height2_km', 75: 'seconds', 76: 'magnitude', 79: 'mass_kg', 85: 'cameras'}


def year(f):
    d = pd.read_csv(f, sep=';', comment='#', header=None, names=range(86), usecols=list(USE), skipinitialspace=True, encoding_errors='replace').rename(columns=USE)
    for c in d.columns.difference(['id', 'time', 'shower', 'cameras']): d[c] = pd.to_numeric(d[c], errors='coerce')
    for c in ('id', 'time', 'shower', 'cameras'): d[c] = d[c].astype(str).str.strip()
    d = d.dropna(subset=['lat1', 'lon1', 'lat2', 'lon2']).drop_duplicates('id'); d['time'] = d.time.str[:19]; d['shower'] = d.shower.where(d.shower != '...', 'SPO')
    K = list(B); T = shapely.STRtree([unary_union([Polygon(r).buffer(0) for r in B[k]['rings']]) for k in K]); i, j = T.query(shapely.points((d.lon1 + d.lon2) / 2, (d.lat1 + d.lat2) / 2), predicate='within'); cc = np.full(len(d), '', object); cc[i] = np.array(K, object)[j]; d['cc'] = cc; return d


def save(q): k, g, p = q; g.drop(columns='cc').to_csv(p, index=False, lineterminator='\n', float_format='%.7g'); return k


if __name__ == '__main__':
    P = sys.argv[1].rstrip('/') + '/'; os.makedirs(P + 'out', exist_ok=True)
    with ProcessPoolExecutor(5) as X: d = pd.concat(list(X.map(year, sorted(glob.glob(P + '20*.txt.gz'), key=os.path.getsize, reverse=True))), ignore_index=True)
    d = d.drop_duplicates('id').sort_values('time', kind='stable').reset_index(drop=True)
    with ProcessPoolExecutor(5) as X: list(X.map(save, [(k, g, f'{P}out/{k}.csv.gz') for k, g in d[d.cc != ''].groupby('cc')]))
    c = d[d.cc != ''].groupby('cc').agg(meteors=('id', 'size'), first=('time', 'min'), last=('time', 'max')).sort_values('meteors', ascending=False); c['nights'] = d[d.cc != ''].assign(n=d.time.str[:10]).groupby('cc').n.nunique()
    c.insert(0, 'country', [B[k]['name'] for k in c.index]); c['first'] = c['first'].str[:10]; c['last'] = c['last'].str[:10]; c.to_csv(H + '/waiting.csv', index_label='code', lineterminator='\n')
    # the showers: when each is at its strongest against the meteors of no shower, by where the Earth is on its way (solar longitude, J2000)
    def sl(t): D = (t - np.datetime64('2000-01-01T12:00:00')) / np.timedelta64(1, 'D'); g = np.radians((357.5291 + .98560028 * D) % 360); return (280.4665 + .98564736 * D + 1.9148 * np.sin(g) + .02 * np.sin(2 * g) - .01397 * D / 365.25) % 360
    d['sl'] = sl(pd.to_datetime(d.time).values.astype('datetime64[s]')); b = np.floor(d.sl).astype(int); spo = np.bincount(b[d.shower == 'SPO'], minlength=360); day = pd.date_range('2027-01-01', '2027-12-31').values.astype('datetime64[s]') + np.timedelta64(12, 'h'); date = lambda q: str(day[np.abs((sl(day) - q + 180) % 360 - 180).argmin()])[5:10]; N = {}
    if os.path.exists(H + '/names.csv'): N = dict(pd.read_csv(H + '/names.csv', keep_default_na=False).values)
    R = []
    for s, g in d[d.shower != 'SPO'].groupby('shower'):
        if len(g) < 1500: continue
        c = np.bincount(np.floor(g.sl).astype(int), minlength=360) / np.maximum(spo, 1); k = int(c.argmax()); lo = hi = 0
        while c[(k + lo - 1) % 360] > c[k] * .1 and lo > -90: lo -= 1
        while c[(k + hi + 1) % 360] > c[k] * .1 and hi < 90: hi += 1
        R.append((s, N.get(s, ''), len(g), date(k + .5), date(k + lo + .5), date(k + hi + .5), round(100 * c[k] / (1 + c[k])), round(g.speed_km_s.median())))
    pd.DataFrame(R, columns=['code', 'name', 'meteors', 'peak', 'from', 'to', 'share_at_peak_pct', 'speed_km_s']).sort_values('share_at_peak_pct', ascending=False).to_csv(H + '/showers.csv', index=False, lineterminator='\n'); print(len(d), 'meteors,', int((d.cc != '').sum()), 'over', d[d.cc != ''].cc.nunique(), 'countries,', len(R), 'showers')
