"""Проста реалізація бульбашкового сорту з CLI-демо та тестом.

Запустіть як модуль або викличте функцію `bubble_sort` з вашого коду.
Приклад:
    python bubble_sort.py --nums 5 3 8 1

"""

from typing import List, Iterable
import argparse
import random


def bubble_sort(arr: List[int]) -> List[int]:
    """Сортує список `arr` бульбашковим методом і повертає його.

    Операція виконується ін‑плейс, але також повертається посилання на той самий список.
    """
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


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Bubble sort demo")
    p.add_argument("--nums", nargs="*", type=int, help="Numbers to sort")
    p.add_argument("--random", type=int, metavar="N", help="Generate N random integers")
    return p.parse_args(list(argv) if argv else None)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    if args.nums:
        arr = args.nums
    elif args.random:
        arr = [random.randint(0, 100) for _ in range(args.random)]
    else:
        arr = [64, 34, 25, 12, 22, 11, 90]

    print("Before:", arr)
    sorted_arr = bubble_sort(arr.copy())
    print("After:", sorted_arr)
    # Невелика перевірка
    assert sorted_arr == sorted(arr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
