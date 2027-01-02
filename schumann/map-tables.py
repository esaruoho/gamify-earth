"""Tables for the map of the standing waves. usage: map-tables.py FLASHMAP_Daily_CG_Strokes_2019_2025.nc   Writes ../docs/schumann.js
Lightning: FLASHMAP (CC BY 4.0), cloud-to-ground strokes 2019-2025, by month, in squares of 10 degrees. Waves: a flash of steady strength at all notes, the same ceiling everywhere, losses after Ishaq and Jones 1977."""
import sys, os, json, h5py, numpy as np, datetime as D
from numpy.polynomial import legendre as L
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); from model import nu, H as mag
N = 80; n = np.arange(0, N + 1); th = np.arange(0, 181, 1.); cut = (1 - (n / (N + 1.))**2)**2
def el(f): v = nu(np.array([f]))[0]; x = np.cos(np.radians(th)); return v * (v + 1) / f * (L.legvander(x, N) * ((2 * n + 1) / (n * (n + 1) - v * (v + 1)) * cut)).sum(1)
def ma(f): return np.array([mag([f], t)[0] for t in th])
fs = np.arange(6, 24, .1); tot = np.array([(abs(el(f))**2 * np.sin(np.radians(th))).sum() for f in fs]); pk = [fs[i] for i in range(1, len(fs) - 1) if tot[i] > tot[i - 1] and tot[i] > tot[i + 1]][:3]; print('notes', pk)
T = []
for f in pk:
    o = []
    for g in (el, ma): v = g(f); v = v / abs(v[60:]).max(); v = np.where(abs(v) > 3, v / abs(v) * 3, v); o += [np.round(v.real, 3).tolist(), np.round(v.imag, 3).tolist()]; p = abs(v); print(round(f, 1), g.__name__, 'quiet at degrees', [(int(t), round(p[t] / 1, 2)) for t in range(1, 180) if p[t] < p[t - 1] and p[t] < p[t + 1]])
    T.append([round(float(f), 1), *o])
d = h5py.File(sys.argv[1]); la, lo = d['lat'][:], d['lon'][:]; t0 = D.date.fromisoformat(d['time'].attrs['units'].decode().split('since ')[1][:10]); M = np.array([(t0 + D.timedelta(int(t))).month for t in d['time'][:]]); S = np.zeros((12, 18, 36)); k = np.zeros(12)
iy = ((la + 90) // 10).astype(int).clip(0, 17); ix = ((lo + 180) // 10).astype(int).clip(0, 35); Q = iy[:, None] * 36 + ix[None]
for a in range(0, len(M), 285):
    c = sum(np.nan_to_num(d[v][a:a + 285]) for v in ('CG_negative_stroke_count', 'CG_positive_stroke_count'))
    for m in range(12):
        w = M[a:a + 285] == m + 1; k[m] += w.sum()
        if w.any(): S[m] += np.bincount(Q.ravel(), c[w].sum(0).ravel(), 648).reshape(18, 36)
S /= k[:, None, None]; A = S.mean(0); Z = lambda a, b: A[:, int((a + 180) // 10):int((b + 180) // 10)].sum() / A.sum()
print('strokes a day', A.sum().round(), 'Americas %.2f Africa and Europe %.2f Asia and Australia %.2f' % (Z(-170, -30), Z(-30, 60), Z(60, 180)))
from shapely.geometry import shape, Point, Polygon; from shapely import contains_xy; from shapely.ops import unary_union
B = json.load(open(H + '/../data/borders.json')); land = unary_union([Polygon(r).buffer(0) for v in B.values() for r in v['rings'] if len(r) > 3]); g = np.arange(-4.5, 5, 1)
C = []
for y in range(18):
    for x in range(36):
        s = S[:, y, x]
        if s.max() < 5e-5 * S.sum((1, 2)).max(): continue
        cy, cx = y * 10 - 85, x * 10 - 175; u, v = np.meshgrid(cx + g, cy + g); C.append([cx, cy, round(float(contains_xy(land, u, v).mean()), 1), *np.round(s / S.sum((1, 2)) * 1e4).astype(int).tolist()])
print(len(C), 'squares'); open(H + '/../docs/schumann.js', 'w').write('/* built by schumann/map-tables.py */\nconst SCHUMANN = ' + json.dumps({'t': T, 'q': C}, separators=(',', ':')) + ';\n'); print(os.path.getsize(H + '/../docs/schumann.js'))
