# Data fact sheet for the operations manager

*Team HASH · Week 3 deliverable · one page*

## What data we use

| Source | What it contains | Period |
|---|---|---|
| Sales of the branch | Turnover per day for six product groups: bread, rolls, croissants, confectionery, cakes, seasonal bread | 1 Jul 2013 – 31 Jul 2018 (1,819 days with sales) |
| Weather in Kiel | Daily temperature, cloud cover, wind, weather code (rain, snow, …) | whole period |
| Kiel Week | The 9 days of Kiel Week each year | 2013 – 2019 |
| Public holidays | Schleswig-Holstein public holidays (from a standard calendar) | whole period |

The sales data contains **turnover, not pieces**: there are no prices and no counts of rolls or loaves. Our forecast is therefore in turnover; the conversion into pieces stays with you.

## Gaps in the data

- **Closed days:** on 38 days there are no sales at all (25/26 Dec, 1 Jan, Good Friday, 1 May and similar). We treat them as "shop closed", not as zero demand.
- **Confectionery** has no sales on 91 days (the 38 closed days and 53 more), **seasonal bread** is only sold from late October to early January (292 days in five seasons).
- **Weather:** 3 sales days have no weather record at all, cloud cover is missing on 12 days, and the weather code is missing on 459 days. A missing code most likely means "no notable weather", so we count it as "no rain".
- **What the data cannot show:** goods that sold out or were thrown away. We only see what was sold, not what was baked.

## First answers to our three questions

1. **Does the weekday matter? Yes, strongly.** Monday to Friday are almost the same, the weekend is very different: on Sundays rolls sell +48 % and confectionery +69 %, but bread −40 % compared with a normal weekday.
2. **Do Kiel Week and holidays matter? Yes, for some products.** During Kiel Week rolls sell about +21 % and croissants +26 %. On 31 December cakes sell about 7 times a normal day, in every year. The shop is closed on 25/26 December and 1 January.
3. **Does the weather matter? Only a little.** A day 10 °C warmer means about +6 % rolls and −7 % cakes; bread does not react. Rain lowers rolls by only about 1–2 %, and not clearly.

*How sure we are:* the weekday effects are seen in almost every week of five years. Kiel Week and holiday effects rest on only five occurrences each, so treat the exact numbers as rough. Details: `FINDINGS.md`.
