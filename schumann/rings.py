"""The quiet rings of a flash: see plan-rings.md.
usage: rings.py FLASHES.npz FOLDER [FOLDER ...]   FLASHES: arrays FL and FI with unix second, lat, lon, kA. Folders of pieces as in hum.py."""
import sys, os, json, numpy as np, datetime as D
from concurrent.futures import ThreadPoolExecutor
W = 512; han = np.hanning(W); fr = np.fft.rfftfreq(W, 1 / 256); B = ((6.5, 9.5), (12.5, 15.5), (18.5, 22))
M = [(fr >= a) & (fr <= b) for a, b in B]; wide = (fr >= 5) & (fr <= 45); la0, lo0 = np.radians([37.03, -3.32]); LIM = {'FL': 100, 'FI': 50}; C = ('turned', 'ns', 'ew')


def bearing(a, o):
    a, o = np.radians(a), np.radians(o); return np.arctan2(np.sin(o - lo0) * np.cos(a), np.cos(la0) * np.sin(a) - np.sin(la0) * np.cos(a) * np.cos(o - lo0))


def files(folders):
    F = {}
    for h in folders:
        for q in os.listdir(h):
            if q.endswith('.i2') and os.path.getsize(os.path.join(h, q)) == 921600: F.setdefault(q[:8], {})[int(q[9])] = os.path.join(h, q)
    return {k: v for k, v in F.items() if len(v) == 2}


def piece(a):
    k, F, E = a; rng = np.random.default_rng(int(k)); x = np.stack([np.fromfile(F[c], '<i2').astype(float) for c in (0, 1)])
    S = np.stack([x[:, i * 256:i * 256 + W] for i in range(1799)], 1); S = S - S.mean(2)[:, :, None]; Y = np.fft.rfft(S * han, axis=2)      # coil, second, frequency
    pw = (abs(Y[:, :, wide])**2).sum((0, 2)); ok = pw <= 10 * np.percentile(pw, 99); out = []
    def ex(s, v):
        if not (0 <= s <= 1798 and ok[s]): return None
        q = [s + d for d in (*range(-15, -5, 2), *range(6, 16, 2)) if 0 <= s + d <= 1798 and ok[s + d]]
        return abs(v[s])**2 - (abs(v[q])**2).mean(0) if len(q) > 4 else None
    for (g, s), b in E.items():
        V = {'turned': -np.sin(b) * Y[0] + np.cos(b) * Y[1], 'ns': Y[0], 'ew': Y[1]}      # the field of a wave lies across its path
        P = {c: ex(s, v) for c, v in V.items()}
        if P['turned'] is None: continue
        T = V['turned'][:, M[0]]; A = (abs(T)**2).mean(1); N = []
        for _ in range(1000):
            d = int(rng.integers(20, 301)) * (1 if rng.random() < .5 else -1); j = s + d if 0 <= s + d <= 1798 else s - d; e = 0.
            if 0 <= j <= 1798 and ok[j]:
                q = [j + i for i in (*range(-15, -5, 2), *range(6, 16, 2)) if 0 <= j + i <= 1798 and ok[j + i]]
                if len(q) > 4: e = A[j] - A[q].mean()
            N.append(e)
        out.append((g, k, P, np.array(N)))
    return out


if __name__ == '__main__':
    Z = np.load(sys.argv[1]); F = files(sys.argv[2:]); ev = {}
    for g, k in LIM.items():
        for t, a, o, I in Z[g]:
            h = D.datetime.fromtimestamp(t, D.timezone.utc).strftime('%y%m%d%H')
            if abs(I) >= k and h in F: ev.setdefault(h, {}).setdefault((g, int(t % 3600)), bearing(a, o))
    with ThreadPoolExecutor(6) as X: R = [r for o in X.map(piece, [(k, F[k], ev[k]) for k in sorted(ev)]) for r in o]
    res = {}; hh = {}; rng = np.random.default_rng(1)
    for g in LIM:
        r = [q for q in R if q[0] == g]; hs = sorted({q[1] for q in r}); obs = np.mean([q[2]['turned'][M[0]].mean() for q in r]); nul = np.mean([q[3] for q in r], 0)
        res[g] = dict(seconds=len(r), half_hours=len(hs), first_note=float(obs), moved_mean=float(nul.mean()), moved_sd=float(nul.std()), chance=float((1 + (nul >= obs).sum()) / 1001))
        hh[g] = {c: np.array([np.sum([q[2][c] for q in r if q[1] == h], 0) for h in hs]) for c in C}
    for c in C:
        bs = {}
        for g in LIM:
            bb = np.stack([hh[g][c][:, m].mean(1) for m in M], 1); i = rng.integers(0, len(bb), (10000, len(bb))); bs[g] = bb[i].sum(1); t = bb.sum(0); res[g][c] = dict(second=float(t[1] / t[0]), third=float(t[2] / t[0]))
        for j, nm in ((2, 'third'), (1, 'second')):
            a, b = bs['FL'], bs['FI']; good = (a[:, 0] > 0) & (b[:, 0] > 0) & (a[:, j] * b[:, 0] < b[:, j] * a[:, 0])      # a draw where a first note is not heard counts against us
            res[f'{nm}_{c}_chance'] = float(1 - good.mean()); res[f'{nm}_{c}_range'] = {g: [float(v) for v in np.percentile(bs[g][:, j] / bs[g][:, 0], [2.5, 97.5])] for g in LIM}
    print(json.dumps(res, indent=1)); H = os.path.dirname(os.path.abspath(__file__)); json.dump(res, open(H + '/rings.json', 'w'), indent=1)
    np.savez(sys.argv[1].replace('.npz', '-spectra.npz'), f=fr, **{g + c: hh[g][c] for g in LIM for c in C})
