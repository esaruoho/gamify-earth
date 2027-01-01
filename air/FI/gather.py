"""Puts the weekly files of fetch.py into one table. usage: python3 air/FI/gather.py AIR     Writes AIR/all.pkl and AIR/stations.pkl. Needs numpy, pandas."""
import datetime as D, glob, os, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
F = sys.argv[1] if len(sys.argv) > 1 else '.'
COL = ['pm25', 'pm10', 'no2', 'o3']


def part(fs): return pd.concat([pd.read_csv(f, dtype={'epoch': 'int64', **{c: 'float32' for c in COL}}).assign(net=f.split('/')[-2]) for f in fs])


if __name__ == '__main__':
    fs = sorted(glob.glob(F + '/urban/*.gz') + glob.glob(F + '/fmi/*.gz'))
    with ProcessPoolExecutor(6) as X: d = pd.concat(X.map(part, [fs[i::24] for i in range(24)]), ignore_index=True)
    d['k'] = d.groupby(['lat', 'lon']).ngroup(); u = d.drop_duplicates('k').set_index('k'); d['k'] = d.k.map(u.lat.map('{:.5f}'.format) + ',' + u.lon.map('{:.5f}'.format)); n0 = len(d)
    d = d.sort_values('net').drop_duplicates(['k', 'epoch']); print('same hour twice, dropped:', n0 - len(d))
    p = pd.read_csv(F + '/places.csv', sep=';', names=['net', 'lat', 'lon', 'name']).drop_duplicates(); p['k'] = p.groupby(['lat', 'lon']).ngroup(); u = p.drop_duplicates('k').set_index('k'); p['k'] = p.k.map(u.lat.map('{:.5f}'.format) + ',' + u.lon.map('{:.5f}'.format))
    d['s'] = pd.Categorical(d.k); bad = {c: int(((d[c] < -10) | (d[c] > 1500)).sum()) for c in COL}
    for c in COL: d.loc[(d[c] < -10) | (d[c] > 1500), c] = np.nan
    print('left out, under -10 or over 1500:', bad); d = d[['s', 'epoch', *COL, 'net']].sort_values(['s', 'epoch']).reset_index(drop=True); d['net'] = pd.Categorical(d.net)
    d.to_pickle(F + '/all.pkl'); g = p.groupby('k').agg(names=('name', lambda v: ' / '.join(sorted(set(v)))), net=('net', 'first'), lat=('lat', 'first'), lon=('lon', 'first')); g.to_pickle(F + '/stations.pkl')
    assert set(d.s.cat.categories) <= set(g.index)
    print(len(d), 'rows', d.s.nunique(), 'places', len(g)); y = pd.to_datetime(d.epoch, unit='s').dt.year; print(pd.concat([d.groupby(y).s.nunique().rename('places')] + [d[d[c].notna()].groupby(y).s.nunique().rename(c) for c in COL], axis=1).T.to_string())
