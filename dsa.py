"""Data structures and algorithms implemented from scratch."""
import heapq


def merge_sort(items, key=lambda x: x, reverse=False):
    """Stable merge sort. Time O(n log n), extra space O(n)."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key, reverse)
    right = merge_sort(items[mid:], key, reverse)

    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        take_left = key(left[i]) >= key(right[j]) if reverse else key(left[i]) <= key(right[j])
        if take_left:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def binary_search(sorted_items, target, key=lambda x: x):
    """Return the index of target in a list sorted by key, or -1. Time O(log n)."""
    low, high = 0, len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        value = key(sorted_items[mid])
        if value == target:
            return mid
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def top_n(items, n, key=lambda x: x):
    """Return the n largest items using a min-heap of size n. Time O(m log n)."""
    heap = []                                   # entries: (key, tie-breaker, item)
    for idx, item in enumerate(items):
        entry = (key(item), -idx, item)
        if len(heap) < n:
            heapq.heappush(heap, entry)
        elif entry > heap[0]:
            heapq.heapreplace(heap, entry)
    return [entry[2] for entry in sorted(heap, reverse=True)]


class Stack:
    """Simple LIFO stack, used here to review items in reverse order."""

    def __init__(self):
        self._data = []

    def push(self, item): self._data.append(item)

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def is_empty(self): return not self._data

    def __len__(self): return len(self._data)
