"""Meteors: check every contribution in meteors/, and rebuild docs/meteors.js and the score in README.md.
Standard library only. usage: python3 tools/meteors.py          (exit code 1 if something needs fixing)"""
import csv, os
from common import ROOT
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    A, U = rows(d + '/stations.csv'), {}; K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice'); c['st'] = []
    for r in rows(d + '/normals.csv'):
        m, v = int(r['month']), float(r['mean']); need(1 <= m <= 12 and 0 < v < 20000 and int(r['nights']) > 0, f'{name}/normals.csv: impossible row {r}'); U.setdefault(r['station'], [None] * 12)[m - 1] = round(v, 1)
    need(set(U) <= K, f'{name}: a station that is not in stations.csv')
    for s in A:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); need(s['how'].split(',')[0] in ('camera', 'radar', 'network', 'eye'), f'{name}/stations.csv: how must start with camera, radar, network or eye'); need(s['id'] in U, f"{name}: {s['id']} has no months")
        c['st'].append(dict(i=s['id'], n=s['name'], y=round(float(s['lat']), 2), x=round(float(s['lon']), 2), h=s['how'].split(',')[0], f=s['first'][:4], l=s['last'][:4], k=int(s['nights']), m=int(s['meteors']), b=[int(s['most']), s['most_night']], u=U.get(s['id'])))
    if os.path.exists(d + '/paths.csv'):
        P = rows(d + '/paths.csv'); need(len(P) <= 5000, f'{name}/paths.csv: at most 5,000 paths. Keep the brightest'); c['tr'] = []
        for r in P:
            v, h, e = float(r['speed_km_s']), float(r['height1_km']), float(r['height2_km']); need(0 < v < 90 and 10 < e and h < 200, f'{name}/paths.csv: impossible row {r}')
            c['tr'].append([r['time'], r['shower'], round(v, 1), *(round(float(r[k]), 2) for k in ('lat1', 'lon1')), round(h), *(round(float(r[k]), 2) for k in ('lat2', 'lon2')), round(e), float(r['magnitude']), float(r['mass_g']), int(r['cameras'])])


W = {r['code']: [int(r['meteors']), r['first'][:4]] for r in rows(ROOT + '/meteors/world/waiting.csv')}
H = {r['code']: [r['name'], r['peak'], r['from'], r['to'], int(r['share_at_peak_pct']), int(r['speed_km_s'])] for r in rows(ROOT + '/meteors/world/showers.csv')}
P = {}
C = read('meteors', drawn)
score('meteors', C, P)
finish('meteors', 'METEORS', C, P, 'meteors', dict(w=[[k, *v] for k, v in W.items()], h=[[k, *v] for k, v in H.items()]))
