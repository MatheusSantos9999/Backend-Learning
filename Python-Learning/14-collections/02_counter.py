"""
Demonstrate Python's collections.Counter for frequency tallying, constructors,
missing-key behavior, elements(), most_common(), subtract(), total(), conversions,
and multiset arithmetic/comparison operators (+, -, &, |, ==, <=, unary +/-).

Demonstra o collections.Counter do Python para contagem de frequências, construtores,
comportamento de chaves ausentes, elements(), most_common(), subtract(), total(),
conversões e operadores aritméticos/de comparação de multiconjuntos (+, -, &, |, ==, <=, +/-).
"""

import re
from collections import Counter


def demo_tallying_and_word_frequency() -> None:
    """
    Tally items from a list and compute top word frequencies from text using regex.

    Contabiliza itens de uma lista e calcula as palavras mais frequentes de um texto com regex.
    """
    cnt: Counter[str] = Counter()
    for word in ["red", "blue", "red", "green", "blue", "blue"]:
        cnt[word] += 1
    print("Manual tally:", cnt)

    sample_text = (
        "To be, or not to be, that is the question: "
        "whether 'tis nobler in the mind to suffer the slings and arrows."
    )
    words = re.findall(r"\w+", sample_text.lower())
    print("Top 5 words:", Counter(words).most_common(5))


def demo_constructors_and_missing_keys() -> None:
    """
    Show Counter constructors, zero default for missing keys, and del vs zero count.

    Mostra construtores de Counter, retorno zero para chaves ausentes e diferença entre del e contagem zero.
    """
    empty: Counter[str] = Counter()
    from_iterable = Counter("gallahad")
    from_mapping = Counter({"red": 4, "blue": 2})
    from_kwargs = Counter(cats=4, dogs=8)
    print("Constructors:", empty, from_iterable, from_mapping, from_kwargs)

    food = Counter(["eggs", "ham"])
    print("Missing key 'bacon' returns:", food["bacon"])

    food["sausage"] = 0
    print("With zero entry:", food)
    del food["sausage"]
    print("After del 'sausage':", food)


def demo_elements_most_common_subtract_total() -> None:
    """
    Demonstrate elements(), most_common(), subtract(), and total() methods.

    Demonstra os métodos elements(), most_common(), subtract() e total().
    """
    c = Counter(a=4, b=2, c=0, d=-2)
    print("sorted(elements()):", sorted(c.elements()))
    print("most_common(3) of 'abracadabra':", Counter("abracadabra").most_common(3))

    c_sub = Counter(a=4, b=2, c=0, d=-2)
    d_sub = Counter(a=1, b=2, c=3, d=4)
    c_sub.subtract(d_sub)
    print("After subtract:", c_sub)

    c_tot = Counter(a=10, b=5, c=0)
    print("total():", c_tot.total())


def demo_conversions_and_common_patterns() -> None:
    """
    Demonstrate common Counter conversions, least-common slicing, unary +, and clear().

    Demonstra conversões comuns de Counter, fatiamento de menos frequentes, operador unário + e clear().
    """
    pairs = [("a", 3), ("b", 1), ("c", 5), ("d", 0)]
    c = Counter(dict(pairs))
    n = 2

    print("total():", c.total())
    print("list(c):", list(c))
    print("set(c):", set(c))
    print("dict(c):", dict(c))
    print("items():", list(c.items()))
    print(f"Least common ({n}):", c.most_common()[:-n - 1:-1])
    print("Positive counts (+c):", +c)

    c.clear()
    print("After clear():", c)


def demo_multiset_operations_and_unary() -> None:
    """
    Demonstrate binary multiset operations (+, -, &, |, ==, <=) and unary +/-.

    Demonstra operações binárias de multiconjuntos (+, -, &, |, ==, <=) e operadores unários +/-.
    """
    c = Counter(a=3, b=1)
    d = Counter(a=1, b=2)

    print("c + d (add):", c + d)
    print("c - d (subtract positive only):", c - d)
    print("c & d (intersection / min):", c & d)
    print("c | d (union / max):", c | d)
    # Note: direct `c ^ d` was introduced in Python 3.15; equivalent in Python <= 3.14:
    print("(c | d) - (c & d) (symmetric diff):", (c | d) - (c & d))
    print("c == d:", c == d)
    print("c <= d:", c <= d)

    signed = Counter(a=2, b=-4)
    print("Unary +signed:", +signed)
    print("Unary -signed:", -signed)


if __name__ == "__main__":
    demo_tallying_and_word_frequency()
    demo_constructors_and_missing_keys()
    demo_elements_most_common_subtract_total()
    demo_conversions_and_common_patterns()
    demo_multiset_operations_and_unary()
