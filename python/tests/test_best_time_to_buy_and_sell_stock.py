import pytest

from src.best_time_to_buy_and_sell_stock import BestTimeToBuyAndSellStockTest

data = [
    ([7, 1, 5, 3, 6, 4], 5),
    ([7, 6, 4, 3, 1], 0),
    ([7, 7, 7, 7, 7], 0),
    ([7, 8, 9, 14, 1], 7),
    ([7, 8, 1, 3, 2], 2),
    ([7, 8, 1, 2, 2], 1),
    ([7], 0),
]


@pytest.mark.parametrize(("prices", "expected_result"), data)
def test_get_maximum_profit(prices: list[int], expected_result: int) -> None:
    assert BestTimeToBuyAndSellStockTest().get_maximum_profit(prices) == expected_result
