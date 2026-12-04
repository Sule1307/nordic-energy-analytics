from datetime import date

import pandas as pd
import requests

AREA = "NO1"  # Eastern Norway, including Oslo

today = date.today()
url = (
    "https://www.hvakosterstrommen.no/api/v1/prices/"
    f"{today:%Y}/{today:%m-%d}_{AREA}.json"
)

response = requests.get(url, timeout=10)
response.raise_for_status()  # stop with a clear error if the request fails

prices = pd.DataFrame(response.json())

print(prices[["time_start", "NOK_per_kWh"]].head())
print(f"\nNumber of rows: {len(prices)}")
print(f"Average price: {prices['NOK_per_kWh'].mean():.3f} NOK/kWh")


# Plot the prices through the day
import matplotlib.pyplot as plt

times = pd.to_datetime(prices["time_start"], utc=True).dt.tz_convert("Europe/Oslo")
positions = range(len(prices))

plt.figure(figsize=(10, 5))
plt.bar(positions, prices["NOK_per_kWh"])
plt.xticks(positions, times.dt.strftime("%H"))
plt.xlabel("Hour of day (Norwegian time)")
plt.ylabel("Spot price (NOK/kWh)")
plt.title(f"Spot prices in {AREA}, {today}")
plt.tight_layout()
plt.savefig("prices_today.png", dpi=150)
plt.show()


# Find the cheapest block of consecutive hours
HOURS = 4

block_average = prices["NOK_per_kWh"].rolling(HOURS).mean()
end = block_average.idxmin()  # last row of the cheapest block
start = end - HOURS + 1

print(f"\nCheapest {HOURS} hours: {times[start]:%H:%M} to "
      f"{times[end] + pd.Timedelta(hours=1):%H:%M}")
print(f"Average in this block: {block_average[end]:.3f} NOK/kWh")
saving = 1 - block_average[end] / prices["NOK_per_kWh"].mean()
print(f"Below the daily average: {saving:.0%}")