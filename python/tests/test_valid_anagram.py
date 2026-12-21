import pytest

from src.valid_anagram import ValidAnagram

data_base_cases = [
    ("anagram", "nagaram", True),
    ("rat", "car", False),
]


@pytest.mark.parametrize(("s", "t", "expected_result"), data_base_cases)
def test_is_anagram_base_cases(s: str, t: str, expected_result: bool) -> None:
    assert ValidAnagram().is_anagram(s, t) == expected_result


data_edge_cases = [
    ("u", "u", True),
    ("u", "o", False),
]


@pytest.mark.parametrize(("s", "t", "expected_result"), data_edge_cases)
def test_is_anagram_edge_cases(s: str, t: str, expected_result: bool) -> None:
    assert ValidAnagram().is_anagram(s, t) == expected_result


data_case_sensitive = [
    ("Yes", "yes", False),
    ("yes", "yes", True),
]


@pytest.mark.parametrize(("s", "t", "expected_result"), data_case_sensitive)
def test_is_anagram_case_sensitive(s: str, t: str, expected_result: bool) -> None:
    assert ValidAnagram().is_anagram(s, t) == expected_result


data_occurrences_variation = [
    ("aaca", "aca", False),
    ("aca", "aaca", False),
    ("gone", "go", False),
]


@pytest.mark.parametrize(("s", "t", "expected_result"), data_occurrences_variation)
def test_is_anagram_occurrences_variation(
    s: str, t: str, expected_result: bool
) -> None:
    assert ValidAnagram().is_anagram(s, t) == expected_result
