# Is the sea catching up with the rising land of Finland?

**It looks like it, but the sign is weak.** Since 1923 the sinking of the sea has slowed by about 2 mm a year (0.3 to 3.7). Chance alone does as well 1.6 % of the time, which passes our line of 5 %. But leave out the first ten years, or the last ten, and it no longer passes.

The rules were [written down and published](plan.md) before any rate or curve was worked out.

![How fast the sea sinks at each gauge, and every year since 1879](map.png)

| Question | Answer | How often chance does as well | Needed | |
|---|---|---|---|---|
| **Has the sinking slowed? (main test)** 1923-2025, 13 gauges | by 2.0 mm a year, last half against first half | **1.6 %** | under 5 % | **yes, but see below** |
| Does the sea sink fastest where the ground rises fastest? | rank correlation 0.93 at 10 gauges | 0.02 % | under 1 % | yes |
| Do storm floods reach higher above the year's level? | no: 2 cm lower in ten years, 1972-2026 | 9 % | under 1 % | no change to see |

**None of this is a new discovery.** That Finland rises and the world's sea rises is well known, and the institute and others have studied it with finer tools. Here anyone can work it out again from open files.

## The main test, and its weak side
Ground that rises steadily cannot bend the curve. Only the sea can, or the wind.

| Which years | Slowed by, mm a year | 95 % range | Chance |
|---|---|---|---|
| **All, 1923-2025** | 2.0 | 0.3 to 3.7 | **1.6 %** |
| Without the first ten years | 1.3 | -0.7 to 3.3 | 21 % |
| Without the last ten years | 1.6 | -0.4 to 3.5 | 12 % |
| South of 62 degrees north | 2.0 | 0.4 to 3.6 | 1.7 % |
| North of 62 degrees north | 2.5 | 0.8 to 4.2 | 0.2 % |

The two halves of the coast share the same winds and the same water, so they are not two separate proofs.

**What the test can see:** among made-up curves with no change, it raised a false alarm in 3 % (allowed: 5 %). It found a true slowing of 1 mm a year in only 18 % of tries, and of 2 mm a year in 64 %. Windy years move the whole sea by about 7 cm, and that hides a lot.

## Storm floods
In a usual storm year the highest hour stands 92 cm above that year's mean. The years swing widely, and no change can be told from chance. One thing was added after seeing results: a check that the highest readings are storms and not faults ([quality.md](quality.md)).

## The ground
The sea's rate plus the rise of the ground by GPS gives the sea's own rise: **2.4 mm a year** in the middle, from 1.0 to 3.1 between gauges, over the years 1933-2025. The GPS has only measured for the last decades, and we assume the ground rose as fast before.

## Where the sea already gains on the land
Over the last 30 years (1996-2025) the sea rose against the shore at Hamina (2.2 mm a year), Hanko and Helsinki (1.4). It still sinks everywhere else, fastest at Vaasa (4.7). Thirty years are few, and no test was made of these.

## Limits
- Only 37 years between 1933 and 2025 are whole at all 13 gauges. The rates in the map's first picture and the GPS comparison use those.
- The seven gauges that stopped by the 1930s were left out.
- Nothing here is a forecast or a flood warning.

**Run it again:** `fetch.py`, `test.py`, `tables.py`, then `sealevel/draw.py`. The monthly means come from [PSMSL](https://psmsl.org/data/obtaining/), the GPS rates from the [Nevada Geodetic Laboratory](https://geodesy.unr.edu/) (Blewitt, Hammond and Kreemer 2018, file midas.IGS14.txt). All numbers: [result.json](result.json).

**Also:** [the standing waves of the Gulf of Finland](standing-wave.md), which have kept their places for 55 years.
