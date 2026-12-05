import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def main():
    usage = pd.read_csv("data/consumption_NO1.csv")
    usage = usage[usage["consumptionGroup"] == "household"].copy()
    weather = pd.read_csv("data/weather_Blindern.csv")

    usage["time"] = pd.to_datetime(usage["startTime"], utc=True)
    weather["time"] = pd.to_datetime(weather["time"], utc=True)
    data = pd.merge(usage[["time", "quantityKwh"]],
                    weather[["time", "temperature"]],
                    on="time", validate="one_to_one")

    data["date"] = data["time"].dt.tz_convert("Europe/Oslo").dt.date
    daily = data.groupby("date").agg(
        usage_gwh=("quantityKwh", "sum"),
        temperature=("temperature", "mean"),
    )
    daily["usage_gwh"] /= 1e6  # kWh to GWh

    slope, intercept = np.polyfit(daily["temperature"], daily["usage_gwh"], 1)
    r = daily["temperature"].corr(daily["usage_gwh"])

    print(f"Days analysed: {len(daily)}")
    print(f"Correlation: {r:.3f}")
    print(f"R squared: {r**2:.3f}")
    print(f"Change per 1 degree colder: {-slope:.2f} GWh per day")

    weekend = pd.to_datetime(daily.index).day_of_week >= 5
    plt.figure(figsize=(9, 6))
    plt.scatter(daily.loc[~weekend, "temperature"],
                daily.loc[~weekend, "usage_gwh"], label="Weekday")
    plt.scatter(daily.loc[weekend, "temperature"],
                daily.loc[weekend, "usage_gwh"], label="Weekend")
    x = np.array([daily["temperature"].min(), daily["temperature"].max()])
    plt.plot(x, slope * x + intercept, color="black", label="Linear fit")
    plt.xlabel("Daily average temperature at Blindern (°C)")
    plt.ylabel("Household consumption in NO1 (GWh per day)")
    plt.title("Household consumption vs temperature")
    plt.legend()
    plt.tight_layout()
    plt.savefig("consumption_vs_temperature.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()