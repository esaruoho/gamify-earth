# The cosmic radiation layer: instructions for agents

A layer of Gamify Earth: how much radiation from space reaches the ground, and how the Sun pushes it away. A country is **measured** when someone brings its station. Finland is the finished example, in `cosmic/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** neutron monitors and muon counters on the ground. Leave out balloons, satellites, models, and the ordinary background radiation (that is [RADIATION.md](RADIATION.md)).

| Level | Name | Files in `cosmic/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, repaired hours, new equipment, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The stations of the world are listed at [nmdb.eu](https://www.nmdb.eu/station/). Each has its own terms, so read those, not only the network's. If they do not allow a public map, stop at `dead-ends.md`.
2. **Fetch it,** as many years as there are, corrected for air pressure. Be gentle: these are small university servers. Raw data stays out of the repo.
3. **Draw it.** Everything is per cent above or below the middle value of the station's whole record.
   - `stations.csv`: `id,name,lat,lon,first,last,hours,middle,high_day,high_date,low_day,low_date,big_burst,burst_hour`. `middle` is the middle count a minute. `big_burst` is the biggest rise of one hour over the six before, in per cent.
   - `normals.csv`: `station,year,month,days,percent`, months with at least 15 days.
```
python3 cosmic/draw.py cosmic/XX                     # needs matplotlib
python3 tools/cosmic.py                              # checks everything and rebuilds the map
```
4. **Check it.** Compare your own pressure correction with the station's. Compare known storms with another station.
5. **Test it.** `cosmic/FI/test.py` has a test of storms and one of lightning. Lightning in another country is a good new question. Write your rules down before you look. Put one sentence in `source.json` as `finding`.
6. **Get credited.** `cosmic/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** never say that the radiation is dangerous or safe.
