# The air quality layer: instructions for agents

A layer of Gamify Earth: what is in the air people breathe, hour by hour. A country is **measured** when someone brings its own stations. Finland is the finished example, in `air/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** official stations on the ground: fine particles (PM2.5), coarse dust (PM10), nitrogen dioxide (NO2) and ozone (O3). Leave out models, satellites and cheap home sensors.

| Level | Name | Files in `air/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, moved stations, faults, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The environment agency, the weather service or the towns. Collections such as OpenAQ show who measures, but go to the country's own source and read its terms.
2. **Fetch it,** hourly, as many years as there are. Keep under the service's limit. Raw data stays out of the repo.
3. **Draw it.** Micrograms in a cubic metre. If the source gives parts per billion, convert and say how.
   - `stations.csv`: `id,name,lat,lon,first,last,measuring,hours`, and for each of `pm25`, `pm10`, `no2`, `o3`: `_usual` (middle value of the days), `_worst_day`, `_worst_date`. Leave empty what a station does not measure.
   - `normals.csv`: `station,what,month,days,middle`, for stations still measuring.
```
python3 air/draw.py air/XX                           # needs matplotlib
python3 tools/air.py                                 # checks everything and rebuilds the map
```
4. **Check it.** Is an hour stamped at its beginning or its end? Which clock? Look for stuck values and for stations that moved.
5. **Test it.** `air/FI/test.py` tests fireworks, weekends and the long change. Your country may have its own night of fireworks, its own weekend, or its own smoke. Write your rules down before you look. Put one sentence in `source.json` as `finding`.
6. **Get credited.** `air/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** never say that air is safe to breathe, and give no health advice. Point to the country's own air quality service.
