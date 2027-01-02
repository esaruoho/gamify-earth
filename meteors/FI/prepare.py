"""From the raw files to stations.csv, normals.csv and paths.csv. Standard library only.
usage: python3 meteors/FI/prepare.py IMO/meteors.csv FI.csv.gz          the first from fetch.py, the second from the project's release page (Global Meteor Network)"""
import csv, gzip, os, sys
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__)) + '/'; A = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); G = list(csv.DictReader(gzip.open(sys.argv[2], 'rt', encoding='utf-8')))
def out(f, head, R):
    with open(H + f, 'w', newline='', encoding='utf-8') as o: w = csv.writer(o, lineterminator='\n'); w.writerow(head); w.writerows(R)
import datetime as D
night = lambda t: str((D.datetime.fromisoformat(t) - D.timedelta(hours=10)).date())  # a night is named after its evening; the middle of the night is about 22:15 world time
S, N = [], []
for i, name, lat, lon, how, M in [('FINEXCAM', 'Kuusankoski', 60.9, 26.7, 'camera, Ilkka Yrjölä, one video camera', [(r['night'], r['shower']) for r in A if r['camera'] == 'FINEXCAM']), ('ILKKA', 'Kuusankoski, older camera', 60.9, 26.7, 'camera, Ilkka Yrjölä, one sharper camera with a narrow view', [(r['night'], r['shower']) for r in A if r['camera'] == 'ILKKA']), ('GMN', 'Global Meteor Network', 61.5, 23.5, 'network, nine Finnish cameras and one Russian; paths over Finland seen by two or more', [(night(r['time']), r['shower']) for r in G])]:
    c = defaultdict(int)
    for n, _ in M: c[n] += 1
    S.append((i, name, lat, lon, how, min(c), max(c), len(c), len(M), max(c.values()), max(c, key=c.get)))
    for m in range(1, 13):
        v = [k for n, k in c.items() if int(n[5:7]) == m]
        if len(v) >= 5: N.append((i, m, len(v), round(sum(v) / len(v), 1)))
out('stations.csv', 'id,name,lat,lon,how,first,last,nights,meteors,most,most_night'.split(','), S); out('normals.csv', 'station,month,nights,mean'.split(','), N)
r3 = lambda v, n=3: round(float(v), n)
out('paths.csv', 'time,shower,speed_km_s,lat1,lon1,height1_km,lat2,lon2,height2_km,magnitude,mass_g,cameras'.split(','), [(r['time'], r['shower'], r3(r['speed_km_s'], 1), r3(r['lat1']), r3(r['lon1']), r3(r['height1_km'], 1), r3(r['lat2']), r3(r['lon2']), r3(r['height2_km'], 1), r3(r['magnitude'], 1), r3(float(r['mass_kg']) * 1000, 4), len(r['cameras'].split(','))) for r in G])
for s in S: print(*s)
