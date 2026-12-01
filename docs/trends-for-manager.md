# Sales trends for the operations manager

*Team HASH · Week 4 deliverable · one finding per person*

## Hanif: rolls follow the summer, confectionery peaks in February

![Rolls peak in summer, Confectionery only in February, Bread stays within ±19 %](trends-hanif-months.png)

A summer day sells about 43 % more rolls than an average day, a January day 25 % fewer; bread changes much less (±19 %), and confectionery is highest on a few Sundays in February.

**For production planning:** plan rolls by season (July–August high, November–March low) and keep bread close to the same level all year.

*Notebook: `1_DatasetCharacteristics/hanif-time-series.ipynb`*

## Huie: croissants swing strongly with the seasons, cakes hardly

![Croissants swing strongly with the seasons (Aug +72 %, Feb −35 %), Cakes much less](trends-huie-croissants-cakes.png)

An August day sells about 72 % more croissants than an average day, a February day 35 % fewer; cakes stay within about ±10 % in most months.

**For production planning:** croissant quantities need a clear summer increase, while cakes can stay close to the yearly average except on New Year's Eve.

*Notebook: `1_DatasetCharacteristics/Huie-time-series.ipynb`*

## Saikiran: more sales during school holidays

![Rolls and croissants sell over 25 % more in school holidays](trends-saikiran-school-holidays.png)

Compared with normal days in the same month and on the same weekday, croissants sell about 28 % and rolls about 27 % more during school holidays.

**For production planning:** on school holiday days plan more rolls and croissants than on a normal day in the same month.

*Notebook: `1_DatasetCharacteristics/saikiran-school-holidays.ipynb`*

## Afifa

*To be added by Afifa.*

## Team summary

**Where we agree:** the season matters, and it pulls in the same direction for rolls and croissants (high in summer, low in winter). Saikiran's school holiday effect points the same way: summer and holidays bring more breakfast customers. All year-round groups also fell in 2015/16 (bread −10 %, rolls −13 %, croissants −16 %, cakes −10 %), so something affected the whole branch that year.

**Where we differ:** not every group follows the summer. Bread changes much less, cakes hardly at all, and confectionery has its own pattern (a February peak, lower in summer). The school holiday and summer effects overlap, because the long summer holiday falls in July and August; the model will show how much school holidays add on top of the month.

**What we cannot say yet:** why sales fell in 2015/16, and what causes the February confectionery peak. Both are questions for you.
