import pandas as pd

from fetch_prices import find_cheapest_block


def test_find_cheapest_block():
    prices = pd.DataFrame({
        "time_start": [f"2026-12-04T{h:02d}:00:00+01:00" for h in range(5)],
        "NOK_per_kWh": [5.0, 4.0, 1.0, 2.0, 6.0],
    })

    start, end, average = find_cheapest_block(prices, 2)

    assert start.hour == 2
    assert end.hour == 4
    assert average == 1.5