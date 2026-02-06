from __future__ import annotations

from typing import List

from .catalog import AntidoteCatalog
from .data import sample_antidotes
from .models import Antidote
from .search import AntidoteSearchEngine


def build_catalog() -> AntidoteCatalog:
    return AntidoteCatalog(sample_antidotes())


def render_antidote(antidote: Antidote) -> str:
    return (
        f"Nome: {antidote.name}\n"
        f"Antidoto para: {antidote.antidote_for}\n"
        f"Sintomas: {', '.join(antidote.symptoms)}\n"
        f"Ingredientes: {', '.join(antidote.ingredients)}\n"
        f"Nivel de toxicidade: {antidote.toxicity_level}\n"
        f"Preparo: {antidote.preparation}\n"
        f"Notas: {antidote.notes}\n"
    )


def print_results(results: List[Antidote]) -> None:
    if not results:
        print("Nenhum antidoto encontrado.")
        return
    print(f"{len(results)} resultado(s):\n")
    for antidote in results:
        print(render_antidote(antidote))


def main() -> None:
    catalog = build_catalog()
    engine = AntidoteSearchEngine(catalog)

    menu = (
        "\nSistema de Antidotos - Palaciano\n"
        "1. Buscar por nome exato (busca binaria iterativa)\n"
        "2. Buscar por nome exato (busca binaria recursiva)\n"
        "3. Buscar por prefixo de nome (lower bound)\n"
        "4. Buscar por faixa de toxicidade (lower/upper bound)\n"
        "5. Listar todos os antidotos\n"
        "6. Sair\n"
    )

    while True:
        print(menu)
        choice = input("Escolha uma opcao: ").strip()

        if choice == "1":
            name = input("Nome exato do antidoto: ").strip()
            results = engine.search_by_name_iterative(name)
            print_results(results)
        elif choice == "2":
            name = input("Nome exato do antidoto: ").strip()
            results = engine.search_by_name_recursive(name)
            print_results(results)
        elif choice == "3":
            prefix = input("Prefixo do nome: ").strip()
            results = engine.search_by_prefix(prefix)
            print_results(results)
        elif choice == "4":
            min_text = input("Nivel minimo (1-10): ").strip()
            max_text = input("Nivel maximo (1-10): ").strip()
            try:
                min_level = int(min_text)
                max_level = int(max_text)
            except ValueError:
                print("Valores invalidos. Use numeros inteiros.")
                continue
            results = engine.search_by_toxicity_range(min_level, max_level)
            print_results(results)
        elif choice == "5":
            print_results(catalog.all_items)
        elif choice == "6":
            print("Saindo.")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    main()
