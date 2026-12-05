from pathlib import Path

import pandas as pd
import requests

from frost_auth import read_client_id

STATION = "SN18700"  # Oslo, Blindern


def main():
    # Cover exactly the same period as the consumption data
    usage = pd.read_csv("data/consumption_NO1.csv")
    start = pd.to_datetime(usage["startTime"], utc=True).min()
    end = pd.to_datetime(usage["endTime"], utc=True).max()

    params = {
        "sources": STATION,
        "elements": "air_temperature",
        "referencetime": f"{start:%Y-%m-%dT%H:%M:%SZ}/{end:%Y-%m-%dT%H:%M:%SZ}",
        "timeresolutions": "PT1H",
        "levels": "2",
    }
    response = requests.get(
        "https://frost.met.no/observations/v0.jsonld",
        params=params,
        auth=(read_client_id(), ""),
        timeout=60,
    )
    response.raise_for_status()

    rows = [
        {"time": item["referenceTime"],
         "temperature": item["observations"][0]["value"]}
        for item in response.json()["data"]
    ]
    weather = pd.DataFrame(rows)
    Path("data").mkdir(exist_ok=True)
    weather.to_csv("data/weather_Blindern.csv", index=False)

    expected = int((end - start) / pd.Timedelta(hours=1))
    print(f"Saved {len(weather)} of {expected} hours")
    print(weather["temperature"].describe().round(1))


if __name__ == "__main__":
    main()