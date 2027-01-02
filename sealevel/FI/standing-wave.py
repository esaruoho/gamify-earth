"""The standing waves of the Gulf of Finland, from the hourly height of the sea. A description, not a planned test.
usage: python3 sealevel/FI/standing-wave.py FOLDER (the folder fetch.py filled). Needs pandas and matplotlib. Writes standing-wave.csv and standing-wave.png beside it."""
import glob, os, sys, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); L = 480                                   # pieces of 20 days
d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(sys.argv[1] + '/*.csv'))]); d.columns = ['id', 'name', 'lat', 'lon', 't', 'cm']
lon = d.groupby('name').lon.first(); d['t'] = pd.to_datetime(d.t); d = d[d.t.dt.minute == 0]
w = d.pivot_table(index='t', columns='name', values='cm').asfreq('h').interpolate(limit=3)
pick = lambda s: [n for n in w if s in n][0]
G = [pick(s) for s in ('Föglö', 'Hanko', 'Helsinki', 'Hamina')]; fr = np.fft.rfftfreq(L); per = 1 / np.r_[1e-9, fr[1:]]
B = {'27 h': (26.2, 28.5), '22 h': (21, 23), '14 h': (13, 15)}
TIDE = (26.8684, 25.8193, 24.0659, 23.9345, 24, 12.6583, 12.4206, 12, 11.9672)   # hours: taken out first, they are the Moon's and the Sun's
def run(a, b):
    x = w.loc[a:b, G].values; Z = []; h = np.arange(len(x)); ok = np.isfinite(x).all(1)
    A = np.stack([np.ones(len(x))] + [g(2 * np.pi * h / p) for p in TIDE for g in (np.cos, np.sin)], 1); x = x - A @ np.linalg.lstsq(A[ok], x[ok], rcond=None)[0]
    for i in range(0, len(x) - L + 1, L // 2):
        q = x[i:i + L]
        if np.isfinite(q).all():
            k = np.arange(L); q = q - np.stack([np.polyval(np.polyfit(k, q[:, j], 1), k) for j in range(4)], 1)
            Z.append(np.fft.rfft(q * np.hanning(L)[:, None], axis=0))
    Z = np.array(Z); o = {}
    for n, (lo, hi) in B.items():
        m = (per >= lo) & (per < hi); z = Z[:, m]; r = (z * np.conj(z[:, :, 3:])).sum((0, 1)) / (abs(z[:, :, 3])**2).sum(); o[n] = r.real   # the part that swings with Hamina; below zero = against it
    return o, len(Z)
X = [lon[g] for g in G]; R = []; f, ax = plt.subplots(1, 3, figsize=(15, 5.2), facecolor='#0d1117', sharey=True)
D = [(1971, 1980), (1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020), (2021, 2026)]
for j, (a, b) in enumerate(D):
    o, n = run(str(a), str(b))
    for k, (q, r) in enumerate(o.items()):
        c = [X[i] + (X[i + 1] - X[i]) * r[i] / (r[i] - r[i + 1]) for i in range(3) if r[i] * r[i + 1] < 0]; c = round(c[-1], 2) if c else ''
        R.append([q, f'{a}-{b}', n, *[f'{v:.2f}' for v in r], c]); ax[k].plot(X, r, 'o-', color=plt.cm.viridis(.25 + .14 * j), label=f'{a}-{b}'); print(R[-1])
for k, q in enumerate(B):
    a = ax[k]; a.set_facecolor('#161b22'); a.axhline(0, color='w', lw=.8); a.set_title(f'The {q} wave', color='w', fontsize=15); a.set_xticks(X); a.set_xticklabels(['Föglö', 'Hanko', 'Helsinki', 'Hamina'], color='w', fontsize=12); a.tick_params(colors='w'); [s.set_color('#4a5a68') for s in a.spines.values()]
ax[0].set_ylabel('swing, against Hamina = 1', color='w', fontsize=12); ax[0].legend(facecolor='#161b22', labelcolor='w', edgecolor='#4a5a68'); ax[1].text(.5, -.16, 'Below zero: the sea falls here while it rises in Hamina. At zero: the quiet line.', transform=ax[1].transAxes, color='#aeb9c5', ha='center', fontsize=12)
f.tight_layout(); f.savefig(H + '/standing-wave.png', dpi=85, facecolor='#0d1117')
pd.DataFrame(R, columns='wave years pieces foglo hanko helsinki hamina quiet_line_lon'.split()).to_csv(H + '/standing-wave.csv', index=False, lineterminator='\n')
