import pytest

from src.valid_palindrome import ValidPalindrome

data = [
    ("A man, a plan, a canal: Panama", True),
    ("race a car", False),
    (" ", True),
]


@pytest.mark.parametrize(("s", "expected_result"), data)
def test_is_palindrome(s: str, expected_result: bool) -> None:
    assert ValidPalindrome().is_palindrome(s) == expected_result
