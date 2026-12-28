"""Draw the same three pictures for any country.
  python3 tools/draw_map.py CC                               -> map.png       needs grid.csv, source.json
  python3 tools/draw_map.py CC --ground                      -> ground.png    needs also ground-lines.json
  python3 tools/draw_map.py CC --close-up LAT LON KM "Name"  -> close-up.png  needs close-up.csv (strokes around that point)"""
import csv, math, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import LogNorm
from common import BORDERS, CELL, folder, load

BG, EDGE, DIM = '#0d1117', '#e6edf3', '#4a5568'
plt.style.use('dark_background')
plt.rcParams.update({'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG, 'font.size': 13})


def frame(cc, cells):
    """Map window: the country's mainland and every part that has data."""
    big = max(BORDERS[cc]['rings'], key=len)
    pts = np.vstack([np.array(big), cells]) if len(cells) else np.array(big)
    (x0, y0), (x1, y1) = pts.min(0), pts.max(0)
    p = .03 * max(x1 - x0, y1 - y0)
    return x0 - p, x1 + p, y0 - p, y1 + p


def base(ax, cc, w):
    for k, b in BORDERS.items():
        for r in b['rings']:
            r = np.array(r)
            if r[:, 0].max() < w[0] or r[:, 0].min() > w[1] or r[:, 1].max() < w[2] or r[:, 1].min() > w[3]:
                continue
            ax.plot(r[:, 0], r[:, 1], color=EDGE if k == cc else DIM, lw=1.4 if k == cc else .7, zorder=3 if k == cc else 2)
    ax.set_xlim(w[0], w[1]); ax.set_ylim(w[2], w[3]); ax.set_xticks([]); ax.set_yticks([])
    ax.set_aspect(1 / math.cos(math.radians((w[2] + w[3]) / 2)))


def strokes(f, ax, cc, src):
    g = np.loadtxt(folder(cc) + '/grid.csv', delimiter=',', skiprows=1, ndmin=2)
    iy, ix = np.round(g[:, 0] / CELL).astype(int), np.round(g[:, 1] / CELL).astype(int)
    area = (CELL * 111.2) ** 2 * np.cos(np.radians(g[:, 0] + CELL / 2))
    Z = np.full((np.ptp(iy) + 1, np.ptp(ix) + 1), np.nan)
    Z[iy - iy.min(), ix - ix.min()] = g[:, 2] / area / src['years_in_grid']
    v = Z[np.isfinite(Z)]
    lo, hi = np.percentile(v, 2), np.percentile(v, 99.7)
    im = ax.pcolormesh((np.arange(Z.shape[1] + 1) + ix.min()) * CELL, (np.arange(Z.shape[0] + 1) + iy.min()) * CELL, Z,
                       cmap='inferno', norm=LogNorm(lo, max(hi, lo * 2)), rasterized=True)
    ticks = [t for e in range(-5, 4) for t in (10. ** e, 2 * 10. ** e, 5 * 10. ** e) if lo <= t <= hi]
    cb = f.colorbar(im, ax=ax, orientation='horizontal', shrink=.75, pad=.02, ticks=ticks)
    cb.ax.set_xticklabels([f'{t:g}' for t in ticks]); cb.ax.minorticks_off()
    cb.set_label(src.get('count_label', 'strokes').capitalize() + ' per km² per year')
    return g[:, 1::-1]


def size(cc, w):
    r = (w[3] - w[2]) / ((w[1] - w[0]) * math.cos(math.radians((w[2] + w[3]) / 2)))
    return (9, 9 * r) if r > 1 else (13, 13 * r)


def main():
    cc, a = sys.argv[1], sys.argv[2:]
    src, d = load(folder(cc) + '/source.json'), folder(cc)
    name, credit = BORDERS[cc]['name'], f"Data: {src['attribution']}. Borders: Natural Earth."
    if '--close-up' in a:
        i = a.index('--close-up')
        la, lo, km, label = float(a[i + 1]), float(a[i + 2]), float(a[i + 3]), a[i + 4]
        S = [r for r in csv.DictReader(open(d + '/close-up.csv')) if r['kind'] != 'cloud']
        x = np.array([(float(r['lon']) - lo) * 111.2 * math.cos(math.radians(la)) for r in S])
        y = np.array([(float(r['lat']) - la) * 111.2 for r in S])
        f, ax = plt.subplots(figsize=(10, 11))
        m = (abs(x) < km) & (abs(y) < km)
        ax.scatter(x[m], y[m], s=16, color='#ffb454', alpha=.75, lw=0, label=f'Lightning stroke to ground ({m.sum()})')
        near = int((np.hypot(x, y) < .3).sum())
        ax.add_patch(plt.Circle((0, 0), .3, fill=False, color='#4dd0e1', lw=2.5, label=f'Within 300 m of {label} ({near})'))
        ax.plot([-km * .92, -km * .92 + 1], [-km * .92] * 2, color='white', lw=4)
        ax.text(-km * .92 + .5, -km * .89, '1 km', ha='center')
        ax.set_xlim(-km, km); ax.set_ylim(-km, km); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(f"{label}, {name}\n{src['close_up_period']}", fontsize=19, pad=12)
        ax.legend(loc='upper center', bbox_to_anchor=(.5, -.01), frameon=False)
        out = 'close-up.png'
    else:
        g = np.loadtxt(d + '/grid.csv', delimiter=',', skiprows=1, ndmin=2)
        w = frame(cc, g[:, 1::-1])
        sx, sy = size(cc, w)
        two = '--ground' in a
        f, axs = plt.subplots(1, 2 if two else 1, figsize=(sx * (2 if two else 1), sy + 2), squeeze=False, layout='constrained')
        base(axs[0][0], cc, w); strokes(f, axs[0][0], cc, src)
        axs[0][0].set_title(f"Lightning in {name}\n{src['grid_period']}", fontsize=19, pad=10)
        if two:
            L = load(d + '/ground-lines.json')
            ax = axs[0][1]; base(ax, cc, w)
            ax.add_collection(LineCollection([np.array(l) for l in L['lines']], colors='#4dd0e1', linewidths=.6))
            ax.set_title(f"{L['title']}\n{name}", fontsize=19, pad=10)
            credit += f" Ground: {L['attribution']}."
        out = 'ground.png' if two else 'map.png'
    f.text(.5, -.02, credit, ha='center', fontsize=9.5, color='#a0aec0', wrap=True)
    f.savefig(f'{d}/{out}', dpi=100, bbox_inches='tight')
    print('drew', f'countries/{cc}/{out}')


main()
