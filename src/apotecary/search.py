from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Callable, List

from .catalog import AntidoteCatalog
from .models import Antidote


class BinarySearchStrategy(ABC):
    @abstractmethod
    def search(
        self,
        items: List[Antidote],
        key,
        key_fn: Callable[[Antidote], object],
    ) -> int:
        raise NotImplementedError


class IterativeBinarySearch(BinarySearchStrategy):
    def search(self, items, key, key_fn) -> int:
        left, right = 0, len(items) - 1
        while left <= right:
            mid = (left + right) // 2
            value = key_fn(items[mid])
            if value == key:
                return mid
            if value < key:
                left = mid + 1
            else:
                right = mid - 1
        return -1


class RecursiveBinarySearch(BinarySearchStrategy):
    def search(self, items, key, key_fn) -> int:
        return self._search_range(items, key, key_fn, 0, len(items) - 1)

    def _search_range(self, items, key, key_fn, left, right) -> int:
        if left > right:
            return -1
        mid = (left + right) // 2
        value = key_fn(items[mid])
        if value == key:
            return mid
        if value < key:
            return self._search_range(items, key, key_fn, mid + 1, right)
        return self._search_range(items, key, key_fn, left, mid - 1)


class LowerBoundBinarySearch(BinarySearchStrategy):
    def search(self, items, key, key_fn) -> int:
        left, right = 0, len(items)
        while left < right:
            mid = (left + right) // 2
            if key_fn(items[mid]) < key:
                left = mid + 1
            else:
                right = mid
        return left


class UpperBoundBinarySearch(BinarySearchStrategy):
    def search(self, items, key, key_fn) -> int:
        left, right = 0, len(items)
        while left < right:
            mid = (left + right) // 2
            if key_fn(items[mid]) <= key:
                left = mid + 1
            else:
                right = mid
        return left - 1


class AntidoteSearchEngine:
    def __init__(self, catalog: AntidoteCatalog) -> None:
        self._catalog = catalog
        self._iterative = IterativeBinarySearch()
        self._recursive = RecursiveBinarySearch()
        self._lower_bound = LowerBoundBinarySearch()
        self._upper_bound = UpperBoundBinarySearch()

    def search_by_name_iterative(self, name: str) -> List[Antidote]:
        items = self._catalog.by_name
        key = name.lower()
        idx = self._iterative.search(items, key, lambda a: a.name.lower())
        if idx == -1:
            return []
        return [items[idx]]

    def search_by_name_recursive(self, name: str) -> List[Antidote]:
        items = self._catalog.by_name
        key = name.lower()
        idx = self._recursive.search(items, key, lambda a: a.name.lower())
        if idx == -1:
            return []
        return [items[idx]]

    def search_by_prefix(self, prefix: str) -> List[Antidote]:
        items = self._catalog.by_name
        normalized = prefix.lower()
        start = self._lower_bound.search(items, normalized, lambda a: a.name.lower())
        results: List[Antidote] = []
        for i in range(start, len(items)):
            name = items[i].name.lower()
            if name.startswith(normalized):
                results.append(items[i])
            else:
                break
        return results

    def search_by_toxicity_range(self, min_level: int, max_level: int) -> List[Antidote]:
        items = self._catalog.by_toxicity
        if min_level > max_level:
            min_level, max_level = max_level, min_level
        start = self._lower_bound.search(items, min_level, lambda a: a.toxicity_level)
        end = self._upper_bound.search(items, max_level, lambda a: a.toxicity_level)
        if start > end or start == len(items) or end < 0:
            return []
        return items[start : end + 1]
