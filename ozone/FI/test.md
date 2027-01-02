# Is the ozone layer above Finland getting thicker again?

**Not settled.** The instrument at Sodankylä says yes: 1.4 % thicker in ten years since 2000. That passes the rule we set. But NASA's satellite, looking at the same place, sees less than half of it, and the instrument drifts upward against the satellite. We do not trust the yes.

The rules were [written down and published](plan.md) before any series was drawn.

![Where it is measured, the usual year, every month, each year and each March](map.png)

| Question | Answer | How often chance does as well | Needed | |
|---|---|---|---|---|
| **Is it getting thicker? (main test)** 26 years, 2000-2026 | +1.4 % in ten years (0.1 to 2.7) | **3.7 %** | under 5 % | passes, **but see below** |
| Does it follow the weather? 8,691 days since 2001 | thinner when air pressure is high, correlation −0.33 | 0.007 % (never in any shift) | under 1 % | **yes** |
| Do storms from the Sun change it? 114 storms | +0.02 % | 98 % | under 1 % | not seen |

## Why we do not trust the yes
| Same question, other data | In ten years | Chance |
|---|---|---|
| NASA's satellite over Sodankylä, 2005-2026 | +0.6 % | 62 % |
| The same over Jokioinen | +0.9 % | 30 % |
| The same over Helsinki | +0.7 % | 38 % |
| Sodankylä's instrument, 1990-2026 | +1.2 % | 1.9 % |
| Sodankylä, March alone | +1.1 % | 63 % |
| Brewer, only 2000-2009 | +2.9 % | 27 % |

- **The instrument against the satellite (looked at afterwards):** it rises 0.9 % in ten years compared with OMI. We cannot tell which one drifts.
- **On the same days only, 2005-2026:** the instrument says +1.5 %, the satellite +0.6 %.
- **One year decides:** leave out the right single year and chance does as well in 14 cases of 100.
- **What the test could see:** a slope of 2.2 % in ten years would be found nine times in ten. What others expect from the ban on the harmful gases is smaller than that, so a true recovery could hide here. Every one of these lines points up, but they share the same air and mostly the same years, so they are not separate witnesses.

## The weather
When the air pressure is 10 hPa higher than usual for the season, the ozone layer is about 8 units (2.5 %) thinner. Between the tenth of days with the highest and the lowest pressure the difference is 9 %. The satellite sees the same. This has been known since Gordon Dobson's measurements in the 1920s: under high pressure the lower atmosphere reaches higher and the layer above is squeezed aside.

## Storms from the Sun
The same kind of storms that push cosmic radiation down by 2 % (the [Forbush decrease](../../cosmic/FI/test.md)) left no mark on the ozone layer over Sodankylä. A change of about 3 % would have been found nine times in ten, a smaller one could hide. Solar storms are known to destroy ozone far above the layer, where there is little of it. This test cannot see that.

## Described, not tested
- **The usual year:** about 380 units in March and April, 280 in October. Winds carry ozone north all winter.
- **The thinnest March** since 1990 was in 2025: 304 units against a usual 380. The satellite says the same: 296. Next came 1996 (313) and 2011 (337).
- **The thinnest days:** 182 units on 23 January 1996 and 13 January 2001. An ozone hole is counted from 220 down, but these were short visits of thin air in midwinter, when the Sun hardly rises.
- **The thickest day:** 506 units, 24 February 2010.

## Changed after seeing results
- The comparison of instruments year by year, the same-days test and leaving out single years were added after the main result. They made the answer weaker, not stronger.
- The plan said SAOZ was one instrument all the way. It was changed in January 1995. The main test is not touched by that, the line from 1990 is.
- Thickest and thinnest satellite days: low Sun left out.

Run it again: `fetch.py`, then `test.py` (numbers in `result.json`).
