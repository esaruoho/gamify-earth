"""Air quality: check every contribution in air/, and rebuild docs/air.js and the score in README.md.
Standard library only. usage: python3 tools/air.py          (exit code 1 if something needs fixing)"""
from layer import finish, need, read, rows, score
WHAT = ('pm25', 'pm10', 'no2', 'o3')


def drawn(name, d, c):
    N, A = {}, rows(d + '/stations.csv'); K = {s['id'] for s in A}; need(len(K) == len(A), f'{name}/stations.csv: the same id twice'); c['st'] = []
    for r in rows(d + '/normals.csv'):
        m, v = int(r['month']), float(r['middle']); need(r['what'] in WHAT and 1 <= m <= 12 and -10 < v < 600, f'{name}/normals.csv: impossible row {r}'); N.setdefault(r['station'], {}).setdefault(r['what'], [None] * 12)[m - 1] = round(v, 1)
    need(set(N) <= K, f'{name}: a station that is not in stations.csv')
    for s in A:
        need(-90 <= float(s['lat']) <= 90 and -180 <= float(s['lon']) <= 180, f'{name}/stations.csv: impossible place {s}'); W = {}
        for w in WHAT:
            if s.get(w + '_usual'): a, b = float(s[w + '_usual']), float(s[w + '_worst_day']); need(-10 < a <= b < 2000, f'{name}/stations.csv: is this in micrograms? {s}'); W[w] = [a, b, s[w + '_worst_date']]
        c['st'].append(dict(i=s['id'], n=s['name'], y=round(float(s['lat']), 5), x=round(float(s['lon']), 5), f=s['first'][:4], l=s['last'][:4], on=int(s['measuring']), w=W, **({'m': N[s['id']]} if s['id'] in N else {})))


P = {}
C = read('air', drawn)
score('air', C, P)
finish('air', 'AIR', C, P, 'air quality')
