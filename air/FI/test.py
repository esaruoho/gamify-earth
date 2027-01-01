"""How much do New Year's fireworks dirty Finland's air, is there less traffic smoke at weekends, and has the air become cleaner? Follows plan.md.
usage: python3 air/FI/test.py AIR     AIR: the folder of fetch.py, after gather.py. Needs numpy, pandas. Writes result.json. About a minute."""
import json, os, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
HERE, DAY = os.path.dirname(os.path.abspath(__file__)), 86400


def nights(d, c, lat=None):
    """Mean of 00-03 Finnish winter time for every night and station. A value is stamped at the end of its hour, so these are 23, 00 and 01 UTC."""
    h = d.epoch.values // 3600; q = d[((h + 1) % 24 < 3) & d[c].notna().values]
    if lat is not None: q = q[q.s.astype(str).map(lat).values]
    g = q.groupby([q.s.cat.codes.rename('s'), ((q.epoch + 3600) // DAY).rename('t')])[c].agg(['mean', 'count']); g = g[g['count'] >= 2]['mean'].unstack('s')
    return g.reindex(range(int(g.index.min()), int(g.index.max()) + 1))


def excess(N):
    """For every night: each station against the same hours 2 to 5 nights before and after. Returns the middle value over stations, and how many"""
    A = np.stack([N.shift(j).values for j in (2, 3, 4, 5, -2, -3, -4, -5)]); k = np.isfinite(A).sum(0); m = np.where(k >= 4, np.nansum(A, 0) / np.maximum(k, 1), np.nan); E = N.values - m; n = np.isfinite(E).sum(1)
    return pd.Series([np.nanmedian(r) if c else np.nan for r, c in zip(E, n)], N.index), pd.Series(n, N.index), pd.DataFrame(E, N.index, N.columns), pd.DataFrame(m, N.index, N.columns)


tt = lambda y, m, d: int(pd.Timestamp(y, m, d).timestamp() // DAY)


def fireworks(a):
    F, c, side, seed = a; d = pd.read_pickle(F + '/all.pkl')[['s', 'epoch', c]]; lat = None
    if side: L = pd.read_pickle(F + '/stations.pkl').lat; lat = ((L < 62) if side == 'south' else (L >= 62)).to_dict()
    N = nights(d, c, lat); e, n, E, M = excess(N); g = np.random.default_rng(seed); Y, V, null = [], [], []
    for y in range(1986, 2028):
        t = tt(y, 1, 1)
        if t not in e.index or n[t] < 5 or not np.isfinite(e[t]): continue
        C = [k for k in range(tt(y - 1, 11, 10), tt(y, 2, 20) + 1) if abs(k - t) >= 10 and k in e.index and n[k] >= 5]
        if len(C) < 20: continue
        Y.append([y, int(n[t]), round(float(e[t]), 1), round(float(np.nanmedian(N.loc[t])), 1), round(float(np.nanmedian(M.loc[t])), 1)]); V.append(e[t]); null.append(g.choice(e[C].values, 10000))
    null = np.mean(null, 0); v = float(np.mean(V)); r = dict(years=len(Y), first=Y[0][0], extra=round(v, 2), chance_percent=round(100 * (1 + (null >= v).sum()) / 10001, 2), highest_by_chance=round(float(null.max()), 2), years_above_zero=int(sum(q > 0 for q in V)), by_year=Y)
    if c == 'pm25' and not side:
        q = d[d.epoch.between(0, 2e9)]; h = q.epoch.values // 3600; W = []
        ny = np.array([tt(y, 1, 1) * 24 for y in range(1986, 2028)]); k = np.searchsorted(ny, h + 48) - 1; off = h - ny[np.clip(k, 0, None)]; w = (k >= 0) & (off >= -12) & (off < 36) & q[c].notna().values; z = q[w].assign(o=off[w] + 2, y=1986 + k[w])
        big = z[(z.o >= -2) & (z.o <= 8)].nlargest(300, c).drop_duplicates(['s', 'y']).head(10); r['biggest_hours'] = [[str(a), int(b), round(float(u)), int(o)] for a, b, u, o in zip(big.s, big.y, big[c], big.o)]
        late = z[z.y >= 2010]; r['hours'] = [[int(o), round(float(v), 1)] for o, v in late.groupby('o')[c].mean().items()]
    return f"{c}{' ' + side if side else ''}", r


def days(d, c, least=18):
    q = d[d[c].notna()]; g = q.groupby([q.s.cat.codes.rename('s'), ((q.epoch + 7199 - 3600 + 1) // DAY).rename('t')])[c].agg(['mean', 'count']); return g[g['count'] >= least]['mean']


def weekend(a):
    F, seed = a; D = days(pd.read_pickle(F + '/all.pkl')[['s', 'epoch', 'no2']], 'no2').reset_index(name='v'); D['w'] = (D.t + 3) // 7; D['e'] = (D.t + 3) % 7 >= 5
    g = D.groupby(['s', 'w', 'e']).v.agg(['mean', 'count']).unstack('e'); k = (g['count'][True] == 2) & (g['count'][False] >= 4); g = g['mean'][k]; x = (g[True] - g[False]).groupby('w').agg(['median', 'count']); x = x[x['count'] >= 5]; b = g[False].groupby('w').median().reindex(x.index)
    yr = pd.to_datetime((x.index.values * 7 - 3) * DAY, unit='s').year; Y = pd.DataFrame(dict(d=x['median'].values, b=b.values)).groupby(yr).agg(['mean', 'count']); Y = Y[Y['d']['count'] >= 40]
    v = x['median'].values; rng = np.random.default_rng(seed); null = np.array([(rng.choice([-1, 1], len(v)) * v).mean() for _ in range(10000)]); wd = D.groupby((D.t + 3) % 7).v.mean()
    return 'weekend', dict(weeks=len(v), change=round(float(v.mean()), 2), percent=round(100 * float(v.mean() / b.mean()), 1), chance_percent=round(100 * (1 + (abs(null) >= abs(v.mean())).sum()) / 10001, 2), weeks_lower_percent=round(100 * float((v < 0).mean()), 1), by_year=[[int(y), round(100 * r['d']['mean'] / r['b']['mean'], 1)] for y, r in Y.iterrows()])


def trend(a):
    F, c, seed = a; D = days(pd.read_pickle(F + '/all.pkl')[['s', 'epoch', c]], c).reset_index(name='v'); D['y'] = pd.to_datetime(D.t * DAY, unit='s').dt.year; q = D.groupby(['s', 'y']).v.agg(['mean', 'count']).reset_index(); q = q[(q['count'] >= 274) & (q['mean'] > .2)]; q['v'] = np.log(q['mean'])
    def curve(q):
        q = q[q.groupby('s').y.transform('size') >= 3]; q = q[q.groupby('y').s.transform('size') >= 4]; s, S = pd.factorize(q.s); y, Y = pd.factorize(q.y, sort=True); M = np.zeros((len(q), len(S) + len(Y))); k = np.arange(len(q)); M[k, s] = 1; M[k, len(S) + y] = 1; w = np.linalg.lstsq(M, q.v.values, rcond=None)[0][len(S):]; return np.asarray(Y, int), w, len(S)
    Y, w, ns = curve(q); k = Y >= 2005; x, v = Y[k].astype(float), w[k]; p = np.polyfit(x, v, 1); r = v - np.polyval(p, x); ph = max(0., float(np.corrcoef(r[1:], r[:-1])[0, 1])); sd = r.std(ddof=2); g = np.random.default_rng(seed); e = g.normal(0, sd, (10000, len(x)))
    for i in range(1, len(x)): e[:, i] = ph * e[:, i - 1] + np.sqrt(1 - ph * ph) * e[:, i]
    sl = np.polyfit(x, e.T, 1)[0]; ref = w[Y == 2005][0]; town = float(np.exp(q[q.y >= 2022].v).mean()) if len(q) else None
    return c, dict(stations=ns, years=f'{int(x[0])}-{int(x[-1])}', percent_a_year=round(100 * (np.exp(p[0]) - 1), 2), whole_change_percent=round(100 * (np.exp(p[0] * (x[-1] - x[0])) - 1)), range_95=[round(100 * (np.exp(p[0] + j * 1.96 * sl.std()) - 1), 2) for j in (-1, 1)], chance_percent=round(100 * (1 + (abs(sl) >= abs(p[0])).sum()) / 10001, 2), memory=round(ph, 2), curve=[[int(a), round(100 * float(np.exp(b - ref)), 1)] for a, b in zip(Y, w)], mean_2022_on=round(town, 1))


if __name__ == '__main__':
    F = sys.argv[1]
    with ProcessPoolExecutor(5) as X:
        fw = [X.submit(fireworks, (F, c, s, i)) for i, (c, s) in enumerate([('pm25', ''), ('pm10', ''), ('pm25', 'south'), ('pm25', 'north')])]; we = X.submit(weekend, (F, 11)); tr = [X.submit(trend, (F, c, 21 + i)) for i, c in enumerate(('no2', 'pm25', 'pm10', 'o3'))]
        R = dict(fireworks=dict(f.result() for f in fw), weekend=we.result()[1], trend=dict(f.result() for f in tr))
    json.dump(R, open(HERE + '/result.json', 'w'), indent=1); print(json.dumps(R))
