"""stations.csv, normals.csv, hours.csv, sample.csv and more for result.json. usage: python3 air/FI/tables.py AIR     after test.py. Needs numpy, pandas."""
import json, os, re, sys
import numpy as np, pandas as pd
HERE, DAY, COL = os.path.dirname(os.path.abspath(__file__)), 86400, ['pm25', 'pm10', 'no2', 'o3']; F = sys.argv[1]
d = pd.read_pickle(F + '/all.pkl'); P = pd.read_pickle(F + '/stations.pkl'); d['t'] = (d.epoch + 3600) // DAY; d['c'] = d.s.cat.codes
when = lambda e: pd.Timestamp(int(e), unit='s').strftime('%Y-%m-%dT%H:%MZ'); A, N, H, W = [], [], [], {}
D = {}
for c in COL: g = d[d[c].notna()].groupby(['c', 't'])[c].agg(['mean', 'count']); D[c] = g[g['count'] >= 18]['mean']
SHORT = re.compile(r'\s+')
new = d.epoch.max() - 30 * DAY
for i, k in enumerate(d.s.cat.categories):
    q = d[d.c == i]; p = P.loc[k]; n = {c: int(q[c].notna().sum()) for c in COL}
    if max(n.values()) < 180 * 24: continue
    r = dict(id=k, name=SHORT.sub(' ', p['names'].split(' / ')[-1]), lat=p.lat, lon=p.lon, first=when(q.epoch.min())[:10], last=when(q.epoch.max())[:10], measuring=int(q.epoch.max() > new), hours=len(q))
    for c in COL:
        v = D[c].loc[i] if i in D[c].index.get_level_values(0) else pd.Series(dtype=float); ok = len(v) >= 180
        r[c + '_usual'] = round(float(v.median()), 1) if ok else ''; r[c + '_worst_day'] = round(float(v.max())) if ok else ''; r[c + '_worst_date'] = str(pd.Timestamp(int(v.idxmax()) * DAY, unit='s'))[:10] if ok else ''
        if ok and q.epoch.max() > new:
            m = pd.to_datetime(v.index * DAY, unit='s').month; g = v.groupby(np.asarray(m)).agg(['median', 'count'])
            N += [dict(station=k, what=c, month=int(a), days=int(b['count']), middle=round(float(b['median']), 1)) for a, b in g.iterrows() if b['count'] >= 20]
    A.append(r)
pd.DataFrame(A).to_csv(HERE + '/stations.csv', index=False); pd.DataFrame(N).to_csv(HERE + '/normals.csv', index=False)
R = json.load(open(HERE + '/result.json')); R['hours'] = len(d); R['places_ever'] = int(d.s.nunique()); R['first'] = when(d.epoch.min()); R['last'] = when(d.epoch.max()); R['values'] = {c: int(d[c].notna().sum()) for c in COL}
q = d[d.epoch >= pd.Timestamp('2015-01-01').timestamp()]; mo = pd.to_datetime(q.epoch - 1800 + 7200, unit='s'); R['year_shape'] = {c: [round(float(x), 1) for x in q.groupby(mo.dt.month.values)[c].mean()] for c in COL}
# clock hours in Finland, with summer time
loc = pd.to_datetime(q.epoch - 1800, unit='s', utc=True).dt.tz_convert('Europe/Helsinki'); wk = loc.dt.dayofweek.values < 5; R['day_shape_weekdays'] = {c: [round(float(x), 1) for x in q[wk].groupby(loc.dt.hour.values[wk])[c].mean()] for c in COL}; R['day_shape_weekends'] = {c: [round(float(x), 1) for x in q[~wk].groupby(loc.dt.hour.values[~wk])[c].mean()] for c in COL}
s = D['pm10'].reset_index(name='v'); s['m'] = pd.to_datetime(s.t * DAY, unit='s').dt.month; s['y'] = pd.to_datetime(s.t * DAY, unit='s').dt.year; R['spring_dust'] = [round(float(s[s.m.isin([3, 4])].v.mean()), 1), round(float(s[~s.m.isin([3, 4])].v.mean()), 1)]
s = D['pm25'].reset_index(name='v'); s['y'] = pd.to_datetime(s.t * DAY, unit='s').dt.year; R['share_days_over_15'] = {int(y): round(100 * float((g.v > 15).mean()), 1) for y, g in s.groupby('y') if len(g) > 3000}
for c in COL:
    b = D[c].nlargest(400).reset_index(name='v'); L = []
    for _, x in b.iterrows():
        if all(abs(x.t - y[3]) > 3 for y in L): L.append([P.loc[d.s.cat.categories[int(x.c)], 'names'].split(' / ')[-1], str(pd.Timestamp(int(x.t) * DAY, unit='s'))[:10], round(float(x.v)), x.t])
        if len(L) == 5: break
    R.setdefault('worst_days', {})[c] = [y[:3] for y in L]
med = {c: D[c].groupby('t').agg(['median', 'count']) for c in ('pm25',)}; m = med['pm25']; m = m[m['count'] >= 8]['median'].nlargest(8); R['worst_days_whole_country_pm25'] = [[str(pd.Timestamp(int(t) * DAY, unit='s'))[:10], round(float(v), 1)] for t, v in m.items()]
json.dump(R, open(HERE + '/result.json', 'w'), indent=1)
k = max((r for r in A if r['measuring'] and r['pm25_usual'] != '' and r['name'].startswith('Helsinki')), key=lambda r: r['hours'])['id']; q = d[(d.s == k) & (d.epoch >= pd.Timestamp('2026-12-20').timestamp())].head(1000); q.assign(station=k, time_utc=[when(e) for e in q.epoch])[['station', 'time_utc', *COL]].to_csv(HERE + '/sample.csv', index=False)
print(len(A), 'stations', sum(r['measuring'] for r in A), 'measuring', len(N), 'normals'); print(json.dumps({k: R[k] for k in R if k not in ('fireworks', 'weekend', 'trend')}, ensure_ascii=False))
