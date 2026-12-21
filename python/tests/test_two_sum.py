import pytest

from src.two_sum import TwoSum


def test_get_match_indices_return_none_when_no_solution_exists() -> None:
    assert TwoSum().get_match_indices([2, 7, 1, 11, 15], 10) is None


def test_get_match_indices_return_distinct_indices() -> None:
    assert TwoSum().get_match_indices([2, 7, 11, 15], 4) is None


data = [
    ([2, 7], 9, [0, 1]),
    ([2, 7, 11, 15], 9, [0, 1]),
    ([7, 2, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),
    ([2, 7, 11, 2], 4, [0, 3]),
    ([7, 2, 2, 11], 4, [1, 2]),
]


@pytest.mark.parametrize(("nums", "target", "expected"), data)
def test_get_match_indices_return_solution_when_exists(
    nums: list[int], target: int, expected: list[int]
) -> None:
    assert TwoSum().get_match_indices(nums, target) == expected
