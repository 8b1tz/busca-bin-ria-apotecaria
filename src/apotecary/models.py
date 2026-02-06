from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Antidote:
    name: str
    antidote_for: str
    ingredients: List[str]
    symptoms: List[str]
    toxicity_level: int
    preparation: str
    notes: str
