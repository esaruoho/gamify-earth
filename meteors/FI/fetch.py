"""Finland's meteors: the two Finnish cameras of the IMO Video Meteor Network, from the Video Meteor Database (imonet.org, free for everyone who studies meteor showers, name the database).
usage: python3 meteors/FI/fetch.py OUTDIR          standard library only. Fetches five small dBase files, writes OUTDIR/meteors.csv, and meteors/FI/sample.csv
Times are world time. A night is named after the evening it began."""
import csv, datetime as D, os, struct, sys, time, urllib.request
U, CAM = 'http://www.imonet.org/download/data/all/', {'fine': 'FINEXCAM', 'ilkk': 'ILKKA'}


def dbf(p):
    b = open(p, 'rb').read(); n, h, w = struct.unpack('<IHH', b[4:12]); F, i = [], 32
    while b[i] != 13: F.append((b[i:i + 11].split(b'\0')[0].decode(), b[i + 16])); i += 32
    for k in range(n):
        r, o, d = b[h + k * w:h + (k + 1) * w], 1, {}
        for a, l in F: d[a] = r[o:o + l].decode('cp850').strip(); o += l
        if r[:1] != b'*': yield d


def table(O):
    R = []
    for c, name in CAM.items():
        N = {r['ID']: D.date(int(r['YEAR']), int(r['MONTH']), int(r['DAY'][:2])) for r in dbf(f'{O}/{c}head.dbf')}
        for r in dbf(f'{O}/{c}data.dbf'):
            a = N[r['ID']]; h = int(r['HOUR']); t = D.datetime(a.year, a.month, a.day, h, int(r['MIN']), min(59, int(r['SEC']))) + D.timedelta(h < 12); R.append((name, a.isoformat(), t.isoformat(' '), r['REM'], r['MAG'], r['VEL']))
    return sorted(R)


if __name__ == '__main__':
    O = sys.argv[1].rstrip('/'); os.makedirs(O, exist_ok=True)
    for f in [c + k for c in CAM for k in ('head', 'data')]:
        if not os.path.exists(f'{O}/{f}.dbf'): open(f'{O}/{f}.dbf', 'wb').write(urllib.request.urlopen(U + f + '.dbf', timeout=120).read()); time.sleep(2)
    R = table(O); H = ['camera', 'night', 'time', 'shower', 'magnitude', 'speed_degrees_per_second']
    for p, Q in ((O + '/meteors.csv', R), (os.path.dirname(os.path.abspath(__file__)) + '/sample.csv', R[::len(R) // 990 + 1])):
        with open(p, 'w', newline='', encoding='utf-8') as o: w = csv.writer(o, lineterminator='\n'); w.writerow(H); w.writerows(Q)
    print(len(R), 'meteors,', len({(r[0], r[1]) for r in R}), 'nights')
