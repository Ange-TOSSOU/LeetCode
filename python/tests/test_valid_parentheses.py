import pytest

from src.valid_parentheses import ValidParentheses

data = [
    ("()", True),
    ("()[]{}", True),
    ("(]", False),
    ("([])", True),
    ("([)]", False),
    ("([{", False),
    ("([]", False),
    ("(", False),
    (")", False),
    (")(", False),
]


@pytest.mark.parametrize(("s", "expected_result"), data)
def test_is_valid(s: str, expected_result: bool) -> None:
    assert ValidParentheses().is_valid(s) == expected_result
