# Nordic Energy Analytics

A project for analysing electricity prices in Norway. It is under development.

## What it does now

- Downloads today's hourly spot prices for a price area
- Finds the cheapest 4 consecutive hours
- Compares average, minimum and maximum prices across NO1-NO5

## Planned

Electricity consumption data, cost calculations, forecasting and a web dashboard.

## How to run (Windows PowerShell)

```
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe fetch_prices.py
.\.venv\Scripts\python.exe compare_areas.py
```

## Example results

![Hourly spot prices](prices_today.png)

![Average spot price by area](prices_by_area.png)

## Data and limitations

Price data from [Hva koster strømmen](https://www.hvakosterstrommen.no).
The results are based on spot prices only. Grid fees and other charges
on an electricity bill are not included.

A project for analysing electricity prices in Norway. It is under development.

## What it does now

- Downloads today's hourly spot prices for a price area
- Finds the cheapest 4 consecutive hours
- Compares average, minimum and maximum prices across NO1-NO5

## Planned

Electricity consumption data, cost calculations, forecasting and a web dashboard.

## How to run (Windows PowerShell)

```
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe fetch_prices.py
.\.venv\Scripts\python.exe compare_areas.py
```

## Example results

![Hourly spot prices](prices_today.png)

![Average spot price by area](prices_by_area.png)

## Data and limitations

Price data from [Hva koster strømmen](https://www.hvakosterstrommen.no).
The results are based on spot prices only. Grid fees and other charges
on an electricity bill are not included.