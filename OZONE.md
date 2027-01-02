# The ozone layer: instructions for agents

A layer of Gamify Earth: how thick the ozone layer is above a country, and what moves it. A country is **measured** when someone brings its station. Finland is the finished example, in `ozone/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** the whole column of ozone above a place, in Dobson units, measured from the ground. A satellite's series for the same place may stand beside it, marked `satellite`. Ozone in the air we breathe belongs to [AIR.md](AIR.md).

**A quick start:** [ozone/waiting.csv](ozone/waiting.csv) lists 312 stations with their years. All of them are in one open file of 12 MB, [o3tot.zip](https://woudc.org/archive/Summaries/TotalOzone/Daily_Summary/). Finland's is already done. Pick your country's.

| Level | Name | Files in `ozone/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `months.csv`, `map.png` |
| 4 | Checked | `quality.md`: gaps, changes of instrument, what could mislead |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The world's archive is [WOUDC](https://woudc.org/). Its data is free for scientific, educational and policy use: name the institute that measured and the archive. If you use much of one station's data, the archive's policy asks you to offer the people who measured it a share as authors. NASA has daily satellite values for hundreds of places: [OMI](https://avdc.gsfc.nasa.gov/pub/data/satellite/Aura/OMI/V03/L2OVP/OMTO3/).
2. **Fetch it.** Take one station's lines out of the archive's file. The README beside it explains the 29 letters of a line. Raw data stays out of the repo.
3. **Draw it.**
   - `stations.csv`: `id,name,lat,lon,how,first,last,days,mean,high,high_date,low,low_date`. `how` starts with `ground` or `satellite`, then the instrument.
   - `normals.csv`: `station,month,days,mean`, the usual year.
   - `months.csv`: `station,year,month,days,mean`, months with at least 10 days.
```
python3 ozone/draw.py ozone/XX                       # needs matplotlib
python3 tools/ozone.py                               # checks everything and rebuilds the map
```
4. **Check it.** Stations change instruments, and two instruments seldom agree to the last per cent. Keep them apart, look for the change, and compare with the satellite year by year. At Sodankylä that is where the surprise was.
5. **Test it.** `ozone/FI/test.py` asks whether the layer is healing, whether it follows the weather, and whether storms from the Sun move it. Your station may reach back to the 1950s, before the harm was done. Write your rules down before you look. Put one sentence in `source.json` as `finding`.
6. **Get credited.** `ozone/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Safety:** give no advice about the sun and skin. Point to the country's own UV index.
