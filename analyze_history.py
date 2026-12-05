import matplotlib.pyplot as plt
import pandas as pd


def main():
    data = pd.read_csv("data/price_history_NO1.csv")
    times = pd.to_datetime(data["time_start"], utc=True)
    times = times.dt.tz_convert("Europe/Oslo")
    price = pd.Series(data["NOK_per_kWh"].to_numpy(),
                      index=pd.DatetimeIndex(times))

    by_hour = price.groupby(price.index.hour).mean()
    daily = price.resample("D").mean()
    weekend = price.index.day_of_week >= 5

    print(f"Period: {price.index.min():%Y-%m-%d} to "
          f"{price.index.max():%Y-%m-%d}")
    print(f"Average price: {price.mean():.3f} NOK/kWh")
    print(f"Weekdays: {price[~weekend].mean():.3f}")
    print(f"Weekends: {price[weekend].mean():.3f}")
    print(f"Cheapest hour on average: {by_hour.idxmin():02d}:00")
    print(f"Most expensive hour on average: {by_hour.idxmax():02d}:00")

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 8))
    top.plot(daily.index, daily.values)
    top.set_title("Daily average spot price, NO1")
    top.set_ylabel("NOK/kWh")
    bottom.bar(by_hour.index, by_hour.values)
    bottom.set_title("Average price by hour of day")
    bottom.set_xlabel("Hour (Norwegian time)")
    bottom.set_ylabel("NOK/kWh")
    fig.tight_layout()
    fig.savefig("price_patterns.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()