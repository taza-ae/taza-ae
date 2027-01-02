# Did the Munich temperature gap narrow on the same nights?

[Main study · Taza Research](https://taza.ae/research/satellite/munich-summer-nights/) · [Night by night](paired-nights.csv) · [All monthly estimates](paired-summary.csv) · [Reproduce](paired.py)

In August, subtracting the monthly median gaps at 02:00 and 06:00 gives a narrowing of 0.35°C. Pair the readings by night first and the median change goes the other way. The signed gap widened by 0.10°C. It widened on 44 nights, narrowed on 39 and was unchanged on three.

We kept the original 226 matches from 2015–2025, grouped by afternoon date. The gap is München-Stadt minus München-Flughafen. For each night subtract the later gap from the earlier gap. Positive means the signed gap fell. Negative means it rose. This is a change in a signed difference, not a change in absolute distance between temperatures.

## Same starting observation, two endpoints

Each entry gives the median in °C with the first and third quartiles in brackets. The final column shows the gap itself. The first two change columns both start at the original 02:00 hourly label.

| Month | Nights | Change to 06:00 | Change to about one hour before sunrise | Gap at that pre-sunrise reading |
|---|---:|---:|---:|---:|
| June | 57 | +0.10 [−0.80, +0.90] | −0.30 [−1.20, +0.60] | 2.50 [0.90, 3.60] |
| July | 83 | −0.10 [−0.70, +0.90] | −0.20 [−0.90, +0.45] | 2.80 [1.15, 3.95] |
| August | 86 | −0.10 [−0.675, +0.80] | +0.05 [−0.60, +0.875] | 2.50 [0.775, 3.70] |

The median gap was 3.0°C in August and 2.0°C in June at the original 02:00 label. At the sunrise-relative endpoint both months had a median gap of 2.5°C. The August lead therefore depends on the observation time. A fixed start and a sunrise-relative end also span different lengths of time across the summer. Weather, height and surroundings differ at these sites. These data alone cannot establish heat storage as the mechanism.

## A ten-minute timing check

The original DWD hourly product uses nominal hour labels. We checked two stations at two times on all 226 mornings. All 904 temperature values at the 02:00 and 06:00 hourly labels matched the ten-minute product at 01:50 and 05:50 CEST respectively. That empirical check is specific to these data. To compare actual clock timestamps we also used DWD’s ten-minute product for both ends.

| Month | 02:00 to 06:00, ten-minute series | 02:00 to pre-sunrise, ten-minute series |
|---|---:|---:|
| June | +0.20 [−0.60, +0.80] | −0.10 [−1.30, +0.50] |
| July | −0.10 [−0.85, +1.00] | −0.20 [−0.80, +0.35] |
| August | 0.00 [−0.975, +0.70] | 0.00 [−0.875, +0.775] |

The small changes near zero are sensitive to a shift of just ten minutes. In both tables the middle half of paired changes spans zero in every month. These are empirical distributions, not confidence intervals.

## How to reproduce the comparison

1. Start from [the archived hourly data](https://github.com/taza-ae/munich-summer-nights/blob/3ba0f56813703c21e464441ae980d09b84240900/public/nights.csv). Among 1,007 complete nights, both stations had to reach at least 25°C at the 16:00 hourly label and be within 1°C. An afternoon on 31 August contributes the following morning to August.
2. Use the following morning's local date in Europe/Berlin. Calculate sunrise at München-Stadt (48.1632° N, 11.5429° E) via [Astral 3.2](https://astral.readthedocs.io/en/latest/package.html), with a level horizon and zero observer height above it. Local terrain, buildings and sky conditions are not modelled.
3. Subtract 60 minutes and select the nearest shared DWD ten-minute timestamp. The largest timing error is under five minutes. Both stations are always compared at the same instant. Read TT_10 at two metres in the [DWD historical archive](https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/air_temperature/historical/). DWD describes the [one-minute average ending at the timestamp](https://cdc.dwd.de/sdi/pid/OBS_DEU_PT10M_T2M/BESCHREIBUNG_OBS_DEU_PT10M_T2M_de.pdf). UTC timestamps convert to CEST by adding two hours here. All selected ten-minute station records have quality code 3. No interpolation enters either table.
4. Sort nightly differences, then compute inclusive quantiles by linear interpolation at zero-based position (n−1)p. The extra decimals in the quartiles arise from interpolation or averaging middle observations, not instrument precision. The summary CSV includes the IQR width, Q3 minus Q1.

Use Python 3.9 or later with an up-to-date time zone database. Run from this directory. The script verifies SHA-256 checksums for five public inputs. If the provider replaces a historical archive, use the matching originals in a local directory with the optional argument `--input PATH`.

```sh
python3 -m pip install astral==3.2
python3 paired.py --out reproduced
```

### Reading the extra columns

- `paired_02_06_c` and `paired_02_sun_c` reproduce the first table. `paired_02_06_10min_c` and `paired_02_sun_clock_c` reproduce the second. The main sunrise target is common to both stations.
- `gap_sun_c` is the gap itself. Positive `error_seconds` means the observed timestamp is later than the target. The local timestamp fields include their UTC offset.
- `paired_02_sun_linear_c` uses the same original start and estimates the precise target from its two neighbouring ten-minute gaps. This optional sensitivity check assumes a straight line between observations. `upper_weight` gives the later observation's share.
- `paired_02_sun_airport_c` retains the original start and instead anchors both stations to airport sunrise (48.3477° N, 11.8134° E). The two changes of method each leave the August median within 0.05°C of zero.
- `paired_sun_4h_c` compares a fixed four-hour interval ending at the nearest pre-sunrise observation, using the ten-minute series. `paired_sun_06_c` compares that pre-sunrise observation with the original 06:00 hourly label.

Data and analysis by [Taza Research · taza.ae](https://taza.ae/research/satellite/munich-summer-nights/) using Deutscher Wetterdienst (DWD) Climate Data Center station records 03379 and 01262. Adaptations include selection of paired nights, alignment to local sunrise and calculation of signed differences and quartiles. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Software follows the [original repository licence](https://github.com/taza-ae/munich-summer-nights/blob/3ba0f56813703c21e464441ae980d09b84240900/LICENSE).
