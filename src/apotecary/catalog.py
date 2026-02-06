from __future__ import annotations

from typing import Iterable, List

from .models import Antidote


class AntidoteCatalog:
    def __init__(self, antidotes: Iterable[Antidote]) -> None:
        self._antidotes = list(antidotes)
        self._by_name = sorted(self._antidotes, key=lambda a: a.name.lower())
        self._by_toxicity = sorted(self._antidotes, key=lambda a: a.toxicity_level)

    @property
    def all_items(self) -> List[Antidote]:
        return self._antidotes[:]

    @property
    def by_name(self) -> List[Antidote]:
        return self._by_name[:]

    @property
    def by_toxicity(self) -> List[Antidote]:
        return self._by_toxicity[:]
