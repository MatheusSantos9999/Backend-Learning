"""
Demonstrate Python's collections.deque double-ended queue operations (O(1) append/pop
on both ends, extend, extendleft, rotate, reverse, clear) and classic recipes
(tail, moving_average, roundrobin, and delete_nth).

Demonstra operações da fila de duas pontas collections.deque do Python (append/pop
em O(1) nas duas extremidades, extend, extendleft, rotate, reverse, clear) e receitas
clássicas (tail, moving_average, roundrobin e delete_nth).
"""

from collections import deque
from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Iterable, Iterator, TypeVar

T = TypeVar("T")


def tail(filename: str | Path, n: int = 10) -> deque[str]:
    """
    Return the last n lines of a text file using a bounded deque.

    Retorna as últimas n linhas de um arquivo de texto usando uma deque com tamanho máximo.
    """
    with open(filename, encoding="utf-8") as file:
        return deque(file, n)


def moving_average(iterable: Iterable[float], n: int = 3) -> Iterator[float]:
    """
    Yield the simple moving average over a sliding window of size n in O(1) per element.

    Gera a média móvel simples sobre uma janela deslizante de tamanho n em O(1) por elemento.
    """
    it = iter(iterable)
    window = deque(islice(it, n - 1))
    window.appendleft(0)
    running_sum = sum(window)

    for elem in it:
        running_sum += elem - window.popleft()
        window.append(elem)
        yield running_sum / n


def roundrobin(*iterables: Iterable[T]) -> Iterator[T]:
    """
    Interleave items from multiple iterables in round-robin order using deque rotation.

    Intercala itens de múltiplos iteráveis em ordem round-robin usando rotação de deque.
    """
    iterators = deque(map(iter, iterables))
    while iterators:
        try:
            while True:
                yield next(iterators[0])
                iterators.rotate(-1)
        except StopIteration:
            # Remove an exhausted iterator
            iterators.popleft()


def delete_nth(d: deque[T], n: int) -> None:
    """
    Delete the element at index n in place by rotating the deque.

    Remove o elemento no índice n in-place rotacionando a deque.
    """
    d.rotate(-n)
    d.popleft()
    d.rotate(n)


def demo_deque_operations() -> None:
    """
    Demonstrate core deque operations on both ends, rotation, reversal, and empty pop error.

    Demonstra operações principais de deque nas duas pontas, rotação, reversão e erro em pop vazio.
    """
    d = deque("ghi")
    print("Uppercase iteration:", [elem.upper() for elem in d])

    d.append("j")
    d.appendleft("f")
    print("After append/appendleft:", d)

    print("pop():", d.pop(), "| popleft():", d.popleft())
    print("list(d):", list(d), "| leftmost:", d[0], "| rightmost:", d[-1])
    print("reversed:", list(reversed(d)), "| 'h' in d:", "h" in d)

    d.extend("jkl")
    print("After extend('jkl'):", d)

    d.rotate(1)
    print("After rotate(1):", d)
    d.rotate(-1)
    print("After rotate(-1):", d)
    print("New reversed deque:", deque(reversed(d)))

    d.clear()
    try:
        d.pop()
    except IndexError as exc:
        print("pop() on empty deque raised IndexError:", exc)

    d.extendleft("abc")  # extendleft() reverses the input order
    print("After extendleft('abc'):", d)


def demo_deque_recipes() -> None:
    """
    Run the four classic deque recipes: tail, moving_average, roundrobin, and delete_nth.

    Executa as quatro receitas clássicas de deque: tail, moving_average, roundrobin e delete_nth.
    """
    with TemporaryDirectory() as tmp_dir:
        sample_file = Path(tmp_dir) / "sample.txt"
        sample_file.write_text("\n".join(f"line {i}" for i in range(1, 8)) + "\n", encoding="utf-8")
        last_lines = [line.strip() for line in tail(sample_file, n=3)]
        print("tail(n=3):", last_lines)

    averages = [round(val, 2) for val in moving_average([40, 30, 50, 46, 39, 44], n=3)]
    print("moving_average:", averages)

    interleaved = list(roundrobin("ABC", "D", "EF"))
    print("roundrobin:", interleaved)

    items = deque(["a", "b", "c", "d", "e"])
    delete_nth(items, 2)
    print("delete_nth(index=2):", items)


if __name__ == "__main__":
    demo_deque_operations()
    demo_deque_recipes()
