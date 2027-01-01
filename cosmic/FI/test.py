"""Does a storm from the Sun shield Finland from cosmic radiation, and does lightning follow it? Follows plan.md.
usage: python3 cosmic/FI/test.py COSMIC KP LIGHTNING     COSMIC: folder with hourly/ and domc/ from fetch.py, and gle.txt (the station's page GLE.html as text); KP: Kp_ap_since_1932.txt from GFZ; LIGHTNING: .npy of ground strikes, columns latitude, longitude, seconds since 1970
needs numpy, pandas. Writes result.json, years.csv, normals.csv, stations.csv, sample.csv, and days.csv into COSMIC. About half a minute."""
import glob, json, os, re, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
RNG = np.random.default_rng(1964)


def hourly(folder):
    d = pd.concat([pd.read_csv(f, header=0, names=['t', 'f', 'raw', 'n', 'p'], na_values=['-', 'NaN', 'nan']) for f in sorted(glob.glob(folder + '/*.csv')) if os.path.getsize(f) > 200])
    d['t'] = pd.to_datetime(d.t, utc=True).dt.tz_localize(None); d = d.drop_duplicates('t').set_index('t').sort_index()[['raw', 'n', 'p']].apply(pd.to_numeric, errors='coerce').asfreq('h')
    d.loc[~(d.n > 0)] = np.nan; m = d.n.rolling(24 * 31, center=True, min_periods=48).median(); out = (d.n / m - 1).abs() > .3; gone = int(out.sum()); d.loc[out] = np.nan
    return d, gone


def daily(d):
    k = d.n.resample('D').count() >= 18; v = d.n.resample('D').mean().where(k); return 100 * (v / v.median() - 1), d.p.resample('D').mean().where(k)


def storms(kp, least, gap=10):
    L = []
    for t in kp.index[kp >= least]:
        if not L or (t - last).days > gap: L.append(t)
        last = t if not L or L[-1] == t else last
    return pd.DatetimeIndex(L)


def fall(c, i):
    """mean of days 0..2 minus mean of days -5..-2 around the day numbers i (wrapped)"""
    n = len(c); a = np.nanmean(c[(i[..., None] + np.arange(0, 3)) % n], -1); b = np.nanmean(c[(i[..., None] - np.arange(2, 6)) % n], -1); return a - b


def ranks(x): return pd.Series(x).rank().values


def rcorr(a, b):
    k = np.isfinite(a) & np.isfinite(b); return np.corrcoef(ranks(a[k]), ranks(b[k]))[0, 1]


def around(s): return s - s.rolling(41, center=True, min_periods=21).mean()


def link(y, x, shifts):
    """y: lightning by day on the calendar of x, NaN outside. Returns the correlation, and the same with x moved by every shift"""
    i = np.flatnonzero(np.isfinite(y)); n = len(x); v = y[i]; r = ranks(v); out = []
    for s in [0, *shifts]:
        w = x[(i + s) % n]; k = np.isfinite(w)
        q = np.argsort(np.argsort(w[k])); u = r[k]; out.append(np.corrcoef(u, q)[0, 1])
    return out[0], np.array(out[1:])


def main(F, KP, LT):
    import warnings; warnings.filterwarnings('ignore', 'Mean of empty slice')
    H, gone = hourly(F + '/hourly'); H = H[:'2026-12-31 23:00']; C, P = daily(H); R = dict(hours=int(H.n.notna().sum()), hours_left_out=gone, days=int(C.notna().sum()), days_possible=len(C), first=str(C.first_valid_index())[:10], last=str(C.last_valid_index())[:10])
    K = pd.read_csv(KP, sep=r'\s+', comment='#', header=None, usecols=[0, 1, 2, 7]); K = K[K[7] >= 0]; K = K.groupby(pd.to_datetime(dict(year=K[0], month=K[1], day=K[2])))[7].max()
    c = C.values; K = K.reindex(C.index)
    # 1. storms
    def one(least, a=None, b=None):
        k = K if a is None else K[a:b]; i = C.index.get_indexer(storms(k, least)); f = fall(c, i); g = f[np.isfinite(f)]; n = len(c); S = RNG.integers(1, n, 10000); null = np.array([np.nanmean(fall(c, (i + s) % n)) for s in S])
        return dict(storms=len(g), mean_change_percent=round(g.mean(), 2), middle=round(float(np.median(g)), 2), share_falling_percent=round(100 * (g < 0).mean(), 1), chance_percent=round(100 * (1 + (null <= g.mean()).sum()) / 10001, 2), deepest_by_chance=round(null.min(), 2))
    mid = C.index[len(C) // 2]; R['storm'] = dict(main=one(7), first_half=one(7, C.index[0], mid), second_half=one(7, mid, C.index[-1]), very_big=one(8))
    i = C.index.get_indexer(storms(K, 7)); M = np.array([c[(i + j) % len(c)] for j in range(-10, 31)]); base = np.nanmean(M[5:9], 0); R['storm_shape'] = [[j, round(float(np.nanmean(M[j + 10] - base)), 2)] for j in range(-10, 31)]
    # 2. lightning
    L = np.load(LT, mmap_mode='r'); ok = (L[:, 0] >= 59.5) & (L[:, 0] <= 70.1) & (L[:, 1] >= 19) & (L[:, 1] <= 31.6); day = pd.to_datetime(np.asarray(L[:, 2])[ok], unit='s').floor('D'); N = pd.Series(1, index=day).groupby(level=0).sum()
    N = N.reindex(pd.date_range('1998-01-01', '2025-12-31')).fillna(0); N[~N.index.month.isin(range(5, 10))] = np.nan; y = around(np.log10(1 + N)).reindex(C.index).values
    both = (C + C.shift(1)) / 2; x = around(both).values; n = len(x); SH = np.arange(60, n - 60); r, null = link(y, x, SH); chance = lambda r, q: round(100 * (1 + (abs(q) >= abs(r)).sum()) / (len(q) + 1), 2)
    k = np.isfinite(y) & np.isfinite(x); T = dict(days=int(k.sum()), strikes=int(N.sum()), correlation=round(r, 4), chance_percent=chance(r, null), range_by_chance_99=[round(float(v), 4) for v in np.quantile(null, [.005, .995])])
    p = around((P + P.shift(1)) / 2).values; res = lambda a: a - np.nanmean(a[k]) - p * (np.nansum(a[k] * p[k]) / np.nansum(p[k] ** 2)); q = res(y); q[~k] = np.nan; r2, n2 = link(q, res(x), SH); T['pressure_taken_out'] = dict(correlation=round(r2, 4), chance_percent=chance(r2, n2)); T['pressure_with_lightning'] = round(rcorr(y, p), 3)
    D, _ = hourly(F + '/domc'); D, _ = daily(D[:'2026-12-31 23:00']); D = D.reindex(C.index); z = around((D + D.shift(1)) / 2); e = (C.index >= D.first_valid_index()) & (C.index <= D.last_valid_index()); m = int(e.sum()); r3, n3 = link(y[e], z.values[e], np.arange(60, m - 60)); r4, n4 = link(np.where(np.isfinite(z.values[e]), y[e], np.nan), x[e], np.arange(60, m - 60))
    T['antarctica'] = dict(days=int((np.isfinite(y[e]) & np.isfinite(z.values[e])).sum()), correlation=round(r3, 4), chance_percent=chance(r3, n3), oulu_same_days=round(r4, 4), oulu_chance_percent=chance(r4, n4), stations_agree=round(rcorr(x, z.values), 3))
    T['made_up_found_percent'] = {}; yy, xx = (ranks(a[k]) for a in (y, x)); st = lambda a: (a - a.mean()) / a.std(); base = np.flatnonzero(k); lim = np.quantile(abs(null), .99)
    for a in (.02, .05, .1):
        hit = 0
        for s in RNG.choice(SH, 300, replace=False):  # lightning joined to radiation of a wrong time, plus a made-up part
            w = x[(base + s) % n]; g = np.isfinite(w); u = st(ranks(w[g])); v = np.sqrt(1 - a * a) * st(yy[g]) + a * u; hit += abs(np.corrcoef(ranks(v), u)[0, 1]) >= lim
        T['made_up_found_percent'][str(a)] = round(100 * hit / 300)
    R['lightning'] = T
    # described
    Y = C.groupby(C.index.year).agg(['mean', 'count']); Y = Y[Y['count'] >= 250]; R['years'] = dict(highest=[int(Y['mean'].idxmax()), round(Y['mean'].max(), 1)], lowest=[int(Y['mean'].idxmin()), round(Y['mean'].min(), 1)]); R['days_extreme'] = dict(highest=[str(C.idxmax())[:10], round(C.max(), 1)], lowest=[str(C.idxmin())[:10], round(C.min(), 1)])
    f = C - C.rolling(3).max().shift(1); deep = []
    for t, v in f.sort_values().items():
        if all(abs((t - u).days) > 10 for u, _ in deep): deep.append((t, v))
        if len(deep) == 10: break
    R['deepest_falls'] = [[str(t)[:10], round(v, 1), None if pd.isna(K.get(t)) else round(float(K[t - pd.Timedelta(days=3):t].max()), 1)] for t, v in deep]
    u = 100 * (H.n / H.n.rolling(6, min_periods=4).mean().shift(1) - 1); top = H.n.rolling(72, min_periods=24).max().shift(1); R['rises_after_a_fall_left_out'] = len({str(t)[:10] for t in u[(u >= 5) & (H.n < 1.03 * top)].index}); u = u[H.n >= 1.03 * top]; B = []
    for t, v in u[u >= 5].items():
        if B and (t - B[-1][0]).total_seconds() <= 86400:
            if v > B[-1][1]: B[-1][1] = v
        else: B.append([t, v])
    G = {f'{b[2]}-{b[1]}-{b[0]}' for b in re.findall(r'(\d\d)\.(\d\d)\.(\d{4})', open(F + '/gle.txt').read())}; R['bursts'] = [[str(t)[:16], round(v, 1), any(str(t + pd.Timedelta(days=j))[:10] in G for j in (-1, 0))] for t, v in B]; R['known_bursts_in_list'] = len(G)
    lr, pp = np.log(H.raw), H.p; dr, dp = lr.resample('D').mean().diff(), pp.resample('D').mean().diff(); g = dr.notna() & dp.notna() & (dr.abs() < .15) & (dp.abs() > 3); R['air_shield_percent_per_hpa'] = round(100 * float((dr[g] * dp[g]).sum() / (dp[g] ** 2).sum()), 3)
    R['pressure_range_hpa'] = [round(float(v), 1) for v in np.nanquantile(pp, [.001, .999])]
    R['months'] = {int(a): round(float(b), 2) for a, b in (C - C.rolling(365, center=True, min_periods=300).mean()).groupby(C.index.month).mean().items()}
    Y.reset_index().set_axis(['year', 'percent', 'days'], axis=1).round(2).to_csv(HERE + '/years.csv', index=False)
    M = C.groupby([C.index.year, C.index.month]).agg(['count', 'mean']); M = M[M['count'] >= 15]; M.index.names = ['year', 'month']; M = M.reset_index().rename(columns={'count': 'days', 'mean': 'percent'}); M.insert(0, 'station', 'OULU'); M.round(2).to_csv(HERE + '/normals.csv', index=False)
    R['middle_count_a_minute'] = round(float(H.n.resample('D').mean().median()), 1)
    pd.DataFrame([dict(id='OULU', name='Oulu', lat=65.0544, lon=25.4681, first=R['first'], last=R['last'], hours=R['hours'], middle=R['middle_count_a_minute'], high_day=R['days_extreme']['highest'][1], high_date=R['days_extreme']['highest'][0], low_day=R['days_extreme']['lowest'][1], low_date=R['days_extreme']['lowest'][0], big_burst=max(b[1] for b in R['bursts']), burst_hour=max(R['bursts'], key=lambda b: b[1])[0])]).to_csv(HERE + '/stations.csv', index=False)
    s = H['2025-11-01':'2025-11-30'].reset_index(); s.columns = ['time_utc', 'uncorrected_per_min', 'corrected_per_min', 'pressure_hpa']; s.to_csv(HERE + '/sample.csv', index=False, date_format='%Y-%m-%dT%H:%MZ')
    C.round(1).rename('percent').rename_axis('day').to_csv(F + '/days.csv'); json.dump(R, open(HERE + '/result.json', 'w'), indent=1, default=float); return R


if __name__ == '__main__':
    print(json.dumps(main(*sys.argv[1:4]), indent=None, default=float))
