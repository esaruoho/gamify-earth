"""Local mast positive control. Run with the same five seasonal CSVs as make_grid.
Coordinates: see test.md. Requires numpy. No data downloads.
"""
import csv
from pathlib import Path
import sys
import numpy as np

rng = np.random.default_rng(5812)
masts = list(csv.DictReader(open(Path(__file__).with_name("masts.csv"))))
rows = [r for path in sys.argv[1:] for r in csv.DictReader(open(path)) if r["kind"] == "ground"]
days, inv = np.unique([r["time_utc"][:10] for r in rows], return_inverse=True)
lat = np.array([float(r["lat"]) for r in rows])
lon = np.array([float(r["lon"]) for r in rows])
# Shift entire storm days together, preserving clustering; uniform area in annulus.
angles = rng.uniform(0, 2*np.pi, (1000, len(days)))
radii = np.sqrt(rng.uniform(3**2, 8**2, angles.shape))
dx, dy = radii*np.cos(angles), radii*np.sin(angles)
for radius in [1, 2]:
    actual = np.zeros(len(days), dtype=int)
    simulated = np.zeros((1000, len(days)), dtype=int)
    print("radius km", radius)
    for mast in masts:
        la, lo = float(mast["lat"]), float(mast["lon"])
        x = (lon-lo)*111.2*np.cos(np.deg2rad(la))
        y = (lat-la)*111.2
        mask = np.hypot(x,y) <= radius+8
        x, y, ids = x[mask], y[mask], inv[mask]
        obs = np.bincount(ids[np.hypot(x,y) <= radius], minlength=len(days))
        actual += obs
        hits = (x[None,:]+dx[:,ids])**2+(y[None,:]+dy[:,ids])**2 <= radius**2
        sim = np.array([np.bincount(ids[h], minlength=len(days)) for h in hits])
        simulated += sim
        print(mast["name"], int(obs.sum()), round(sim.sum(axis=1).mean(),2))
    null = simulated.sum(axis=1)
    expected = simulated.mean(axis=0)
    samples = rng.integers(0,len(days),(3000,len(days)))
    ratios = actual[samples].sum(axis=1)/expected[samples].sum(axis=1)
    print("ground records", len(rows), "days", len(days), "actual", actual.sum(),
          "expected", round(null.mean(),3), "ratio", round(actual.sum()/null.mean(),3),
          "95% day-bootstrap", np.quantile(ratios,[.025,.975]),
          "upper-tail Monte Carlo p", (1+sum(null>=actual.sum()))/(1+len(null)))
