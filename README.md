# Nordic energy analytics

A project for analysing electricity prices in Norway. It is under development.

## What it does now

- Downloads today's hourly spot prices for a price area
- Finds the cheapest 4 consecutive hours
- Compares average, minimum and maximum prices across NO1-NO5
- Downloads 90 days of price history and analyses daily and weekly patterns
- Runs an automated test with GitHub Actions

## Planned

Electricity consumption data, cost calculations, forecasting and a web dashboard.

## How to run (Windows PowerShell)

```
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe fetch_prices.py
.\.venv\Scripts\python.exe compare_areas.py
.\.venv\Scripts\python.exe download_history.py
.\.venv\Scripts\python.exe analyze_history.py
```

## Example results

![Hourly spot prices](prices_today.png)

![Average spot price by area](prices_by_area.png)

## Findings: NO1, 6 September to 4 December 2026

- Average spot price: 1.679 NOK/kWh
- Weekends (1.380 NOK/kWh) were about 23% cheaper than weekdays (1.794)
- On average, 04:00 was the cheapest hour and 18:00 the most expensive
- Prices peaked in the morning and early evening

These results describe this 90-day period only and may differ in other
seasons or price areas.

![Price patterns](price_patterns.png)

## Findings: household consumption and prices, NO1

Based on 89 days, 6 September to 3 December 2026:

- Weighted by household consumption, the average spot price was 7.1%
  higher than the simple average (1.772 vs. 1.655 NOK/kWh)
- Within each day, the difference averaged only 1.0%, but was positive
  on 79 of 89 days
- Most of the overall difference therefore comes from higher consumption
  on more expensive days, not from the time of use within a day

This does not show how households respond to prices. Season and weather
may affect both consumption and prices.

![Consumption and price by hour](consumption_vs_price.png)

## Findings: household consumption and temperature, NO1

Based on 89 days, 6 September to 3 December 2026:

- Daily household consumption was strongly linked to temperature at
  Blindern (correlation -0.967, R squared 0.935)
- Consumption rose by about 2.29 GWh per day for each degree colder

One weather station represents a large area, and the relationship may
differ in other seasons.

![Consumption vs temperature](consumption_vs_temperature.png)
## Data and limitations

Price data from [Hva koster strømmen](https://www.hvakosterstrommen.no).
Consumption data from Elhub and weather data from MET Norway (Frost).
The results are based on spot prices only. Grid fees and other charges
on an electricity bill are not included.
