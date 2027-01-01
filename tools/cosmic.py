"""Cosmic radiation: check every contribution in cosmic/, and rebuild docs/cosmic.js and the score in README.md.
Standard library only. usage: python3 tools/cosmic.py          (exit code 1 if something needs fixing)"""
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    N, A = {}, rows(d + '/stations.csv'); K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice'); c['st'] = []
    for r in rows(d + '/normals.csv'):
        y, m, v = int(r['year']), int(r['month']), float(r['percent']); need(1930 < y < 2200 and 1 <= m <= 12 and abs(v) < 60, f'{name}/normals.csv: impossible row {r}'); N.setdefault(r['station'], {})[y * 12 + m - 1] = round(v, 1)
    need(set(N) == K, f'{name}: stations.csv and normals.csv name different stations')
    for s in A:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); need(-60 < float(s['low_day']) < 0 < float(s['high_day']) < 60, f'{name}/stations.csv: is this in per cent from the middle? {s}'); q = N.get(s['id'], {0: 0}); a = min(q)
        c['st'].append(dict(i=s['id'], n=s['name'], y=float(s['lat']), x=float(s['lon']), f=s['first'][:7], u=float(s['middle']), hi=[float(s['high_day']), s['high_date']], lo=[float(s['low_day']), s['low_date']], b=[float(s['big_burst']), s['burst_hour']], m0=a, m=[q.get(k) for k in range(a, max(q) + 1)]))


P = {}
C = read('cosmic', drawn)
score('cosmic', C, P)
finish('cosmic', 'COSMIC', C, P, 'cosmic radiation')
