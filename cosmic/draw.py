"""Draw cosmic/XX/map.png: the record, and what a storm from the Sun does to it. usage: python3 cosmic/draw.py cosmic/XX     (needs matplotlib; storm_shape in result.json and sample.csv are drawn if they are there)"""
import csv, datetime, json, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'
R = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8'))) if os.path.exists(C + f) else []
J = lambda f: json.load(open(C + f, encoding='utf-8')) if os.path.exists(C + f) else {}
s, N, S, Q, shape = J('source.json'), R('normals.csv'), R('stations.csv'), R('sample.csv'), J('result.json').get('storm_shape')
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f = plt.figure(figsize=(15, 8), facecolor='#0d1117', layout='constrained'); g = f.add_gridspec(2, 2)


def box(where, title, y):
    a = f.add_subplot(where, facecolor='#0d1117'); a.set_title(title, fontsize=12); a.set_ylabel(y); a.axhline(0, color='#3a4552', lw=1, zorder=0); a.spines[['top', 'right']].set_visible(False); return a


a = box(g[0, :], f"Cosmic radiation reaching the ground at {S[0]['name']}, month by month", '% from the middle')
i = S[0]['id']; X = [(int(r['year']) + (int(r['month']) - .5) / 12, float(r['percent'])) for r in N if r['station'] == i]
x, y = zip(*X); a.plot(x, y, color='#c9a6ff', lw=1.5); a.set_xlim(x[0] - .5, x[-1] + .5)
lo, hi = min(X, key=lambda q: q[1]), max(X, key=lambda q: q[1])
a.annotate('Active Sun: the radiation is pushed away', lo, xytext=(14, 2), textcoords='offset points', color='#ffb454', va='center'); a.annotate('Quiet Sun: more gets in', hi, xytext=(0, 6), textcoords='offset points', color='#8fc4f5', ha='center'); a.set_ylim(lo[1] - 2, hi[1] + 3)
if shape:
    a = box(g[1, 0], 'What a storm from the Sun does: the mean of all storms', '% from the days before'); x, y = zip(*shape); a.plot(x, y, color='#ffb454', lw=2.2); a.fill_between(x, y, 0, color='#ffb454', alpha=.15); a.set_xlabel('Days from the storm'); a.set_xlim(x[0], x[-1])
if Q:
    V = [(datetime.datetime.fromisoformat(r['time_utc'].rstrip('Z')), float(r['corrected_per_min'] or 'nan')) for r in Q]; m = float(S[0]['middle']); a = box(g[1, 1], f"One month hour by hour: {V[0][0]:%B %Y}", '% from the middle')
    x = [(t - V[0][0]).total_seconds() / 86400 + 1 for t, _ in V]; y = [100 * (v / m - 1) for _, v in V]; a.plot(x, y, color='#c9a6ff', lw=1.5); k = max((v, j) for j, v in enumerate(y) if v == v)[1]
    a.annotate('a burst straight from the Sun', (x[k], y[k]), xytext=(10, -4), textcoords='offset points', color='#ffe08a'); k = min((v, j) for j, v in enumerate(y) if v == v)[1]; a.annotate('then its storm cloud\nshields the Earth', (x[k], y[k]), xytext=(14, 2), textcoords='offset points', color='#ffb454', va='center'); a.set_xlabel('Day of the month, UTC'); a.set_xlim(x[0], x[-1])
f.supxlabel(f"Data: {s['attribution']}", fontsize=9, color='#9aa7b4'); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
