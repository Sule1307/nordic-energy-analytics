import matplotlib.pyplot as plt
import pandas as pd


def main():
    prices = pd.read_csv("data/price_history_NO1.csv")
    usage = pd.read_csv("data/consumption_NO1.csv")
    usage = usage[usage["consumptionGroup"] == "household"]

    # Convert both to UTC so the clock change does not cause mismatches
    prices["time"] = pd.to_datetime(prices["time_start"], utc=True)
    usage["time"] = pd.to_datetime(usage["startTime"], utc=True)

    data = pd.merge(usage[["time", "quantityKwh"]],
                    prices[["time", "NOK_per_kWh"]],
                    on="time", validate="one_to_one")
    data["hour"] = data["time"].dt.tz_convert("Europe/Oslo").dt.hour

    simple = data["NOK_per_kWh"].mean()
    weighted = ((data["NOK_per_kWh"] * data["quantityKwh"]).sum()
                / data["quantityKwh"].sum())

    print(f"Matched hours: {len(data)}")
    print(f"Simple average price: {simple:.3f} NOK/kWh")
    print(f"Consumption-weighted price: {weighted:.3f} NOK/kWh")
    print(f"Difference: {weighted / simple - 1:.1%}")
    data["date"] = data["time"].dt.tz_convert("Europe/Oslo").dt.date
    data["cost"] = data["NOK_per_kWh"] * data["quantityKwh"]
    daily = data.groupby("date").agg(
        simple=("NOK_per_kWh", "mean"),
        cost=("cost", "sum"),
        usage=("quantityKwh", "sum"),
    )
    daily_difference = daily["cost"] / daily["usage"] / daily["simple"] - 1

    print(f"Days analysed: {len(daily)}")
    print(f"Average within-day difference: {daily_difference.mean():.1%}")
    print(f"Days with a positive difference: {(daily_difference > 0).sum()}")
    by_hour = data.groupby("hour")[["quantityKwh", "NOK_per_kWh"]].mean()
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
    top.bar(by_hour.index, by_hour["quantityKwh"] / 1000)
    top.set_title("Average household consumption by hour, NO1")
    top.set_ylabel("MWh per hour")
    bottom.bar(by_hour.index, by_hour["NOK_per_kWh"])
    bottom.set_title("Average spot price by hour, NO1")
    bottom.set_ylabel("NOK/kWh")
    bottom.set_xlabel("Hour (Norwegian time)")
    fig.tight_layout()
    fig.savefig("consumption_vs_price.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()