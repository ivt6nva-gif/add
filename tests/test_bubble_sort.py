import pytest

from bubble_sort import bubble_sort


def test_bubble_sort_sorted():
    arr = [1, 2, 3, 4, 5]
    assert bubble_sort(arr.copy()) == [1, 2, 3, 4, 5]


def test_bubble_sort_reverse():
    arr = [5, 4, 3, 2, 1]
    assert bubble_sort(arr.copy()) == [1, 2, 3, 4, 5]


def test_bubble_sort_random():
    arr = [3, 1, 2, 3, 0]
    assert bubble_sort(arr.copy()) == sorted(arr)
