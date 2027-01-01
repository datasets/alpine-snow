In the Alps, places between 1,000 and 2,000 metres up had snow on the ground for 16 fewer days a winter from 2000 to 2019 than from 1971 to 1990. Snow depth and days with snow at 2,059 weather stations in Austria, Germany, Italy, Slovenia and Switzerland, winter by winter to 2019.

## What stands out

- **Nearly everywhere lost snow.** Of 442 stations with a figure for every winter from 1971 to 2019, 424 had fewer snow days in the last 20 winters than in the first 20.
- **Ski village height is where it hurts.** Between 1,000 and 2,000 metres, snow lay for 155 days a winter in 1971 to 1990 and 139 days in 2000 to 2019. It was also about a quarter thinner.
- **Up high, the day count barely moved.** Above 2,000 metres it went from 200 days to 197, out of about 212 from November to May. The snow there got about 7% thinner.
- **Zermatt lost three weeks.** The village had snow on the ground for 160 days a winter from 1971 to 1990, and 138 from 2000 to 2019. Davos went from 169 to 156.

## Data

### data/snow-by-elevation.csv

Average snow depth and days with snow for each winter from 1971 to 2019, in three height bands, using only the 442 stations with a figure, observed or estimated, for every winter.

### data/snow-by-station.csv

One row per station and winter (88,554 rows, 2,059 stations, the earliest from 1962): place, country, height, average depth in centimetres, days with at least 1 cm of snow on the ground, and the share of daily values that were estimated.

## Caveats

- **A winter is November to May,** named after the year it ends in. It counts only if all seven months have a figure.
- **Some of it is estimated, including whole winters.** The source filled gaps from nearby stations, long ones too: the Austrian records stop in 2016, so their 2017 to 2019 winters are entirely estimates. `share_gap_filled` says how much of each winter was estimated; 1 means all of it. Leaving those winters out still gives about 16 fewer days between 1,000 and 2,000 metres.
- **Few stations are really high.** Only 12 of the 442 are above 2,000 metres, and two places among them appear twice, once for each Swiss service, so treat that line as a hint.
- **The long record is mostly Swiss and Austrian.** Of the 122 stations between 1,000 and 2,000 metres, 89 are Swiss and 29 Austrian.
- **It measures the ground at the station,** often in the village. Ski slopes start higher, and many make their own snow.
- **France is missing,** because its station data may not be reused commercially. So are two Italian regions: Piedmont, whose data the source does not publish, and Friuli Venezia Giulia, whose licence (CC BY-SA) differs from the rest.

## Source and licence

Source: Michael Matiu and others, "Snow cover in the European Alps: Station observations of snow depth and depth of snowfall", version 1.3, [Zenodo](https://zenodo.org/records/5109574), from the national and regional weather services, downloaded 1 January 2027. It goes with their paper, [Observed snow depth trends in the European Alps: 1971 to 2019](https://tc.copernicus.org/articles/15/1343/2021/). We added up the monthly figures into winters.

Licence: CC BY 4.0. Please credit Matiu and others (2021). Source for the German stations: Deutscher Wetterdienst.

## Upkeep

A frozen snapshot. The source stops in 2019; we will update it if the authors publish later winters.
