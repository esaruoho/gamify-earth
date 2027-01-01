# Does a storm from the Sun shield Finland, and does lightning follow?

**The storm: yes. Lightning: no link found.** After a big storm in space, cosmic radiation at Oulu falls by 2 % on average for three days, and after a very big one by 3 %. It takes about ten days to come back. Lightning over Finland did not follow the radiation up or down.

The rules were [written down and published](plan.md) before any curve, storm or lightning day was looked at.

![Cosmic radiation at Oulu since 1964, the mean of all storms, and November 2025](map.png)

| Question | Answer | How often chance does as well | Needed | |
|---|---|---|---|---|
| **Does a storm push the radiation down? (main test)** 260 storms, 1964-2026 | by 2.0 % | **under 0.02 %** (never in 10,000) | under 5 % | **yes** |
| Does lightning follow the radiation? 4,282 summer days, 8.3 million strikes | rank correlation −0.02 | 35 % | under 1 % | no link found |

**None of this is a new discovery.** That storms from the Sun push cosmic radiation away was found in 1937 and carries the name of Scott Forbush. The first test shows that the layer works, and anyone can work it out again.

## The storms
| Which storms | How many | Mean fall | Share with a fall | Chance |
|---|---|---|---|---|
| **Kp 7 or more** | 260 | 2.0 % | 85 % | **under 0.02 %** |
| First half of the years | 166 | 1.9 % | 82 % | under 0.02 % |
| Second half | 94 | 2.3 % | 89 % | under 0.02 % |
| Kp 8 or more | 95 | 3.3 % | 94 % | under 0.02 % |

Kp measures how much the compass needles of the world shake. It comes from other instruments in other places, so the two agree without sharing an error.

## Lightning
- The correlation is −0.024. Chance alone gives anything from −0.066 to +0.066 in 99 cases of 100.
- With air pressure taken out of both: −0.037, chance 15 %. With the counter in Antarctica, which feels no Finnish weather: −0.015, chance 75 %.
- **What the test could have seen:** it found a made-up link of 0.1 in 89 % of tries, one of 0.05 in 26 %, and one of 0.02 in 4 %. So a link that matters day to day is unlikely, but a small one could hide.
- Before 2004 the strikes include flashes inside clouds. Each day is compared only with the 41 days around it, so this does not tilt the result.
- This is about all of Finland by the day. It says nothing about what starts a single flash inside a cloud.

## November 2025: two sides of one storm
On 11 November 2025 the count jumped to 23 % above the six hours before: fast particles straight from the Sun. The counter in Antarctica jumped too. It was the biggest burst at Oulu since January 2005. Then the storm's cloud arrived, and by 13 November the radiation was 19 % below the middle. On 12 November the [compass at Kevo](../../magnetic/FI/test.md) made its biggest turn on record here, 8.6 degrees in an hour.

## Described, not tested
- **The Sun's eleven years** show as a wave. The highest year was 2009 (9 % above the middle), the lowest 1990 (13 % below). The lowest day was 13 June 1991, 33 % below.
- **Ten deepest falls within three days:** 31 Oct 2003 (17 %), 21 Oct 1989, 5 Aug 1972, 2 May 1978, 19 Jan 2005, 20 Jan 2026, 13 Nov 2025, 14 Mar 1989, 2 Jun 2025, 9 Mar 2012. Three of the ten are from June 2025 or later, when the Sun has been active.
- **Bursts from the Sun** of 5 % or more in an hour: 19. The biggest was 34 %, on 20 January 2005. 18 are on the station's own list. The 19th is 11 November 2025, and that list ends in 2017.
- **Air is a shield.** One hectopascal more of air pressure cuts the count by 0.74 %, worked out here from the uncorrected count. The station's own figure is 0.74 % too. Between the lowest and highest pressure at Oulu that cuts the count almost in half.

## Changed after seeing results
- **The rule for bursts.** As planned, it also caught the quick climb back after a deep fall: five of the six bursts that were missing from the station's list were that. Now the hour must also be 3 % above the highest hour of the three days before. That leaves out 28 days of rises, and some smaller true bursts with them, such as 29 October 2003.
- The two tests were not changed.

**Data:** Oulu Cosmic Ray Station (cosmicrays.oulu.fi), Sodankylä Geophysical Observatory. Its sister counter at Dome C, Antarctica, runs with the support of the French-Italian Concordia Station (IPEV program n903 and PNRA Project LTCPAA PNRA14_00091). Kp: GFZ, CC BY 4.0. Lightning: Finnish Meteorological Institute, CC BY 4.0.

Run it again: `python3 cosmic/FI/test.py COSMIC KP LIGHTNING` (numbers in `result.json`).
