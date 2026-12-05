# Climate and cocoa production in Cameroon

Does the weather explain how much cocoa Cameroon produces each year? I joined
two independent public datasets — NASA satellite climate data and FAO cocoa
production figures — to find out, and the answer turned out to be more
interesting than I expected.

*I'm from Cameroon, and cocoa is one of the country's main export crops, so I
wanted to see for myself whether the "bad weather = bad harvest" story you
often hear actually shows up in the data. (Replace this line with your own
words before you share the project.)*

---

## The question

Everyone assumes rainfall and temperature drive cocoa harvests. I wanted to
test that against real data for Cameroon, at the national level, year by year.

## The data (two independent sources)

| Source | What it gives | Coverage |
|---|---|---|
| **NASA POWER** (satellite) | monthly temperature + rainfall | 5 points in the cocoa regions, 2005–2023 |
| **Our World in Data / FAO** | annual cocoa production (tonnes) | Cameroon, 1961–2024 |

For the climate I picked **5 points** across the main cocoa-growing regions
(Centre, Sud, Sud-Ouest, Littoral) and averaged them — this is an
**approximation** of "the weather in the cocoa zone", not a measurement of
every farm. That is an honest limitation, not a hidden one.

## What I did

1. **`01_fetch_data.py`** — call the NASA POWER API for the 5 points, convert
   rainfall from mm/day to mm/month, and download the FAO cocoa series.
2. **`02_analyze.py`** — turn monthly climate into one annual figure per region,
   average across regions, **join** it to production on the year, then measure
   the link with Pearson correlation.
3. **`03_charts.py`** — three charts for the dashboard.

## What I found

| Relationship | Correlation | Reading |
|---|---|---|
| Rainfall vs production (same year) | **0.07** | basically no link |
| Temperature vs production (same year) | **0.49** | moderate — but see below |
| Rainfall of year *t* → harvest *t+1* | −0.04 | no link |
| Temperature of year *t* → harvest *t+1* | 0.46 | same trend effect |

And the dry years tell the same story:

> The **5 driest years** (2008, 2009, 2014, 2019, 2023) averaged **267,037 t**
> of cocoa. All other years averaged **268,556 t**. That is **no real
> difference** — dry years did not produce less cocoa.

### The important part: correlation is not causation

The temperature correlation (0.49) looks meaningful, but it is a trap. Over
2005–2023 **both** temperature **and** production trended upward — temperature
because of warming, production because Cameroon expanded its cocoa area. Two
things rising over the same years will correlate even when one does not cause
the other. Chart 3 shows this clearly: year to year the two lines do **not**
move together; only their long-term drift lines up.

**Conclusion:** at the national, yearly level, weather does **not** explain
Cameroon's cocoa output. The real drivers are longer-term and non-climatic —
planted area, farm-gate prices, and disease (swollen shoot, black pod). This
matches what I know from home, where cocoa income depends heavily on world
prices.

## Dashboard

| | |
|---|---|
| ![Production 1961–2024](dashboard/01_cocoa_production.png) | ![Rain vs production](dashboard/02_rain_vs_production.png) |
| ![Temperature vs production](dashboard/03_temp_vs_production.png) | |

## Two versions

- **Python** (`python/`) — the full pipeline, runnable end to end.
- **BigQuery** (`bigquery/`) — the same join and the correlation done in SQL
  with `CORR()`, to show the cloud-data-warehouse way of doing it.

## How to run (Python)

```bash
pip install requests pandas numpy matplotlib
python python/01_fetch_data.py     # downloads into data/
python python/02_analyze.py        # prints the findings, writes the joined table
python python/03_charts.py         # writes the 3 charts into dashboard/
```

## How to run (BigQuery)

```bash
# climate must be fetched first (BigQuery can't call the NASA API itself)
python python/01_fetch_data.py
bash bigquery/00_load.sh
# then run 01_annual_climate.sql, 02_join_and_correlate.sql, 03_dry_years.sql
```

## Limitations (on purpose)

- 5 points approximate the cocoa zone; they are not farm-level weather.
- National yearly production hides regional and seasonal detail.
- **A correlation is not a cause.** Production also depends on prices, disease
  and planted area, which this dataset does not contain — so this project can
  only say weather does *not* appear to drive output, not prove what does.

## Data sources

- NASA POWER — https://power.larc.nasa.gov/ (temperature `T2M`, rainfall `PRECTOTCORR`)
- Our World in Data / FAO — https://ourworldindata.org/grapher/cocoa-bean-production
