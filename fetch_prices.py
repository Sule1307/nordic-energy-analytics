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