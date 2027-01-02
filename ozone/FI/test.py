"""Is the ozone layer above Finland getting thicker? Does it follow the weather, or storms from the Sun? Follows plan.md.
usage: python3 ozone/FI/test.py OZONE KP          OZONE: folder from fetch.py; KP: Kp_ap_since_1932.txt from GFZ
needs numpy, pandas. Writes result.json, stations.csv, normals.csv, years.csv and sample.csv. Under a minute."""
import glob, json, os, sys, zipfile
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RNG = np.random.default_rng(1987)


def ground(F, place):
    L = [l for l in zipfile.ZipFile(F + '/o3tot.zip').read('o3tot.dat').decode('latin1').splitlines() if l[:3] == place]
    d = pd.DataFrame(dict(day=[l[3:11] for l in L], v=pd.to_numeric([l[17:20] for l in L], errors='coerce'), kind=[l[23:25].strip() for l in L], no=[l[25:29].strip() for l in L]))
    d['day'] = pd.to_datetime(d.day, format='%Y%m%d'); return d[d.v.between(100, 700)]


def sat(F, name, sun=90):
    T = open(f'{F}/omi/{name}.txt').read().splitlines(); i = next(j for j, l in enumerate(T) if l.split()[:2] == ['Datetime', 'MJD2000']); R = [l.split() for l in T[i + 1:]]
    d = pd.DataFrame(dict(day=pd.to_datetime([r[0][:8] for r in R], format='%Y%m%d'), km=[float(r[9]) for r in R], sza=[float(r[10]) for r in R], v=[float(r[11]) for r in R])); d = d[(d.km <= 50) & d.v.between(100, 700)]; d = d[d.sza <= sun]; return full(d.groupby('day').v.mean())


def full(s): return s.reindex(pd.date_range(s.index[0].replace(month=1, day=1), s.index[-1].replace(month=12, day=31)))


def usual(s):
    """mean of each day of the year, smoothed over 31 days round the year"""
    g = s.groupby(np.minimum(s.index.day_of_year, 365)); a, n = g.sum(min_count=1).reindex(range(1, 366)).fillna(0).values, g.count().reindex(range(1, 366)).fillna(0).values; k = np.arange(-15, 16); i = (np.arange(365)[:, None] + k) % 365
    with np.errstate(all='ignore'): return np.where(n[i].sum(1) >= 60, a[i].sum(1) / n[i].sum(1), np.nan)


def odd(s): return s - usual(s)[np.minimum(s.index.day_of_year, 365) - 1]


def yearly(s, months=8, only=None):
    a = odd(s); m = a.resample('MS').mean().where(a.resample('MS').count() >= 15)
    if only: m = m[m.index.month == only]; return m.groupby(m.index.year).mean().dropna()
    g = m.groupby(m.index.year); return g.mean()[g.count() >= months]


def slope(x, y): return np.polyfit(x, y, 1)[0]


def trend(y, level, a, b, tries=10000):
    """slope per ten years in % of the level; chance from series with the same scatter and year-to-year memory, no slope"""
    y = y.loc[a:b]; x = y.index.values.astype(float); v = y.values; p = np.polyfit(x, v, 1); e = v - np.polyval(p, x); n = len(x); allx = np.arange(x[0], x[-1] + 1); k = (x - x[0]).astype(int)
    ee = pd.Series(e, index=x).reindex(allx).values; ok = np.isfinite(ee[1:] * ee[:-1]); r = max(0., float(np.sum(ee[1:][ok] * ee[:-1][ok]) / np.sum(e ** 2)) + 1 / n); r = min(r, .9); sd = e.std(ddof=2)
    w = RNG.standard_normal((tries, len(allx))); z = np.empty_like(w); z[:, 0] = w[:, 0]
    for j in range(1, len(allx)): z[:, j] = r * z[:, j - 1] + np.sqrt(1 - r * r) * w[:, j]
    z = z[:, k] * sd; c = x - x.mean(); null = z @ c / (c @ c); f = 1000 / level; lim = np.quantile(abs(null), .95)
    return dict(years=n, first=int(x[0]), last=int(x[-1]), percent_in_ten_years=round(p[0] * f, 2), chance_percent=round(100 * (1 + (abs(null) >= abs(p[0])).sum()) / (tries + 1), 2), range_95=[round((p[0] + q * lim) * f, 2) for q in (-1, 1)], memory=round(r, 2), found_nine_times_in_ten=round((lim - np.quantile(null, .1)) * f, 2))


def ranks(a): return pd.Series(a).rank().values
def near(s): return s - s.rolling(41, center=True, min_periods=21).mean()


def link(y, x):
    """rank correlation of two daily series on one calendar, and for every move of at least 60 days"""
    i = np.flatnonzero(np.isfinite(y)); r = ranks(y[i]); n = len(x); out = []
    for s in [0, *range(60, n - 60)]:
        w = x[(i + s) % n]; k = np.isfinite(w); q = np.argsort(np.argsort(w[k])); out.append(np.corrcoef(r[k], q)[0, 1])
    o = np.array(out); return dict(days=int((np.isfinite(y) & np.isfinite(x)).sum()), correlation=round(o[0], 3), chance_percent=round(100 * (1 + (abs(o[1:]) >= abs(o[0])).sum()) / len(o), 3), furthest_by_chance=round(abs(o[1:]).max(), 3))


def storms(kp, least, gap=10):
    L, last = [], None
    for t in kp.index[kp >= least]:
        if last is None or (t - last).days > gap: L.append(t)
        last = t
    return pd.DatetimeIndex(L)


def main(F, KP):
    import warnings; warnings.filterwarnings('ignore', 'Mean of empty slice')
    G = ground(F, '262'); day = lambda d: full(d.groupby('day').v.mean()); S, B = day(G[G.kind == '99']), day(G[(G.kind == '1') & (G.no == '37')]); J = day(ground(F, '404')); O = {n: sat(F, f) for n, f in (('Sodankylä', 'sodankyla_262'), ('Jokioinen', 'jokioinen_404'), ('Helsinki', 'helsinki_659'))}
    R = dict(days=dict(saoz=int(S.count()), brewer=int(B.count()), omi={k: int(v.count()) for k, v in O.items()}), instruments=sorted(map(list, {(a, b) for a, b in zip(G.kind, G.no)})))
    Y = yearly(S); lev = S.mean(); T = dict(main=trend(Y, lev, 2000, 2026), since_1990=trend(Y, lev, 1990, 2026)); yb = yearly(B, 5); T['brewer'] = trend(yb, B.mean(), 2000, 2026) if len(yb.loc[2000:]) > 7 else None
    for k, v in O.items(): T['omi_' + k] = trend(yearly(v, 7), v.mean(), 2005, 2026)
    mar = yearly(S, only=3); T['march'] = trend(mar, S[S.index.month == 3].mean(), 2000, 2026); R['trend'] = T; R['years'] = [[int(a), round(float(b), 1)] for a, b in Y.items()]; R['level'] = round(float(lev), 1)
    # after seeing the results: the instrument's number changes on the way, and it drifts against the satellite
    g = G[G.kind == '99'].groupby('no').day.agg(['min', 'max', 'count']); X = {'numbers': [[k, str(v['min'])[:10], str(v['max'])[:10], int(v['count'])] for k, v in g.iterrows()]}
    o = odd(O['Sodankylä']).reindex(S.index); u0 = odd(S); dd = (S - O['Sodankylä'].reindex(S.index)); m = dd.resample('MS').mean().where(dd.resample('MS').count() >= 10); dy = m.groupby(m.index.year).mean().dropna(); X['saoz_minus_satellite'] = trend(dy, lev, 2005, 2026)
    X['same_days_only'] = {}
    for n, w in (('saoz', u0.where(o.notna())), ('satellite', o.where(u0.notna()))):
        m = w.resample('MS').mean().where(w.resample('MS').count() >= 15); q = m.groupby(m.index.year); X['same_days_only'][n] = trend(q.mean()[q.count() >= 7], lev, 2005, 2026)
    X['march_satellite'] = [[int(y), round(float(v))] for y, v in (lambda s: s[s.index.month == 3].groupby(s[s.index.month == 3].index.year).mean().dropna())(O['Sodankylä']).items()]; X['without_one_year'] = (lambda L: [min(L), max(L)])([trend(Y.drop(y), lev, 2000, 2026, 2000)['chance_percent'] for y in Y.loc[2000:].index]); R['after_seeing'] = X
    P = pd.concat([pd.read_csv(f, header=None, names=['t', 'p']) for f in sorted(glob.glob(F + '/pressure/*.csv')) if os.path.getsize(f)]); P.index = pd.to_datetime(P.t).dt.tz_localize(None); P = P.p.where(P.p.between(850, 1100)); P = P.resample('D').mean().where(P.resample('D').count() >= 18).reindex(S.index)
    a, p = near(odd(S)), near(P); R['pressure'] = link(a.values, p.values); k = a.notna() & p.notna(); R['pressure'].update(first=str(p.first_valid_index())[:10], units_for_ten_hpa=round(10 * slope(p[k], a[k]), 1)); so, po = near(odd(O['Sodankylä'])).reindex(S.index), p; R['pressure']['satellite'] = link(so.values, po.values)
    hi, lo = p[k] >= p[k].quantile(.9), p[k] <= p[k].quantile(.1); R['pressure']['highest_tenth_minus_lowest_tenth_percent'] = round(100 * float(a[k][hi].mean() - a[k][lo].mean()) / lev, 1)
    K = pd.read_csv(KP, sep=r'\s+', comment='#', header=None, usecols=[0, 1, 2, 7]); K = K[K[7] >= 0]; K = K.groupby(pd.to_datetime(dict(year=K[0], month=K[1], day=K[2])))[7].max().reindex(S.index); u = odd(S).values / usual(S)[np.minimum(S.index.day_of_year, 365) - 1] * 100; n = len(u)
    def after(i):
        g = lambda d: (lambda w: np.where(np.isfinite(w).sum(-1) >= 3, np.nanmean(w, -1), np.nan))(u[(i[..., None] + d) % n]); return g(np.arange(5)) - g(np.arange(-5, 0))
    def one(least):
        i = S.index.get_indexer(storms(K[S.first_valid_index():], least)); v = after(i); N = np.array([np.nanmean(after((i + s) % n)) for s in RNG.integers(60, n - 60, 10000)]); m = np.nanmean(v); return dict(storms=int(np.isfinite(v).sum()), change_percent=round(float(m), 2), chance_percent=round(100 * (1 + (abs(N) >= abs(m)).sum()) / 10001, 2), found_nine_times_in_ten=round(float(np.quantile(abs(N), .99) - np.quantile(N, .1)), 2))
    R['storms'] = dict(main=one(7), very_big=one(8))
    # described
    both = pd.DataFrame(dict(s=S, b=B, o=O['Sodankylä'])); q = lambda a, b: (lambda d: dict(days=len(d), middle_difference_percent=round(float(100 * ((d[a] - d[b]) / d[b]).median()), 1), correlation=round(float(d[a].corr(d[b])), 3)))(both[[a, b]].dropna()); R['agree'] = dict(saoz_omi=q('s', 'o'), saoz_brewer=q('s', 'b'), brewer_omi=q('b', 'o'))
    d = both[['s', 'o']].dropna(); e = 100 * (d.s / d.o - 1); R['saoz_against_omi_by_year'] = [[int(y), round(float(v), 1)] for y, v in e.groupby(e.index.year).median().items()]; d = both[['s', 'b']].dropna(); e = 100 * (d.s / d.b - 1); R['saoz_against_brewer_by_year'] = [[int(y), round(float(v), 1), int(c)] for y, v, c in zip(*(lambda g: (g.median().index, g.median(), g.count()))(e.groupby(e.index.year)))]
    R['usual_year'] = dict(saoz=[round(float(v)) if np.isfinite(v) else None for v in usual(S)[14::30][:12]]); R['march_by_year'] = [[int(y), round(float(v) + float(S[S.index.month == 3].mean()))] for y, v in mar.items()]
    R['extremes'] = dict(thickest=[str(S.idxmax())[:10], round(float(S.max()))], thinnest=[str(S.idxmin())[:10], round(float(S.min()))], five_thinnest=[[str(t)[:10], round(float(v))] for t, v in S.nsmallest(5).items()]); R['saoz_days_by_month'] = [int(v) for v in S.groupby(S.index.month).count()]
    st, nm = [], []
    for i, name, la, lo, s, what in (('262', 'Sodankylä', 67.3638, 26.6304, S, 'ground, SAOZ'), ('404', 'Jokioinen', 60.82, 23.5, O['Jokioinen'], 'satellite, OMI'), ('659', 'Helsinki', 60.32, 24.97, O['Helsinki'], 'satellite, OMI')):
        z = s.dropna(); w = z if i == '262' else sat(F, {'404': 'jokioinen_404', '659': 'helsinki_659'}[i], 80).dropna(); st.append([i, name, la, lo, what, str(z.index[0])[:10], str(z.index[-1])[:10], len(z), round(z.mean()), round(w.max()), str(w.idxmax())[:10], round(w.min()), str(w.idxmin())[:10]]); g = z.groupby(z.index.month); nm += [[i, m, int(c), round(v)] for (m, v), c in zip(g.mean().items(), g.count()) if c >= 60]
        pd.DataFrame(dict(year=[t.year for t in z.index], month=[t.month for t in z.index], v=z.values)).groupby(['year', 'month']).v.agg(['count', 'mean']).query('count>=10').round(0).astype(int).reset_index().assign(station=i).to_csv(f'{F}/months-{i}.csv', index=False)
    pd.DataFrame(st, columns='id,name,lat,lon,how,first,last,days,mean,high,high_date,low,low_date'.split(',')).to_csv(HERE + '/stations.csv', index=False); pd.DataFrame(nm, columns=['station', 'month', 'days', 'mean']).to_csv(HERE + '/normals.csv', index=False)
    pd.concat([pd.read_csv(f'{F}/months-{i}.csv') for i in ('262', '404', '659')])[['station', 'year', 'month', 'count', 'mean']].rename(columns={'count': 'days'}).to_csv(HERE + '/months.csv', index=False); z = S['2026'].dropna().round(0).astype(int); pd.DataFrame(dict(station='262', date=z.index.strftime('%Y-%m-%d'), dobson_units=z.values)).to_csv(HERE + '/sample.csv', index=False)
    json.dump(R, open(HERE + '/result.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps(R, ensure_ascii=False))


if __name__ == '__main__': main(*sys.argv[1:3])
