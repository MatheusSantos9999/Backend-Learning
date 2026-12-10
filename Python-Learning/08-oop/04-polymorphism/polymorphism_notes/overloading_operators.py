"""
Reference notes on Python magic methods used for operator overloading:
- Equal to: p1 == p2 -> p1.__eq__(p2) — customize how two objects are compared for equality.
- Not equal to: p1 != p2 -> p1.__ne__(p2)
- Less than: p1 < p2 -> p1.__lt__(p2)
- Less than or equal to: p1 <= p2 -> p1.__le__(p2)
- Greater than: p1 > p2 -> p1.__gt__(p2)
- Greater than or equal to: p1 >= p2 -> p1.__ge__(p2)
- In-place addition: p1 += p2 -> p1.__iadd__(p2)
- In-place subtraction: p1 -= p2 -> p1.__isub__(p2)
These are only a subset of Python's operator overloading magic methods; many others exist in the data model.

Notas de referência sobre métodos mágicos do Python usados para sobrecarga de operadores:
- Igual a: p1 == p2 -> p1.__eq__(p2) — personaliza como dois objetos são comparados quanto à igualdade.
- Diferente de: p1 != p2 -> p1.__ne__(p2)
- Menor que: p1 < p2 -> p1.__lt__(p2)
- Menor ou igual a: p1 <= p2 -> p1.__le__(p2)
- Maior que: p1 > p2 -> p1.__gt__(p2)
- Maior ou igual a: p1 >= p2 -> p1.__ge__(p2)
- Adição in-place: p1 += p2 -> p1.__iadd__(p2)
- Subtração in-place: p1 -= p2 -> p1.__isub__(p2)
Estes são apenas alguns métodos mágicos para sobrecarga de operadores; existem muitos outros no modelo de dados do Python.
"""
