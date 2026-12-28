# Slope anomalies

Checked on 28 December 2026 against edition 2026-12-27. The atlas data were not changed. Reproduce with `python tools/check_slope.py`; every segment is listed in [SLOPE_ANOMALIES.csv](SLOPE_ANOMALIES.csv).

## Cause of the extreme values

Slope is the height difference between the two endpoints divided by the segment length. The stored slopes agree with the stored heights and lengths, so the error lies in the heights.

In three 1 km tiles **every** endpoint has the height 0, although the lowest other height in the network is 207.01 m. These tiles are also absent from the [inventory of the supplied DGM1 tiles](../source_metadata/lgl/DGM1_file_inventory.csv). Missing terrain was therefore stored as height 0 instead of "no data".

| DGM1 tile | Endpoints | Of these with height 0 |
|---|---:|---:|
| 504_5397 | 56 | 56 |
| 521_5401 | 10 | 10 |
| 521_5404 | 37 | 37 |

| Finding | Segments | Length | Effect |
|---|---:|---:|---|
| `terrain_missing_one_end` | 31 | 6.22 km | slope between 141 % and 4,095 %, class `very_steep` |
| `terrain_missing_both_ends` | 36 | 3.33 km | slope 0 %, class `flat`, although the slope is unknown |
| `over_60_percent` | 107 | 0.57 km | heights present, slope between 60 % and 477 % |

The 67 segments with missing terrain make up 0.2 % of the stored line length (4,831.8 km).

The 107 remaining segments are short: 98 are below 10 m, the longest is 26 m. Of these, 28 are stairs and 17 are marked as bridge or tunnel. On such lengths a small shift beside a wall, an embankment or a bridge changes the height by several metres. This explains the pattern but was not checked segment by segment.

## Effect on the district results

Calculated on the district network (4,305.4 km) by treating the 67 segments as unknown and leaving them out of both lengths:

| District | Share above 6 %, published | Without the 67 segments | Rank, published | Rank, without |
|---|---:|---:|---:|---:|
| Obertürkheim | 35.6 % | 34.5 % | 2 | 3 |
| Süd | 35.0 % | 35.0 % | 3 | 2 |
| Untertürkheim | 21.7 % | 21.1 % | 8 | 8 |
| Vaihingen | 10.4 % | 9.7 % | 16 | 18 |
| Zuffenhausen | 10.2 % | 10.2 % | 17 | 16 |
| Mitte | 9.8 % | 9.8 % | 18 | 17 |

The length above 6 % falls from 678.5 km to 672.7 km. The published slides, workbook and overall ranking still contain the original values.

## Correction in a later edition

1. Obtain the three missing DGM1 tiles from [LGL Open GeoData](https://www.lgl-bw.de/Produkte/Open-Data/) and derive the heights of the 103 endpoints again.
2. Store missing terrain as empty, never as 0.
3. Recalculate slope, slope class, district lengths and ranking.

Until then, exclude segments with `elev_start = 0` or `elev_end = 0` from slope analyses.
