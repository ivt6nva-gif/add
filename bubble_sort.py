"""Проста реалізація бульбашкового сорту для демонстрації.

Запустіть `python bubble_sort.py` щоб побачити приклад.
"""

from typing import List


def bubble_sort(arr: List[int]) -> List[int]:
    """Sort list in-place using bubble sort and return it."""
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def main() -> None:
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Before:", sample)
    sorted_sample = bubble_sort(sample.copy())
    print("After:", sorted_sample)
    assert sorted_sample == sorted([64, 34, 25, 12, 22, 11, 90])


if __name__ == "__main__":
    main()
