from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests

AREA = "NO1"
DAYS = 90


def fetch_consumption(start, end, area):
    url = f"https://api.elhub.no/energy-data/v0/price-areas/{area}"
    params = {
        "dataset": "CONSUMPTION_PER_GROUP_MBA_HOUR",
        "startDate": start.isoformat(),
        "endDate": end.isoformat(),
    }
    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()
    attributes = response.json()["data"][0]["attributes"]
    return pd.DataFrame(attributes["consumptionPerGroupMbaHour"])


def main():
    today = date.today()
    first_day = today - timedelta(days=DAYS)
    frames = []

    start = first_day
    while start < today:
        end = min(start + timedelta(days=28), today)
        frames.append(fetch_consumption(start, end, AREA))
        start = end

    data = pd.concat(frames, ignore_index=True)
    data = data.drop_duplicates(["startTime", "consumptionGroup"])
    day = data["startTime"].str[:10]
    data = data[(day >= first_day.isoformat()) & (day < today.isoformat())]

    Path("data").mkdir(exist_ok=True)
    path = Path("data") / f"consumption_{AREA}.csv"
    data.to_csv(path, index=False)

    days = data["startTime"].str[:10]
    print(f"Saved {len(data)} rows to {path}")
    print(f"Days: {days.nunique()}, from {days.min()} to {days.max()}")
    print("Groups:", sorted(data["consumptionGroup"].unique()))


if __name__ == "__main__":
    main()