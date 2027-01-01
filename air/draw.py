"""Draw air/XX/map.png. usage: python3 air/draw.py air/XX     (needs matplotlib; fireworks, hours and curves from result.json are drawn if they are there)"""
import csv, json, math, os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); cc = sys.argv[1].strip('/')[-2:]; C = f'{H}/{cc}/'
J = lambda f: json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
S = list(csv.DictReader(open(C + 'stations.csv', encoding='utf-8'))); B, s, R = J(H + '/../data/borders.json'), J(C + 'source.json'), J(C + 'result.json')
plt.rcParams.update({'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3', 'xtick.color': '#b8c3ce', 'ytick.color': '#b8c3ce', 'axes.edgecolor': '#2b3442', 'font.size': 11})
f = plt.figure(figsize=(15, 8.5), facecolor='#0d1117', layout='constrained'); g = f.add_gridspec(2, 3, width_ratios=[.85, 1, 1]); a = f.add_subplot(g[:, 0], facecolor='#0d1117')
for k, v in B.items():
    for r in v['rings']: a.fill(*zip(*r), fc='#18202a', ec='#5b6875' if k == cc else '#2b3643', lw=.7, zorder=0)
Q = [r for r in S if r['pm25_usual']]; X, Y, V = ([float(r[k]) for r in Q] for k in ('lon', 'lat', 'pm25_usual')); O = [r for r in S if not r['pm25_usual']]
a.scatter([float(r['lon']) for r in O], [float(r['lat']) for r in O], s=6, c='#56616e'); m = a.scatter(X, Y, c=V, s=38, cmap='YlOrRd', vmin=0, edgecolors='#0d1117', lw=.5, zorder=3)
AX, AY = [float(r['lon']) for r in S], [float(r['lat']) for r in S]; a.set_xlim(min(AX) - 1, max(AX) + 1); a.set_ylim(min(AY) - .6, max(AY) + .6); a.set_aspect(1 / math.cos(math.radians(sum(AY) / len(AY)))); a.set_xticks([]); a.set_yticks([]); a.set_title('Fine particles on a usual day, µg in a m³', fontsize=12)
b = f.colorbar(m, ax=a, orientation='horizontal', shrink=.7, pad=.01); b.outline.set_visible(False); a.text(.02, .015, 'grey: other substances only', transform=a.transAxes, fontsize=9, color='#9aa7b4')


def box(i, j, title, y):
    a = f.add_subplot(g[i, j], facecolor='#0d1117'); a.set_title(title, fontsize=12); a.set_ylabel(y); a.spines[['top', 'right']].set_visible(False); return a


w = R.get('fireworks', {}).get('pm25')
if w:
    a = box(0, 1, "New Year's night, hour by hour (since 2010)", 'Fine particles, µg in a m³'); x, y = zip(*w['hours']); a.fill_between(x, y, color='#ffb454', alpha=.2); a.plot(x, y, color='#ffb454', lw=2.2); a.axvline(0, color='#5b6875', lw=1, ls=':'); a.set_ylim(0); a.set_xlim(x[0], 12); a.set_xticks(range(-8, 13, 4)); a.set_xlabel('Hours from midnight'); a.annotate('midnight', (0, 0), xytext=(-4, 6), textcoords='offset points', ha='right', color='#9aa7b4', fontsize=10)
    a = box(0, 2, 'Extra fine particles in the first three hours of each year', 'µg in a m³, middle station'); y = [r[2] for r in w['by_year']]; a.bar([r[0] for r in w['by_year']], y, color=['#ffb454' if v > 0 else '#8fc4f5' for v in y], width=.7); a.axhline(0, color='#3a4552', lw=1)
if 'day_shape_weekdays' in R:
    a = box(1, 1, 'Car exhaust (nitrogen dioxide) by the clock', 'µg in a m³')
    for k, c, t in (('day_shape_weekdays', '#c9a6ff', 'Monday to Friday'), ('day_shape_weekends', '#8d97a3', 'weekend')): y = R[k]['no2']; a.plot(range(24), y, color=c, lw=2); n = 9 if t[0] == 'M' else 11; a.annotate(t, (n, y[n]), xytext=(8, 2 if t[0] == 'M' else -14), textcoords='offset points', color=c)
    a.set_ylim(0); a.set_xlim(0, 23); a.set_xticks(range(0, 24, 4)); a.set_xlabel('Hour of the day')
if R.get('trend'):
    a = box(1, 2, 'Has the air become cleaner? 2005 = 100', '')
    for k, c, t, o in (('no2', '#c9a6ff', 'nitrogen dioxide', -14), ('pm25', '#ffb454', 'fine particles', -2), ('pm10', '#d9c3a0', 'coarse dust', 10), ('o3', '#8fc4f5', 'ozone', 0)): x, y = zip(*[q for q in R['trend'][k]['curve'] if q[0] >= 1990]); a.plot(x, y, color=c, lw=2); a.annotate(t, (x[-1], y[-1]), xytext=(5, o), textcoords='offset points', color=c, va='center', fontsize=10)
    a.set_ylim(0); a.set_xlim(1989, 2037); a.set_xticks(range(1990, 2030, 10))
f.supxlabel(f"Data: {s.get('attribution', '')}. Borders: Natural Earth.", fontsize=9, color='#9aa7b4'); f.savefig(C + 'map.png', dpi=100, facecolor=f.get_facecolor())
