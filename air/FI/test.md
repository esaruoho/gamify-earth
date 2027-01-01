# How much do New Year's fireworks dirty Finland's air?

**For three hours, a lot.** In the first three hours of the year the middle station has 6.8 micrograms more fine particles in a cubic metre of air than on the nights around it. That is well over double the usual 4.6. By the morning it is gone.

The rules were [written down and published](plan.md) before any value was looked at.

![Stations, New Year's night, each year, car exhaust by the clock, and the long change](map.png)

| Question | Answer | How often chance does as well | Needed | |
|---|---|---|---|---|
| **Do fireworks dirty the air? (main test)** 24 New Years, 2004-2027 | fine particles +6.8 µg | **under 0.02 %** (never in 10,000) | under 5 % | **yes** |
| Is there less car exhaust at weekends? 1,888 weeks | nitrogen dioxide −28 % | under 0.02 % | under 1 % | yes |
| Has the air become cleaner since 2005? Nitrogen dioxide, 132 stations | −3.8 % a year, −55 % in all | under 0.02 % | under 1 % | yes |
| The same, fine particles, 69 stations | −3.4 % a year, −51 % in all | under 0.02 % | under 1 % | yes |

**None of this is a new discovery.** The towns and the institute report the same things. Here anyone can work them out again from open files.

## Fireworks
| | New Years | Extra, µg in a m³ | Years with extra | Chance |
|---|---|---|---|---|
| **Fine particles, all stations** | 24 | 6.8 | 22 | **under 0.02 %** |
| Coarse dust, from 1994 | 34 | 12 | 33 | under 0.02 % |
| Fine particles, south of 62 degrees north | 21 | 8.4 | 20 | under 0.02 % |
| Fine particles, north of it | 18 | 2.0 | 14 | 0.04 % |

- **The first rise comes at six in the evening,** when families light theirs. The peak is between midnight and one: 20 µg on average since 2010, four times the usual.
- **The wind decides.** On still nights the smoke stays: 2012 had 29 µg extra. In 2019 and 2022 there was none to see.
- **This New Year (2027)** was mild: 2.1 µg extra at the middle station. The highest hour was 53 µg, at Lohja Harjula.
- **Biggest hours:** 286 µg at Vallila in Helsinki in 2003, 252 at Hakunila in Vantaa in 2012, 194 at Tikkurila in Vantaa in 2026.
- The extra looks smaller in the last fifteen years than before. That was not one of our questions, and the weather and the stations differ from year to year, so we do not claim it.

## Weekends and the long change
- The weekend was cleaner in 89 weeks of 100. The size has stayed much the same since 1990, between 20 and 35 %.
- **Coarse dust** is down 40 % since 2005 (not one of the planned questions). **Ozone** has not changed: +0.1 % a year, chance 38 %.
- What made the air cleaner is not tested here. Cleaner engines and fuels are the usual answer.

## Described, not tested
- **Spring dust:** in March and April coarse dust is 21 µg on average, against 12 in the rest of the year. The dust is winter's sand and worn asphalt.
- **Ozone peaks in April,** when the sun is high and the snow still lies.
- **The days when the whole country had the most fine particles:** 1 and 2 April 2008, 8 August 2010, 7 February 2014, 26 February 2025, 6 and 7 November 2011, 14 February 2012. We have not looked into what caused them.
- **Days over 15 µg of fine particles** (the World Health Organization's guideline for one day): 12 station days of 100 in 2010, and 2 or 3 of 100 in 2021-2026. The set of stations has changed, too.

## Changed after seeing results
- Coarse dust and ozone were added to the long change. The planned tests were not changed.
- For New Year 2027 only the nights before could be used, since the nights after had not come yet.

Run it again: `fetch.py`, `gather.py`, `test.py`, `tables.py` (numbers in `result.json`).
