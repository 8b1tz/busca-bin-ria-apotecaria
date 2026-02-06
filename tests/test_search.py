import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from apotecary.data import sample_antidotes
from apotecary.catalog import AntidoteCatalog
from apotecary.search import AntidoteSearchEngine


class SearchEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        catalog = AntidoteCatalog(sample_antidotes())
        self.engine = AntidoteSearchEngine(catalog)

    def test_search_by_name_iterative(self) -> None:
        results = self.engine.search_by_name_iterative("Elixir de Crisantemo")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "Elixir de Crisantemo")

    def test_search_by_name_recursive(self) -> None:
        results = self.engine.search_by_name_recursive("Oleo de Camelia")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "Oleo de Camelia")

    def test_search_by_prefix(self) -> None:
        results = self.engine.search_by_prefix("Pa")
        self.assertTrue(any(item.name.startswith("Pasta") for item in results))
        self.assertTrue(any(item.name.startswith("Pastilhas") for item in results))

    def test_search_by_toxicity_range(self) -> None:
        results = self.engine.search_by_toxicity_range(2, 3)
        self.assertTrue(all(2 <= item.toxicity_level <= 3 for item in results))


if __name__ == "__main__":
    unittest.main()
