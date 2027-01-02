# Where are the Earth's standing waves, and do they stand still?

**We can calculate where they are. Each one stands still around its own lightning flash, but it lasts only a fraction of a second. The sum of them all moves with the world's storms.**

This is a calculation, not a measurement. **[Try it on the map](https://esaruoho.github.io/gamify-earth/#SCHUMANN)**: tap anywhere to let lightning strike there. The map uses other lightning than the picture below (FLASHMAP, 2019 to 2025, table made by [map-tables.py](map-tables.py)), so its Africa is brighter, though still too dim.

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

## Tested: not settled
**We tried to see the quiet rings in real recordings and could not hear the single flashes at all.** So this says nothing for or against the rings.

- The [rules were published first](plan-rings.md). By luck Florida is 7,100 km from the Spanish station, just where the third note should vanish in the magnetic field, and Finland 3,470 km, where it should be loudest. The model says 0.44 against 2.16 (third note against first).
- We had 2,359 seconds with a strong flash in Florida and 1,402 in Finland. Test 0 asks whether the flash is heard in the first note. It is not: chance does as well in 80 % and 22 % of tries. Without that, the other tests mean nothing. Numbers: [rings.json](rings.json), script: [rings.py](rings.py).
- **Looked at afterwards:** a measure that single spikes cannot disturb, and a station clock up to 90 seconds wrong. Nothing stood out there either.
- **Possible reasons:** the station's clock may drift, the flash times are known only to one second, or the other 50 flashes a second drown the one we look for.
- **What would settle it:** a station with a satellite clock, and flash times to a thousandth of a second. Then hundreds of flashes can be laid on top of each other.

## What is already proven
The hum has notes at all: about 7.9, 14.1 and 20.4 Hz, [in our own spectrum](README.md), in both coils. A wave that runs past once has no favourite notes. They appear when waves go around the Earth and meet themselves. What is missing here is the next step: to see where on the map each note is quiet.

Run it again: `standing-waves.py wglc_timeseries_30m_daily.nc`. Lightning: WGLC by Kaplan and Lau, so the picture is CC BY-SA 4.0.

**Standing waves that do keep their places:** [the sea in the Gulf of Finland](../sealevel/FI/standing-wave.md).
