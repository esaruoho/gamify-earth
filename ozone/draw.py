"""Draw ozone/XX/map.png. usage: python3 ozone/draw.py ozone/XX     (needs matplotlib; the long change is drawn from result.json if it is there)"""
import csv, json, math, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'
J = lambda f: json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
L = lambda f: list(csv.DictReader(open(C + f, encoding='utf-8')))
S, N, M, B, s, R = L('stations.csv'), L('normals.csv'), L('months.csv'), J(H + '/../data/borders.json'), J(C + 'source.json'), J(C + 'result.json')
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11}); INK = ['#9ad7c0', '#ffb454', '#8fc4f5', '#c9a6ff', '#ff8f9a']
f = plt.figure(figsize=(15, 8.5), facecolor='#0d1117', layout='constrained'); g = f.add_gridspec(2, 3, width_ratios=[.8, 1, 1]); a = f.add_subplot(g[:, 0], facecolor='#0d1117')
for k, v in B.items():
    for r in v['rings']: a.fill(*zip(*r), fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7, zorder=0)
own = [p for r in B[cc]['rings'] for p in r]; X, Y = [p[0] for p in own], [p[1] for p in own]; a.set_xlim(min(X) - 1, max(X) + 1); a.set_ylim(min(Y) - .6, max(Y) + .6); a.set_aspect(1 / math.cos(math.radians((min(Y) + max(Y)) / 2))); a.set_xticks([]); a.set_yticks([]); a.set_title('Where the ozone layer is measured', fontsize=12)
for i, r in enumerate(S): a.scatter(float(r['lon']), float(r['lat']), s=90, c=INK[i % 5], edgecolors='#0d1117', zorder=3); a.annotate(f"{r['name']}\n{r['how'].split(',')[0]}, since {r['first'][:4]}", (float(r['lon']), float(r['lat'])), xytext=(10, 0 if i < 2 else -14), textcoords='offset points', fontsize=10, va='center')


def box(i, j, title, y):
    a = f.add_subplot(g[i, j], facecolor='#0d1117'); a.set_title(title, fontsize=12); a.set_ylabel(y); a.spines[['top', 'right']].set_visible(False); return a


a = box(0, 1, 'The usual year', 'Dobson units')
for i, r in enumerate(S): q = [(int(n['month']), float(n['mean'])) for n in N if n['station'] == r['id']]; a.plot(*zip(*q), color=INK[i % 5], lw=2, label=r['name'], marker='o', ms=3)
a.set_xticks(range(1, 13)); a.set_xticklabels('JFMAMJJASOND'); a.legend(frameon=False, fontsize=10)
r = S[0]; q = [(int(m['year']) + (int(m['month']) - .5) / 12, float(m['mean'])) for m in M if m['station'] == r['id']]; a = box(0, 2, f"Every month at {r['name']}", 'Dobson units'); k = [0] + [i for i in range(1, len(q)) if q[i][0] - q[i - 1][0] > .15] + [len(q)]
for u, v in zip(k, k[1:]): a.plot(*zip(*q[u:v]), color=INK[0], lw=1)
if R.get('years'):
    lev = R['level']; y = [(u, 100 * v / lev) for u, v in R['years']]; t = R['trend']['main']; a = box(1, 1, f"{r['name']}: each year against the usual", '%'); a.bar(*zip(*y), color=['#9ad7c0' if v > 0 else '#ffb454' for _, v in y], width=.7); a.axhline(0, color='#3a4552', lw=1)
if R.get('march_by_year'):
    a = box(1, 2, f"{r['name']}: the mean of March", 'Dobson units'); y = R['march_by_year']; a.plot(*zip(*y), color='#9ad7c0', lw=1.4, marker='o', ms=4); q = min(y, key=lambda v: v[1]); a.annotate(f'{q[0]}: {q[1]}', q, xytext=(-10, 0), textcoords='offset points', ha='right', va='center', color='#ffb454')
f.supxlabel(f"Data: {s.get('attribution', '')}. Borders: Natural Earth.", fontsize=9, color='#9aa7b4'); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
