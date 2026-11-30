"""Run with: python -m pytest   (or just: python test_dsa.py)"""
import random
from bisect import bisect_left

from dsa import Stack, binary_search, merge_sort, top_n


def test_merge_sort_matches_builtin():
    data = [random.randint(0, 100) for _ in range(200)]
    assert merge_sort(data) == sorted(data)
    assert merge_sort(data, reverse=True) == sorted(data, reverse=True)


def test_merge_sort_is_stable():
    pairs = [(1, "a"), (0, "b"), (1, "c"), (0, "d")]
    assert merge_sort(pairs, key=lambda p: p[0]) == [(0, "b"), (0, "d"), (1, "a"), (1, "c")]


def test_binary_search():
    data = list(range(0, 100, 3))
    for x in data:
        assert binary_search(data, x) == bisect_left(data, x)
    assert binary_search(data, 5) == -1
    assert binary_search([], 1) == -1


def test_top_n():
    data = [5, 1, 9, 3, 7, 9, 2]
    assert top_n(data, 3) == sorted(data, reverse=True)[:3]


def test_stack_lifo():
    s = Stack()
    s.push(1); s.push(2)
    assert s.pop() == 2 and s.pop() == 1 and s.is_empty()


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("All tests passed")
