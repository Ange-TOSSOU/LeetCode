import pytest

from src.contains_duplicate import ContainsDuplicate

data = [
    ([1, 2, 3, 1], True),
    ([1, 2, 3, 4], False),
    ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ([6], False),
    ([3, 2, 1, 1], True),
    ([2, 1, 1, 3], True),
    ([2, 1, -1, 3], False),
    ([-3, 1, -3, 3], True),
    ([1, 1, 1, 1], True),
]


@pytest.mark.parametrize(("nums", "expected_result"), data)
def test_contains_duplicate(nums: list[int], expected_result: bool) -> None:
    assert ContainsDuplicate().contains_duplicate(nums) == expected_result
