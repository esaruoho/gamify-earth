# Plan: are there really quiet rings? Written before looking at any result

2 January 2027. We know how many flashes fall inside the recordings, and what the [model](model.py) says. We have not looked at the recordings at the moments of the flashes.

**Question.** If a flash makes standing waves, each note is strong at some distances and quiet at others. For the magnetic field the third note, near 20 Hz, should almost vanish about 7,050 km from the flash, and be at its loudest near 3,450 km. By luck we have both, heard by the same station in the Sierra Nevada, Spain:

| Flashes | Distance | Third note / first note, model | Second / first, model |
|---|---|---|---|
| Florida, from the network of Kennedy Space Center, 100 kA or more | about 7,100 km | 0.44 | 0.95 |
| Finland, from the Finnish Meteorological Institute, 50 kA or more | about 3,470 km | 2.16 | 1.77 |

If the waves only ran past once and died, there would be no ring, and the third note would fade with distance only a little.

**Recordings.** Every half hour we already hold (March 2013 to February 2017, both coils). Nothing is added or left out afterwards.

**Measure.**
1. Strokes in the same second count once. Times are known to one second.
2. The two coils are turned by calculation into the one direction that the field of a wave from the flash moves, across its path. The coils are taken to be equally sensitive.
3. Two seconds from the start of that second, Hann window, power spectrum. Subtracted: the mean of ten such windows 6 to 15 s before and after. Any window, flash or not, whose power between 5 and 45 Hz is more than ten times the 99th percentile of that half hour is left out, as a local disturbance.
4. Excess power in three bands: 6.5-9.5, 12.5-15.5 and 18.5-22 Hz.

**Test 0, needed first.** Is the flash heard at all? Excess in the first band, against the same seconds moved by a random 20 to 300 s within the half hour, 1,000 times. Each group has to pass at 1 %.

**Test 1, the main one.** Third/first is smaller for Florida than for Finland. Chance: half hours drawn again at random, 10,000 times. Passes if Florida is not smaller in under 5 % of the draws.

**Test 2.** The same for second/first. Passes under 1 %.

**Test 3, a check on the coils.** Test 1 with each coil alone, since one coil has the same sensitivity for both groups. Passes if both point the same way and at least one is under 1 %.

**What it would not show.** That a place on the ground has a lasting standing wave. The rings belong to the flash. Tesla's waves through the ground are another question.
