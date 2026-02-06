"""Apotecary: binary search showcase inspired by The Apothecary Diaries."""

from .catalog import AntidoteCatalog
from .models import Antidote
from .search import AntidoteSearchEngine

__all__ = ["Antidote", "AntidoteCatalog", "AntidoteSearchEngine"]
__version__ = "0.1.0"
