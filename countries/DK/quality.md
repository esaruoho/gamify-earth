# Denmark: how good is the data?

Checked 2026-12-28. DMI triangulated observations, May to September
2021–2025 inclusive, in the box 7.5–15.5° E, 54–58° N. The repository's
0.1° grid then retains cells whose centre falls within Natural Earth Denmark.
The sample is from the bounding box, so includes some surrounding waters and
neighbouring countries.

| Season | Box ground | Box cloud | Ground in displayed cells | Days with no box observations | Of those: observations elsewhere in DMI archive |
|---|---:|---:|---:|---:|---:|
| 2021 | 76,522 | 42,601 | 17,833 | 43 | 40 |
| 2022 | 37,098 | 26,165 | 7,789 | 35 | 35 |
| 2023 | 40,146 | 31,421 | 8,318 | 64 | 62 |
| 2024 | 45,040 | 34,899 | 9,304 | 60 | 56 |
| 2025 | 15,760 | 12,693 | 3,604 | 70 | 61 |
| **Total** | **214,566** | **147,779** | **46,848** | **272** | **254** |

- **Coverage.** All 765 requested daily files are present, 153 per season,
  and the ZIP CRCs passed on download. Eighteen daily files are empty across
  the entire DMI distribution area; 254 of the 272 zero-Denmark-box days
  still have activity elsewhere (so not generally an empty archive). There is
  no independent daily outage log; zero observations do not prove no lightning.
  Sixteen dates outside the chosen season were missing in the 2025 annual ZIP;
  do not assume a missing daily file denotes no lightning. The fetcher fails
  rather than silently substituting zero.
- **No API page cap in the grid.** Bulk daily files are parsed to EOF, checking
  IDs for accidental duplicates and UTC date consistency. Busiest box days
  in 2021, 2023 and 2025 were checked against the live observation API:
  2021-07-26 (15,612 records), 2023-06-26 (9,621) and 2025-06-01 (2,199).
  At zero-based offset count−1, each query requesting two features returned
  one feature, whose ID existed in the archive; at offset count, the API
  returned zero features on all three days. This is a boundary check,
  not an independent check of every ID, network outage or detection loss.
- **Positions.** The [English DMI documentation](https://www.dmi.dk/friedata/dokumentation/lightning-data)
  gives 0.5–2 km location accuracy and about 90% ground-lightning detection;
  the [Danish page](https://www.dmi.dk/friedata/lyndata) gives 0.5–1 km.
  Use the more conservative English range. No per-event error ellipse is
  supplied, so error_km is blank. The cell size (~6 × 11 km) is substantially
  larger than typical stated position error; individual impact spots cannot
  be identified.
- **Meaning of a count.** The API distinguishes negative and positive
  cloud-to-ground events and cloud-to-cloud events. Each feature has one
  location and may report multiple strokes; the map counts located ground
  observations (type 0 or 1), not the sum of multiplicities. No duplicate
  coordinates are manufactured. Amplitude is DMI's signed kA measurement
  as provided (no separate peak-current definition is supplied).
- **Network and time.** DMI describes six owned sensors and additional
  third-party sensors for triangulation, with the network installed in 2000.
  The API archives begin in 2002. No verified network configuration history
  for 2021–2025 was found. The 2025 seasonal count is notably lower than
  2021–2024; meteorology and detection/network/archive changes cannot be
  disentangled here. Do not infer a trend from these five seasons.
- **Map check.** The drawn 614 nonempty cells form a plausible patchy Danish
  footprint; no obvious rectangular truncation, empty stripe or single-sensor
  circle is visible. Some islands and shorelines are imperfectly represented:
  cell-centre inclusion can exclude observations just inside the country or
  include nearby sea; Bornholm has relatively few counts. The colour scale
  uses full cell area, not land-only area, and five seasonal years rather
  than complete annual records. Not a safety map.

Sources: [DMI lightning API](https://www.dmi.dk/friedata/dokumentation/lightning-data-api),
[bulk download](https://www.dmi.dk/friedata/dokumentation/download-data),
[DMI terms](https://www.dmi.dk/friedata/dokumentation/terms-of-use).
Data: Danish Meteorological Institute, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
