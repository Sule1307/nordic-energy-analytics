import time
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests

from fetch_prices import fetch_prices

AREA = "NO1"
DAYS = 90


def main():
    first_day = date.today() - timedelta(days=DAYS)
    frames = []

    for i in range(DAYS):
        day = first_day + timedelta(days=i)
        try:
            frames.append(fetch_prices(day, AREA))
        except (requests.RequestException, ValueError) as error:
            print(f"Skipped {day}: {error}")
        time.sleep(0.2)  # be gentle with the free API

    history = pd.concat(frames, ignore_index=True)
    Path("data").mkdir(exist_ok=True)
    path = Path("data") / f"price_history_{AREA}.csv"
    history.to_csv(path, index=False)
    print(f"Saved {len(history)} rows from {len(frames)} days to {path}")


if __name__ == "__main__":
    main()