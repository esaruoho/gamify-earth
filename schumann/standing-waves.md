# Where are the Earth's standing waves, and do they stand still?

**We can calculate where they are. Each one stands still around its own lightning flash, but it lasts only a fraction of a second. The sum of them all moves with the world's storms.**

This is a calculation, not a measurement.

![Where the three lowest notes are strong and weak](standing-waves.png)

## One flash
A flash sends a wave around the Earth in all directions. It meets itself coming the other way, and some rings around the flash stay quiet. For the electric part:

| Note | Quiet rings, distance from the flash |
|---|---|
| 7.8 Hz | 10,100 km |
| 14.1 Hz | 6,300 and 14,000 km |
| 20.4 Hz | 4,800, 10,100 and 15,700 km |

It is strong at the flash and again on the opposite side of the Earth. The magnetic part is the other way round: for the lowest note it is strongest about 10,000 km away. The rings are not quite silent, because the wave loses strength on its way.

The note dies out in about a fifth of a second. The next flash, somewhere else, draws its rings in another place.

## All flashes together
There are about 50 a second, so the rings fill each other in. In the sum no place is silent: the weakest still has about a fifth of the power of the strongest. It follows the storms, which are at their strongest in the afternoon: first over Asia, then Africa, then the Americas.

## What is simplified
- The ceiling is the same height everywhere. In truth it is lower by day than by night.
- The losses are textbook values (Ishaq and Jones 1977).
- The lightning is WGLC, every eighth day of its last four years. That network hears Africa badly, so **Africa should be brighter in the right-hand pictures** than it is.
- All flashes count as equally strong.

## How to test it
Take the raw hum of the Sierra Nevada station ([open data](README.md#open-data)) at the moments of single very strong flashes whose place is known. At 10,000 km the lowest note should be weak in the electric field and strong in the coils. The station has coils only, so look for flashes near it and far from it, and compare the three notes.

Run it again: `standing-waves.py wglc_timeseries_30m_daily.nc`. Lightning: WGLC by Kaplan and Lau, so the picture is CC BY-SA 4.0.

**Standing waves that do keep their places:** [the sea in the Gulf of Finland](../sealevel/FI/standing-wave.md).
