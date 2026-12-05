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

## Data and limitations

Price data from [Hva koster strømmen](https://www.hvakosterstrommen.no).
The results are based on spot prices only. Grid fees and other charges
on an electricity bill are not included.
