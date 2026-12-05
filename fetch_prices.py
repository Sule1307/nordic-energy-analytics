import argparse

from datetime import date
from dbm import error

import matplotlib.pyplot as plt
import pandas as pd
import requests


def _hourly_times(prices):
    times = pd.to_datetime(prices["time_start"], utc=True)
    if times.diff().iloc[1:].ne(pd.Timedelta(hours=1)).any():
        raise ValueError("Price rows must be exactly one hour apart")
    return times.dt.tz_convert("Europe/Oslo")


def fetch_prices(day, area):
    url = (
        "https://www.hvakosterstrommen.no/api/v1/prices/"
        f"{day:%Y}/{day:%m-%d}_{area}.json"
    )
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    prices = pd.DataFrame(response.json())
    _hourly_times(prices)
    return prices


def find_cheapest_block(prices, hours):
    if hours <= 0 or hours > len(prices):
        raise ValueError("hours must be between 1 and the number of price rows")

    times = _hourly_times(prices)
    averages = prices["NOK_per_kWh"].reset_index(drop=True).rolling(hours).mean()
    end_position = int(averages.idxmin())
    start_position = end_position - hours + 1

    return (
        times.iloc[start_position],
        times.iloc[end_position] + pd.Timedelta(hours=1),
        averages.iloc[end_position],
    )


def plot_prices(prices, day, area):
    times = _hourly_times(prices)
    positions = range(len(prices))

    plt.figure(figsize=(10, 5))
    plt.bar(positions, prices["NOK_per_kWh"])
    plt.xticks(positions, times.dt.strftime("%H"))
    plt.xlabel("Hour of day (Norwegian time)")
    plt.ylabel("Spot price (NOK/kWh)")
    plt.title(f"Spot prices in {area}, {day}")
    plt.tight_layout()
    plt.savefig(f"prices_{area}_{day}.png", dpi=150)
    plt.show()


def main():
    parser = argparse.ArgumentParser(description="Analyse spot prices")
    parser.add_argument("--date", type=date.fromisoformat, default=date.today())
    parser.add_argument("--area", default="NO1",
                        choices=["NO1", "NO2", "NO3", "NO4", "NO5"])
    parser.add_argument("--hours", type=int, default=4)
    args = parser.parse_args()

    today, area, hours = args.date, args.area, args.hours
    try:
        prices = fetch_prices(today, area)
    except requests.HTTPError as error:
        if error.response.status_code != 404:
            raise  # show other errors as before
        print(f"No prices found for {area} on {today}. "
              "They may not be published yet.")
        return

    print(prices[["time_start", "NOK_per_kWh"]].head())
    print(f"\nNumber of rows: {len(prices)}")
    print(f"Average price: {prices['NOK_per_kWh'].mean():.3f} NOK/kWh")

    plot_prices(prices, today, area)

    start, end, average = find_cheapest_block(prices, hours)
    print(f"\nCheapest {hours} hours: {start:%H:%M} to {end:%H:%M}")
    print(f"Average in this block: {average:.3f} NOK/kWh")
    saving = 1 - average / prices["NOK_per_kWh"].mean()
    print(f"Below the daily average: {saving:.0%}")


if __name__ == "__main__":
    main()