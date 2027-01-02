"""Draw meteors/XX/map.png. usage: python3 meteors/draw.py meteors/XX     (needs matplotlib)"""
import csv, json, math, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'
L = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))) if os.path.exists(C + f) else []
S, N, P = L('stations.csv'), L('normals.csv'), L('paths.csv'); B = json.load(open(H + '/../data/borders.json', encoding='utf-8')); s = json.load(open(C + 'source.json', encoding='utf-8')); R = json.load(open(C + 'result.json')) if os.path.exists(C + 'result.json') else {}
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f = plt.figure(figsize=(15, 8.5), facecolor='#0d1117', layout='constrained'); g = f.add_gridspec(2, 2, width_ratios=[1, 1.15]); a = f.add_subplot(g[:, 0], facecolor='#0d1117')
for k, v in B.items():
    for r in v['rings']: a.fill(*zip(*r), fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7, zorder=0)
own = [p for r in B[cc]['rings'] for p in r]; X, Y = [p[0] for p in own], [p[1] for p in own]; a.set_xlim(min(X) - 1, max(X) + 1); a.set_ylim(min(Y) - .6, max(Y) + .6); a.set_aspect(1 / math.cos(math.radians((min(Y) + max(Y)) / 2))); a.set_xticks([]); a.set_yticks([])
if P:
    l = LineCollection([[(float(p['lon1']), float(p['lat1'])), (float(p['lon2']), float(p['lat2']))] for p in P], cmap='plasma', lw=1.3, alpha=.9); l.set_array([float(p['speed_km_s']) for p in P]); l.set_clim(10, 72); a.add_collection(l); f.colorbar(l, ax=a, shrink=.4, label='km/s', location='left'); a.set_title(f"{len(P):,} meteors, {P[0]['time'][:4]}-{P[-1]['time'][:4]}, as seen from above", fontsize=12)
for r in S:
    if r['how'].startswith('camera'): a.plot(float(r['lon']), float(r['lat']), 'o', ms=9, mfc='#0d1117', mec='#fff', mew=2, zorder=5); break


def box(i, title, y):
    a = f.add_subplot(g[i, 1], facecolor='#0d1117'); a.set_title(title, fontsize=12); a.set_ylabel(y); a.spines[['top', 'right']].set_visible(False); return a


a = box(0, f"{S[0]['name']}: meteors a night, by month", 'meteors a night'); q = [(int(n['month']), float(n['mean'])) for n in N if n['station'] == S[0]['id']]; a.bar(*zip(*q), color='#ffb454', width=.7); a.set_xticks(range(1, 13)); a.set_xticklabels('JFMAMJJASOND')
if R.get('by_hour'): a = box(1, 'Meteors by hour of the night, without the showers', 'meteors'); a.bar(*zip(*R['by_hour']), color=['#8fc4f5' if h < 0 else '#9aa7b4' if h == 0 else '#ffb454' for h, _ in R['by_hour']], width=.7); a.set_xlabel('hours from the middle of the night')
f.supxlabel(f"Data: {s.get('attribution', '')}. Borders: Natural Earth.", fontsize=9, color='#9aa7b4'); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
