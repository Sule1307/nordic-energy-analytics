from datetime import date

import matplotlib.pyplot as plt
import pandas as pd

from fetch_prices import fetch_prices

AREAS = ["NO1", "NO2", "NO3", "NO4", "NO5"]


def main():
    today = date.today()
    rows = []

    for area in AREAS:
        prices = fetch_prices(today, area)["NOK_per_kWh"]
        rows.append(
            {
                "area": area,
                "average": prices.mean(),
                "min": prices.min(),
                "max": prices.max(),
            }
        )

    summary = pd.DataFrame(rows).set_index("area")
    print(summary.round(3))

    summary["average"].plot.bar(figsize=(8, 5), rot=0)
    plt.xlabel("Price area")
    plt.ylabel("Average spot price (NOK/kWh)")
    plt.title(f"Average spot price by area, {today}")
    plt.tight_layout()
    plt.savefig("prices_by_area.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()