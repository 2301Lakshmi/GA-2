import pytest
from streak import longest_positive_streak


def test_empty_list():
    """Test that an empty list returns a streak of 0."""
    assert longest_positive_streak([]) == 0

def test_multiple_streaks():
    """Test a list with multiple streaks, where the longest one should be returned."""
    assert longest_positive_streak([1, 2, -1, 3, 4, 5, 0, 1]) == 3

def test_streaks_broken_by_zeros_and_negatives():
    """Test that streaks are correctly broken by both zeros and negative numbers."""
    assert longest_positive_streak([1, 2, 0, 3, 4, -5, 6, 7, 8]) == 3

def test_all_positive_list():
    """Test a list where all numbers are positive."""
    assert longest_positive_streak([1, 2, 3, 4, 5]) == 5

def test_all_non_positive_list():
    """Test a list with no positive numbers."""
    assert longest_positive_streak([0, -1, -2, -3]) == 0
