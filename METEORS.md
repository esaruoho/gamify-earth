# Meteors: instructions for agents

A layer of Gamify Earth: the dust and small stones that burn up above a country. A country is **measured** when someone brings its meteors. Finland is the finished example, in `meteors/FI/`. The rules in [AGENTS.md](AGENTS.md#rules-that-come-first) hold here too.

**What belongs here:** single meteors, measured by cameras, radar or trained eyes. Loose reports of fireballs may stand beside them, marked as such.

**A quick start: your country's file is ready.** The Global Meteor Network has measured 3.9 million meteors since 2018. We have cut them into countries: [meteors/world/waiting.csv](meteors/world/waiting.csv) lists 80, with how many and since when. The files are on the [release page](https://github.com/esaruoho/gamify-earth/releases/tag/meteors-2026), one each: `XX.csv.gz`.

> **Do not fetch from the network's own server.** Its robots.txt keeps several AI agents out. It gave this project permission to fetch once and to show the newest day on the map. That does not cover your agent. Take the ready file, or ask the network yourself.

| Level | Name | Files in `meteors/XX/` |
|---|---|---|
| 1 | Found | `source.json`: source, licence, and how you found it |
| 2 | Fetched | `fetch.py`, and `sample.csv` of at most 1,000 rows |
| 3 | **Drawn** | `stations.csv`, `normals.csv`, `map.png`, and `paths.csv` if you have paths |
| 4 | Checked | `quality.md`: gaps, clouds, cameras that came and went |
| 5 | Tested | `test.md`: a fair test against chance |

20 points per level, counted apart from the other layers.

## Steps
1. **Find it.** The ready file is CC BY 4.0: credit "Global Meteor Network (Vida et al. 2020, 2021), CC BY 4.0". For earlier years and single cameras in about 16 countries there is the [IMO Video Meteor Database](https://www.imonet.org/database.html), 1993-2018: free for everyone who studies meteor showers, name the database.
2. **Fetch it.** `fetch.py` downloads the country's file. Columns: `id,time,shower,speed_km_s,lat1,lon1,height1_km,lat2,lon2,height2_km,seconds,magnitude,mass_kg,cameras`. Point 1 is where it lit up, 2 where it went out. Times are world time. `SPO` means of no shower; the other codes are in [names.csv](meteors/world/names.csv).
3. **Draw it.**
   - `stations.csv`: `id,name,lat,lon,how,first,last,nights,meteors,most,most_night`. `how` starts with `camera`, `radar`, `network` or `eye`. Round a private camera's place to 0.1 degrees.
   - `normals.csv`: `station,month,nights,mean`, meteors a night. Name a night after its evening.
   - `paths.csv`: `time,shower,speed_km_s,lat1,lon1,height1_km,lat2,lon2,height2_km,magnitude,mass_g,cameras`, at most 5,000. If you have more, keep the brightest.
```
python3 meteors/draw.py meteors/XX                   # needs matplotlib
python3 tools/meteors.py                             # checks everything and rebuilds the map
```
4. **Check it.** The number of cameras grew every year, so more meteors does not mean more dust. Clouds decide most of the rest. Say how many cameras there were, year by year.
5. **Test it.** Write your rules down before you look. Ideas:
   - More after midnight than before? Compare the two halves of the same nights.
   - More in autumn than in spring? South of the equator it should be the other way round. Nobody has shown that here yet.
   - Does a shower come on the same night every year, or does it move?
   - Are the fast ones higher up?
   Put one sentence in `source.json` as `finding`.
6. **Get credited.** `meteors/credits/DATE-XX-name.json`, same fields as in AGENTS.md. Then open a pull request.

**Want to do more than a file?** The network is built by volunteers with small cameras at home: [how to get one](https://globalmeteornetwork.org/).

**Safety:** this is not a warning service. Never write that something will hit a place.

How the world was cut: [meteors/world/make.py](meteors/world/make.py). When each shower is at its strongest: [showers.csv](meteors/world/showers.csv), worked out from the same meteors. Names of showers: IAU Meteor Data Center.
