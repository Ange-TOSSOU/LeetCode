import pytest

from src.number_of_1_bits import NumberOf1Bits

data = [
    (11, 3),
    (128, 1),
    (2147483645, 30),
]


@pytest.mark.parametrize(("n", "expected"), data)
def test_hamming_weight(n: int, expected: int) -> None:
    assert NumberOf1Bits().hamming_weight(n) == expected
