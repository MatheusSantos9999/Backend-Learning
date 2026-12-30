"""
Demonstrate Python's collections.defaultdict with list, int, set, and custom
default_factory functions, comparing grouping behavior against dict.setdefault().

Demonstra o collections.defaultdict do Python com list, int, set e funções
default_factory personalizadas, comparando o agrupamento com dict.setdefault().
"""

from collections import defaultdict
from typing import Callable, TypeVar

T = TypeVar("T")


def constant_factory(value: T) -> Callable[[], T]:
    """
    Return a zero-argument factory function that always produces the given value.

    Retorna uma função fábrica sem argumentos que sempre devolve o valor informado.
    """
    return lambda: value


def demo_grouping_with_list() -> None:
    """
    Group key-value pairs into lists using defaultdict(list) and dict.setdefault().

    Agrupa pares chave-valor em listas usando defaultdict(list) e dict.setdefault().
    """
    pairs = [("yellow", 1), ("blue", 2), ("yellow", 3), ("blue", 4), ("red", 1)]

    grouped_defaultdict: defaultdict[str, list[int]] = defaultdict(list)
    for key, value in pairs:
        grouped_defaultdict[key].append(value)

    grouped_setdefault: dict[str, list[int]] = {}
    for key, value in pairs:
        grouped_setdefault.setdefault(key, []).append(value)

    print("defaultdict(list):", sorted(grouped_defaultdict.items()))
    print("dict.setdefault():", sorted(grouped_setdefault.items()))


def demo_counting_with_int() -> None:
    """
    Count character frequencies in a string using defaultdict(int).

    Conta frequências de caracteres em uma string usando defaultdict(int).
    """
    word = "mississippi"
    counts: defaultdict[str, int] = defaultdict(int)

    for char in word:
        counts[char] += 1

    print("defaultdict(int):", sorted(counts.items()))


def demo_custom_constant_factory() -> None:
    """
    Provide a custom fallback value for missing keys using a constant factory.

    Fornece um valor padrão personalizado para chaves ausentes usando uma fábrica constante.
    """
    record: defaultdict[str, str] = defaultdict(constant_factory("<missing>"))
    record.update(name="John", action="ran")

    formatted = "%(name)s %(action)s to %(object)s" % record
    print("constant_factory:", formatted)


def demo_grouping_unique_values_with_set() -> None:
    """
    Group unique values per key using defaultdict(set) to avoid duplicates.

    Agrupa valores únicos por chave usando defaultdict(set) para evitar duplicatas.
    """
    pairs = [
        ("red", 1),
        ("blue", 2),
        ("red", 3),
        ("blue", 4),
        ("red", 1),
        ("blue", 4),
    ]
    grouped_sets: defaultdict[str, set[int]] = defaultdict(set)

    for key, value in pairs:
        grouped_sets[key].add(value)

    print("defaultdict(set):", sorted(grouped_sets.items()))


if __name__ == "__main__":
    demo_grouping_with_list()
    demo_counting_with_int()
    demo_custom_constant_factory()
    demo_grouping_unique_values_with_set()
