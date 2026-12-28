# Denmark: do very tall masts stand out?

Checked 2026-12-28. Exploratory positive control, using five May–September
seasons (2021–2025). **214,566** DMI ground observations in the Denmark
bounding box (including nearby sea and land). Counts are located features, not
the sum of their stroke multiplicities.

**Targets.** Before calculating hits, selected every listed guyed transmitter
mast at least 300 m tall in Denmark proper in the
[public list of tallest structures in Denmark](https://en.wikipedia.org/wiki/List_of_tallest_structures_in_Denmark)
(accessed 2026-12-28); 12 sites, all listed as built before 2021. Coordinates
and heights are factual extracts saved in `masts.csv`; the list is by Wikipedia
contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
and the ancillary mast file is offered under that licence, separately from DMI
data and MIT code. The list is not a verified inventory; secondary sources
disagree on some heights, but all selected sites exceed 300 m. No sites were
removed on the basis of their lightning counts.

**Method.** Count locations within 1 km (primary) and 2 km (sensitivity) of
each mast. DMI's stated location accuracy is 0.5–2 km. In 1,000 seeded
simulations, translate all observations on each UTC day by the same random
2-D vector of length 3–8 km (uniform area in annulus), keeping storm clusters
together. Count again. Intervals are percentiles of 3,000 resamples of UTC
days with ground observations, paired with their simulated expected counts.
The bounding box extends beyond each mast by more than the maximum shift
plus hit radius; no national-border clipping is applied to the test.

| Radius | Observed locations | Mean shifted locations | Times chance | 95% day-bootstrap interval | Monte Carlo upper-tail p |
|---|---:|---:|---:|---:|---:|
| 1 km | 58 | 38.934 | 1.49 | 1.11–1.94 | 0.014 |
| 2 km | 205 | 155.482 | 1.32 | 1.09–1.60 | 0.009 |

**Interpretation.** A modest enrichment is visible at both radii. This is
consistent with tall structures affecting nearby lightning occurrence, but
does not prove an individual strike hit a mast or establish causality. Local
terrain, coast/land contrasts, nearby turbines, variable detection,
and non-independent storm days may confound the result. The experiment is
not pre-registered, does not correct for the two radii, and only covers the
listed very tall masts. No claim at 100–300 m is defensible from this accuracy.
We have not tested faults, rivers or conductivity.

**Reproduce** from the same five seasonal files:
```
python3 countries/DK/test_masts.py /path/to/strokes2021.csv /path/to/strokes2022.csv /path/to/strokes2023.csv /path/to/strokes2024.csv /path/to/strokes2025.csv
```

Data: Danish Meteorological Institute, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/);
observations transformed into counts. See source.json and quality.md.
