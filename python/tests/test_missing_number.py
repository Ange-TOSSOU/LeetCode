import pytest

from src.missing_number import MissingNumber

data = [
    ([3, 0, 1], 2),
    ([0, 1], 2),
    ([1], 0),
    ([0], 1),
    ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
]


@pytest.mark.parametrize(("nums", "expected_result"), data)
def test_get_missing_number(nums: list[int], expected_result: int) -> None:
    assert MissingNumber().get_missing_number(nums) == expected_result
