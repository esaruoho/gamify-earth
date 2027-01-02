"""The ozone layer: check every contribution in ozone/, and rebuild docs/ozone.js and the score in README.md.
Standard library only. usage: python3 tools/ozone.py          (exit code 1 if something needs fixing)"""
from layer import finish, need, read, rows, score


def drawn(name, d, c):
    A, U, M = rows(d + '/stations.csv'), {}, {}; K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice'); c['st'] = []
    for r in rows(d + '/normals.csv'):
        m, v = int(r['month']), float(r['mean']); need(1 <= m <= 12 and 100 < v < 700, f'{name}/normals.csv: impossible row {r}'); U.setdefault(r['station'], [None] * 12)[m - 1] = round(v)
    for r in rows(d + '/months.csv'):
        y, m, v = int(r['year']), int(r['month']), float(r['mean']); need(1920 < y < 2100 and 1 <= m <= 12 and 100 < v < 700, f'{name}/months.csv: impossible row {r}'); M.setdefault(r['station'], []).append([y * 12 + m - 1, round(v)])
    need(set(U) | set(M) <= K, f'{name}: a station that is not in stations.csv')
    for s in A:
        i, a, lo, hi = s['id'], float(s['mean']), float(s['low']), float(s['high'])
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); need(50 < lo <= a <= hi < 700, f'{name}/stations.csv: is this in Dobson units? {s}'); need(s['how'].split(',')[0] in ('ground', 'satellite'), f'{name}/stations.csv: how must start with ground or satellite'); need(i in U and i in M, f'{name}: {i} has no months')
        c['st'].append(dict(i=i, n=s['name'], y=round(float(s['lat']), 3), x=round(float(s['lon']), 3), h=s['how'].split(',')[0], f=s['first'][:4], l=s['last'][:4], a=round(a), hi=[round(hi), s['high_date']], lo=[round(lo), s['low_date']], u=U.get(i), m=sorted(M.get(i, []))))


P = {}
C = read('ozone', drawn)
score('ozone', C, P)
finish('ozone', 'OZONE', C, P, 'ozone layer')
