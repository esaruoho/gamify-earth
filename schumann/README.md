# The Earth's hum: Schumann resonance

The Earth has about 50 lightning flashes every second. Each one rings the space between the ground and the ionosphere, the electric layer that starts some 60 to 100 km up. Radio waves run around the whole Earth in that space and meet themselves, so a few low notes last. W. O. Schumann predicted them in 1952; Balser and Wagner measured them clearly in 1960. One station can feel the lightning of the whole planet.

![Spectrum of one day](one-day.png)

**This is real data.** One day, 15 July 2013, from two coils in the Sierra Nevada, Spain. The first three notes stand out in both coils: about 7.9, 14.1 and 20.4 Hz. The two narrow lines at 15.0 and 16.7 Hz are not the Earth: lines that sharp are usually machines or railways.

The first note was two to three times stronger in the day than at night: strongest at 12 UTC in the north-south coil and at 16 UTC in the east-west coil. That is one day at one place, so it shows only that the hum changes, as storms move around the Earth.

**Where is it strong, and does it stand still?** [Calculated](standing-waves.md), and [on the map](https://esaruoho.github.io/gamify-earth/#SCHUMANN).

## How it is measured
- **With coils.** Tens of thousands of turns of thin wire around a long core of metal that gathers magnetic fields. Two coils, one north-south and one east-west.
- **It is tiny.** About one picotesla: some fifty million times weaker than the Earth's own magnetic field.
- **Away from everything.** Far from power lines, buried in the ground so wind and footsteps do not shake the coil, and preferably on batteries.
- **A slow recorder will do.** 100 to 250 samples a second, for a long time. Then the spectrum is averaged until the notes rise from the noise.
- **Or with a ball antenna** and a very sensitive amplifier, for the vertical electric field. Weather disturbs it more.

Source: Price 2016, *ELF Electromagnetic Waves from Lightning: The Schumann Resonances*, Atmosphere 7, 116, https://doi.org/10.3390/atmos7090116 (open access).

## Open data
| Station | What | Licence |
|---|---|---|
| Sierra Nevada, Spain | raw, 256 samples a second, March 2013 to February 2017, hourly files; [2013 and 2017](https://zenodo.org/records/6348930), [2014](https://zenodo.org/records/6348691), [2015](https://zenodo.org/records/6348773), [2016](https://zenodo.org/records/6348838) | CC BY 4.0 |
| Finland: Sodankylä observatory's chain, Kevo to Nurmijärvi | search coils, most at 250 samples a second, [able to hear the resonance](https://www.sgo.fi/Data/Pulsation/pulDescr.php) | [free for science and education](https://www.sgo.fi/Data/Pulsation/pulArchive.php); publishing results has to be agreed with the observatory. **Ask first** |

The Spanish files are 26 GB for 2013 and 2017, but single hours can be picked out of them.

## The first test: does the hum follow the world's lightning?
**Month by month: probably, but not proof.** The test passed by the rules set beforehand. It then turned out to lean heavily on one year. The [day-by-day test](#day-by-day-yes-but-weakly) after it is the stronger one.

![Hum and lightning, month by month](months.png)

The rules were [written down and published](plan.md) before any result was seen. The hum is from Spain, 183 days from March 2013 to January 2017. The lightning is the whole world's, from WGLC. January and February 2017 were left out, as the rules say, because they had too few whole days.

| Planned test, seasons and trend taken out, 46 months | Rank correlation | How often chance does as well |
|---|---|---|
| **Test 1: the hum and the lightning of the whole world** | **+0.46** | **0 of 45 slides** |
| Test 2: both coils and the lightning they should hear | +0.51 | 0 of 45 |
| Test 2: north-south coil alone | +0.49 | 0 of 45 |
| Test 2: east-west coil alone | +0.36 | 4 of 45, so not a yes |

**Then we tried to break it.** These checks were chosen afterwards ([break-it.py](break-it.py)).

| Check | Rank correlation | How often chance does as well |
|---|---|---|
| Made-up series with the same slow swings | | 1 % |
| Without 2013, 2014 or 2015 | +0.37 to +0.56 | 0 % |
| **Without 2016** | **-0.09** | **73 %** |
| **Each year's own average taken out** | **+0.14** | **18 %** |
| The second note, 14 Hz | +0.20 | 18 % |
| Half of the days at a time | +0.20 and +0.35 | 20 % and 2 % |

So most of the match is slow: both were high in 2015 and fell in 2016. Something else that changes that slowly could do the same, such as the Sun, which moves the ceiling the hum rings under, or a lightning network that slowly changes. Four days a month is also a rough sample.

## Day by day: yes, but weakly
**On days with more lightning in the world than usual for that month, the hum was a little louder. It held twice, on separate days.** Here slow changes cannot help, because each day is compared only with other days of the same month.

Both plans were published first: [the first test](plan-daily.md), and [the confirmation](plan-confirm.md) on 135 days that nobody had looked at.

| | First days (181) | New days (133) | All together (317) |
|---|---|---|---|
| **Test 1: both coils and the lightning of the whole world** | **+0.16, chance 3.8 %** | **+0.18, chance 4.0 %** | **+0.13, chance 1.8 %** |
| North-south coil and the lightning it should hear | +0.23, 0.5 % | +0.18, 4.1 % | +0.19, 0.1 % |
| East-west coil and the lightning it should hear | +0.20, 0.9 % | +0.15, 8.5 % | +0.17, 0.2 % |
| *Should fail:* lightning of the same date a year later | +0.04, 30 % | +0.08, 21 % | +0.04, 20 % |
| *Should fail:* lightning of the same date a year earlier | +0.08, 14 % | +0.05, 36 % | 0.00, 41 % |

"Chance" is how often shuffled days do at least as well.

- **Test 1 passed both times,** each time just under the 5 % line. The checks that should fail did fail.
- **The single coils did not pass on the new days.** They needed under 2.5 % there and got 4.1 % and 8.5 %. They point the same way as before, but that part is not confirmed.
- **It is weak.** The lightning explains only a few hundredths of the hum's change from day to day. The rest may be the ionosphere, nearby storms and noise at the station, and lightning that the network misses.

### Run it again
`lists.py` and `sample.py` pick the 2.4 GB sample out of the four zips on Zenodo, `hum.py` measures it into [hum.csv](hum.csv), `lightning.py` makes [lightning.csv](lightning.csv) from [WGLC](https://zenodo.org/records/20277101), and `test.py` tests. `test.py ... y1` and `n1` check the test itself with made-up hums. Day by day: `lightning-daily.py`, then `test-daily.py` with `hum.csv` and `lightning-daily.csv`, and for the new days `hum-new.csv` and `lightning-daily-new.csv`.

Heckman, Williams and Boldi asked how to read the world's lightning from the hum in 1998.

Licences: `hum.csv` and `hum-new.csv` come from the Sierra Nevada data, CC BY 4.0. The `lightning` files and `months.png` use WGLC by Kaplan and Lau, so they are CC BY-SA 4.0.
