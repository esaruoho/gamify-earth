"""The three tests of plan.md. needs numpy, pandas. usage: python3 meteors/FI/test.py IMO/meteors.csv UTTI_FOLDER RAIN.csv
UTTI_FOLDER: text files of "time cloud" (eighths), from fmi::observations::weather, station 101191, parameter n_man. RAIN.csv: made by rain/FI/fetch.py and clean.py. Writes result.json"""
import glob, json, os, sys, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore', message='Mean of empty slice')
H = os.path.dirname(os.path.abspath(__file__)); G = np.random.default_rng(2027); LAT, LON, N = 60.85, 26.683, 10000; R = {}
p2 = lambda c, v: round(float(min(1, 2 * min((1 + (c >= v).sum()) / (1 + len(c)), (1 + (c <= v).sum()) / (1 + len(c))))), 4)


def sun(t):
    """Height of the Sun in degrees, good to a few hundredths; t: numpy datetime64"""
    d = (t - np.datetime64('2000-01-01T12:00:00')) / np.timedelta64(1, 'D'); g = np.radians((357.529 + .98560028 * d) % 360); q = (280.459 + .98564736 * d) % 360; L = np.radians(q + 1.915 * np.sin(g) + .02 * np.sin(2 * g)); e = np.radians(23.439 - 3.6e-7 * d)
    ra = np.arctan2(np.cos(e) * np.sin(L), np.cos(L)); de = np.arcsin(np.sin(e) * np.sin(L)); ha = np.radians((18.697374558 + 24.06570982441908 * d) % 24 * 15 + LON) - ra
    return np.degrees(np.arcsin(np.sin(np.radians(LAT)) * np.sin(de) + np.cos(np.radians(LAT)) * np.cos(de) * np.cos(ha)))


def lowest(nights):
    """The moment of each night when the Sun is lowest"""
    b = nights.values.astype('datetime64[D]').astype('datetime64[s]') + np.timedelta64(20, 'h'); m = np.arange(0, 300)[None] * np.timedelta64(60, 's'); s = sun(b[:, None] + m); return b + s.argmin(1) * np.timedelta64(60, 's')


d = pd.read_csv(sys.argv[1], parse_dates=['night', 'time'], keep_default_na=False); n = pd.DataFrame(dict(night=sorted(d.night.unique()))); n['low'] = lowest(n.night); d = d.merge(n, on='night'); d['h'] = (d.time - d.low).dt.total_seconds() / 3600
n['dark4'] = sun((n.low - pd.Timedelta(hours=4)).values) < -12; n['dark4'] &= sun((n.low + pd.Timedelta(hours=4)).values) < -12; d['day'] = sun(d.time.values.astype('datetime64[s]')) > -3
u = pd.concat([pd.read_csv(f, sep=' ', names=['t', 'c']) for f in sorted(glob.glob(sys.argv[2] + '/*.txt')) if os.path.getsize(f)]); u['t'] = pd.to_datetime(u.t).dt.tz_localize(None); u = u[u.c.between(0, 8)].drop_duplicates('t').set_index('t').c.sort_index()
R['cameras'] = {c: dict(nights=int(g.night.nunique()), meteors=len(g), sporadic=int((g.shower == 'SPO').sum()), first=str(g.night.min())[:10], last=str(g.night.max())[:10], in_daylight=int(g.day.sum())) for c, g in d.groupby('camera')}


def cloud(nights, a, b):
    """Mean cloud in eighths from a to b hours after the lowest Sun"""
    v = []
    for l in nights.low: q = u[l + pd.Timedelta(hours=a):l + pd.Timedelta(hours=b)]; v.append(q.mean() if len(q) else np.nan)
    return np.array(v)


def halves(g, clouds=False):
    """Plan 1. Morning over evening, and the chance with the halves of each night swapped"""
    both = g.groupby('night').h.agg(['min', 'max']); ok = set(both[(both['min'] < 0) & (both['max'] >= 0)].index) & set(n.night[n.dark4]); q = g[g.night.isin(ok) & (g.shower == 'SPO')]
    T = pd.DataFrame(dict(e=q[q.h.between(-4, -1)].groupby('night').size(), m=q[q.h.between(1, 4)].groupby('night').size())).reindex(sorted(ok)).fillna(0); e, m = T.e.values, T.m.values; v = m.sum() / e.sum()
    w = G.random((N, len(e))) < .5; x = np.where(w, e, m).sum(1); c = np.log(x / (e.sum() + m.sum() - x)); o = dict(nights=len(ok), evening=int(e.sum()), morning=int(m.sum()), ratio=round(float(v), 3), chance=p2(c, np.log(v)), nine_in_ten=round(float(np.exp(c.std() * (1.96 + 1.28))), 3)); b = []
    for _ in range(2000): i = G.integers(0, len(e), len(e)); b.append(m[i].sum() / e[i].sum())
    o['ratio_95'] = [round(float(z), 2) for z in np.percentile(b, [2.5, 97.5])]
    if clouds: k = n[n.night.isin(ok)]; a, z = cloud(k, -4, -1), cloud(k, 1, 4); f = np.isfinite(a) & np.isfinite(z); o['cloud_eighths'] = dict(nights=int(f.sum()), evening=round(float(a[f].mean()), 2), morning=round(float(z[f].mean()), 2)); s = f & (a <= 2) & (z <= 2); w = T.loc[k.night.values[s]]; o['clear_both_halves'] = dict(nights=int(s.sum()), ratio=round(float(w.m.sum() / w.e.sum()), 3))
    return o


F = d[d.camera == 'FINEXCAM']; I = d[d.camera == 'ILKKA']
R['1 after midnight'] = dict(main=halves(F, True), older_camera=halves(I), first_half=halves(F[F.night < '2011-07']), second_half=halves(F[F.night >= '2011-07']))
q = F[(F.shower == 'SPO') & F.h.between(-4.5, 4.5)]; q = q[q.night.isin(set(n.night[n.dark4]))]; R['by_hour'] = [[int(k), int(v)] for k, v in q.h.round().astype(int).value_counts().sort_index().items() if -4 <= k <= 4]

# 2: autumn and spring
S = F[F.h.between(-3, 3) & (F.shower == 'SPO')].groupby('night').size().reindex(F.night.unique()).fillna(0); S.index = pd.to_datetime(S.index); Y = []
for y in range(2004, 2019):
    a, s = (S[(S.index.year == y) & S.index.month.isin(k)] for k in ((9, 10), (3, 4)))
    if len(a) and len(s): Y.append((y, len(a), a.mean(), len(s), s.mean()))
Y = np.array(Y); L = np.log(Y[:, 2] / Y[:, 4]); c = np.array([(L * G.choice([-1, 1], len(L))).mean() for _ in range(N)]); k = n[n.night.isin(set(F.night))]; cl = cloud(k, -3, 3); M = k.night.dt.month.values
R['2 autumn'] = dict(years=len(Y), autumn=round(float(Y[:, 2].mean()), 2), spring=round(float(Y[:, 4].mean()), 2), ratio=round(float(np.exp(L.mean())), 3), years_with_more_in_autumn=int((L > 0).sum()), chance=p2(c, L.mean()), nights_per_year=[round(float(Y[:, 1].mean()), 1), round(float(Y[:, 3].mean()), 1)], cloud_eighths=dict(autumn=round(float(np.nanmean(cl[np.isin(M, (9, 10))])), 2), spring=round(float(np.nanmean(cl[np.isin(M, (3, 4))])), 2)))
R['per_night_by_month'] = [[m, int((S.index.month == m).sum()), round(float(S[S.index.month == m].mean()), 2)] for m in range(1, 13) if (S.index.month == m).sum() >= 20]

# added after seeing the result: late April is light 3 hours from the middle of the night, so the same on nights with the Sun 12 degrees down through all 6 hours
n['dark3'] = (sun((n.low - pd.Timedelta(hours=3)).values) < -12) & (sun((n.low + pd.Timedelta(hours=3)).values) < -12); Q = S[S.index.isin(set(n.night[n.dark3]))]; z = np.array([[Q[(Q.index.year == y) & Q.index.month.isin(k)].mean() for k in ((9, 10), (3, 4))] for y in range(2004, 2019)]); R['2 autumn']['dark_nights_only'] = dict(ratio=round(float(np.exp(np.log(z[:, 0] / z[:, 1]).mean())), 3), years_with_more_in_autumn=int((z[:, 0] > z[:, 1]).sum()))
g = pd.read_csv(H + '/paths.csv', parse_dates=['time'], keep_default_na=False); g = g[g.shower == 'SPO']; g['low'] = lowest((g.time - pd.Timedelta(hours=10)).dt.normalize()); k = (g.time - g.low).dt.total_seconds() / 3600; a, b = g[k.between(-4, -1)].speed_km_s.values, g[k.between(1, 4)].speed_km_s.values; w = np.r_[a, b]; c = np.array([np.median((v := G.permutation(w))[len(a):]) - np.median(v[:len(a)]) for _ in range(N)])
R['speed over Finland, described'] = dict(evening=[len(a), round(float(np.median(a)), 1)], morning=[len(b), round(float(np.median(b)), 1)], chance=p2(c, np.median(b) - np.median(a)))

# 3: rain 30 days after a shower
if len(sys.argv) > 3:
    r = pd.read_csv(sys.argv[3], usecols=['day', 'rain_mm']); r['rain_mm'] = r.rain_mm.clip(lower=0); r = r[r.day >= '1961']; r = r.groupby('day').rain_mm.agg(['mean', 'size']); r.index = pd.to_datetime(r.index); r = r[r.index < '2027']; x = r['mean']; x = x[~((x.index.month == 2) & (x.index.day == 29))]
    doy = np.array([pd.Timestamp(2001, a, b).day_of_year - 1 for a, b in zip(x.index.month, x.index.day)]); us = np.bincount(doy, x.values, 365) / np.bincount(doy, minlength=365); us = np.convolve(np.r_[us[-30:], us, us[:30]], np.ones(61) / 61, 'valid'); rel = np.bincount(doy, x.values / us[doy], 365) / np.bincount(doy, minlength=365)
    P = np.array([pd.Timestamp(2001, *q).day_of_year - 1 for q in ((1, 3), (4, 22), (5, 6), (7, 30), (8, 12), (10, 21), (11, 17), (12, 14))]); win = lambda D, a=28, b=32: np.mean([rel[(D + k) % 365].mean(-1) for k in range(a, b + 1)], 0) - 1
    v = win(P); c = win(G.integers(0, 365, (N, 8))); R['3 rain'] = dict(stations_per_day=round(float(r['size'].mean())), first=str(x.index[0])[:10], last=str(x.index[-1])[:10], years=66, rain_days_28_to_32_pct=round(100 * float(v), 2), chance=p2(c, v), chance_spread_pct=round(100 * float(c.std()), 2), found_nine_times_in_ten_pct=round(100 * float(c.std()) * (2.576 + 1.28), 1), each=[round(100 * float(win(P[i:i + 1])), 1) for i in range(8)], by_lag=[[int(k), round(100 * float(win(P, k, k)), 2)] for k in range(0, 61)])

# described
g = F.groupby('night').agg(k=('time', 'size')); t = g.sort_values('k', ascending=False).head(12); R['busiest'] = [[str(i)[:10], int(r.k), *[(s, int(c)) for s, c in F[F.night == i].shower.value_counts().head(1).items()][0]] for i, r in t.iterrows()]
R['showers'] = [[k, int(v)] for k, v in F.shower.value_counts().head(20).items()]; R['per_year'] = [[int(y), int(a.night.nunique()), len(a)] for y, a in F.groupby(F.night.dt.year)]
json.dump(R, open(H + '/result.json', 'w'), indent=1); print(json.dumps(R, indent=None))
