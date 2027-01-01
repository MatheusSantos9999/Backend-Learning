"""
Practice pytest assertion writing and reporting: plain assert statements,
floating-point and sequence comparisons with pytest.approx(), pytest.raises()
(context manager, match regex, callable form, excinfo inspection), ExceptionGroup
matching via pytest.RaisesGroup / pytest.RaisesExc / group_contains(),
xfail with expected exceptions, custom __eq__ comparisons, and parametrized asserts.

Pratica escrita e relatório de asserções no pytest: asserts puros, comparações de
floats e sequências com pytest.approx(), pytest.raises() (context manager, regex match,
forma chamável, inspeção de excinfo), correspondência de ExceptionGroup com
pytest.RaisesGroup / pytest.RaisesExc / group_contains(), xfail com exceções esperadas,
comparações personalizadas com __eq__ e asserts parametrizados.
"""

import pytest


def return_three() -> int:
    """
    Return the integer 3 for basic assertion testing.

    Retorna o inteiro 3 para testes básicos de asserção.
    """
    return 3


def raise_value_error_123() -> None:
    """
    Raise a ValueError containing a numeric code to test regex matching.

    Lança um ValueError contendo um código numérico para testar regex match.
    """
    raise ValueError("Exception 123 raised")


def validate_positive(x: int) -> int:
    """
    Validate that x is greater than zero or raise ValueError.

    Valida que x é maior que zero ou lança ValueError.
    """
    if x <= 0:
        raise ValueError("x needs to be larger than zero")
    return x


def raise_index_error() -> None:
    """
    Raise IndexError to demonstrate @pytest.mark.xfail(raises=...).

    Lança IndexError para demonstrar @pytest.mark.xfail(raises=...).
    """
    raise IndexError("index out of range")


def raise_index_error_group() -> None:
    """
    Raise an ExceptionGroup wrapping IndexError for xfail RaisesGroup tests.

    Lança um ExceptionGroup contendo IndexError para testes xfail com RaisesGroup.
    """
    raise ExceptionGroup("index errors", [IndexError("index out of range")])


class Foo:
    """
    Simple value wrapper used to demonstrate object equality comparisons in assertions.

    Invólucro simples de valor usado para demonstrar comparações de igualdade em asserções.
    """

    def __init__(self, val: int) -> None:
        """
        Store an integer value inside the Foo instance.

        Armazena um valor inteiro dentro da instância de Foo.
        """
        self.val = val

    def __eq__(self, other: object) -> bool:
        """
        Compare two Foo instances by their stored integer value.

        Compara duas instâncias de Foo pelo valor inteiro armazenado.
        """
        if not isinstance(other, Foo):
            return NotImplemented
        return self.val == other.val


def multiply_and_add(a: int, b: int) -> int:
    """
    Compute (a * 3) + b to demonstrate parametrized assertions.

    Calcula (a * 3) + b para demonstrar asserções parametrizadas.
    """
    return (a * 3) + b


def test_basic_assert() -> None:
    """
    Verify plain Python assert introspection on a function return value.

    Verifica a introspecção de assert puro no retorno de uma função.
    """
    assert return_three() == 3


def test_floats_and_sequences_approx() -> None:
    """
    Compare floating-point numbers and sequences with tolerance via pytest.approx().

    Compara números de ponto flutuante e sequências com tolerância via pytest.approx().
    """
    assert (0.1 + 0.2) == pytest.approx(0.3)

    actual = [1.0, 2.0, 3.0]
    expected = [0.9999, 2.0001, 3.0]
    assert actual == pytest.approx(expected, abs=1e-3)


def test_zero_division() -> None:
    """
    Assert that dividing by zero raises ZeroDivisionError.

    Garante que divisão por zero lança ZeroDivisionError.
    """
    with pytest.raises(ZeroDivisionError):
        _ = 1 / 0


def test_recursion_depth() -> None:
    """
    Inspect excinfo.value after triggering a RecursionError (subclass of RuntimeError).

    Inspeciona excinfo.value após disparar um RecursionError (subclasse de RuntimeError).
    """
    with pytest.raises(RuntimeError) as excinfo:
        def recurse() -> None:
            """
            Trigger infinite recursion to raise RecursionError.

            Dispara recursão infinita para lançar RecursionError.
            """
            recurse()

        recurse()
    assert "maximum recursion" in str(excinfo.value)


def test_subclass_exception_type_inspection() -> None:
    """
    Show that excinfo.type holds the exact raised subclass (NotImplementedError), not just RuntimeError.

    Mostra que excinfo.type guarda a subclasse exata lançada (NotImplementedError), não só RuntimeError.
    """
    def not_ready() -> None:
        """
        Raise NotImplementedError as a subclass of RuntimeError.

        Lança NotImplementedError como subclasse de RuntimeError.
        """
        raise NotImplementedError

    with pytest.raises(RuntimeError) as excinfo:
        not_ready()
    assert excinfo.type is NotImplementedError
    assert issubclass(excinfo.type, RuntimeError)


def test_raises_with_regex_match() -> None:
    """
    Match an exception message against a regular expression using pytest.raises(..., match=...).

    Valida a mensagem de uma exceção contra uma expressão regular usando pytest.raises(..., match=...).
    """
    with pytest.raises(ValueError, match=r".* 123 .*"):
        raise_value_error_123()


def test_raises_callable_form() -> None:
    """
    Assert an exception using the legacy callable form of pytest.raises().

    Valida uma exceção usando a forma chamável (callable) de pytest.raises().
    """
    pytest.raises(ValueError, validate_positive, x=-1)
    assert validate_positive(5) == 5


def test_raises_group_basic() -> None:
    """
    Validate ExceptionGroup contents using pytest.RaisesGroup.

    Valida o conteúdo de ExceptionGroup usando pytest.RaisesGroup.
    """
    with pytest.RaisesGroup(ValueError):
        raise ExceptionGroup("group msg", [ValueError("value msg")])

    with pytest.RaisesGroup(ValueError, TypeError):
        raise ExceptionGroup("msg", [ValueError("foo"), TypeError("bar")])


def test_raises_group_match_and_check() -> None:
    """
    Combine group message regex matching and custom check predicates on RaisesGroup.

    Combina correspondência por regex na mensagem do grupo e predicados check em RaisesGroup.
    """
    with pytest.RaisesGroup(BaseException, match="my group msg"):
        raise BaseExceptionGroup("my group msg", [KeyboardInterrupt()])

    with pytest.RaisesGroup(
        Exception,
        check=lambda eg: isinstance(eg.__cause__, ValueError),
    ):
        raise ExceptionGroup("chained", [TypeError()]) from ValueError()


def test_raises_group_structure_options() -> None:
    """
    Demonstrate nested RaisesGroup, flatten_subgroups=True, and allow_unwrapped=True.

    Demonstra RaisesGroup aninhado, flatten_subgroups=True e allow_unwrapped=True.
    """
    with pytest.RaisesGroup(pytest.RaisesGroup(ValueError)):
        raise ExceptionGroup("outer", [ExceptionGroup("inner", [ValueError()])])

    with pytest.RaisesGroup(ValueError, flatten_subgroups=True):
        raise ExceptionGroup("1st group", [ExceptionGroup("2nd group", [ValueError()])])

    with pytest.RaisesGroup(ValueError, allow_unwrapped=True):
        raise ValueError("unwrapped")


def test_raises_exc_inside_group() -> None:
    """
    Match a specific exception message inside an ExceptionGroup via pytest.RaisesExc.

    Valida uma mensagem de exceção específica dentro de um ExceptionGroup via pytest.RaisesExc.
    """
    with pytest.RaisesGroup(pytest.RaisesExc(ValueError, match="foo")):
        raise ExceptionGroup("wrapper", [ValueError("foo")])


def test_raises_group_and_exc_matches_helper() -> None:
    """
    Use .matches() and .fail_reason on RaisesGroup and RaisesExc instances directly.

    Usa .matches() e .fail_reason diretamente em instâncias de RaisesGroup e RaisesExc.
    """
    exc = ValueError("bad value")
    exc_group = ExceptionGroup("group", [exc])

    group_matcher = pytest.RaisesGroup(ValueError)
    assert group_matcher.matches(exc_group), group_matcher.fail_reason

    exc_matcher = pytest.RaisesExc(ValueError, match="bad")
    assert exc_matcher.matches(exc), exc_matcher.fail_reason


def test_excinfo_group_contains() -> None:
    """
    Inspect ExceptionGroup contents with excinfo.group_contains() and regex match.

    Inspeciona o conteúdo de ExceptionGroup com excinfo.group_contains() e regex match.
    """
    with pytest.raises(ExceptionGroup) as excinfo:
        raise ExceptionGroup("Group message", [RuntimeError("Exception 123 raised")])

    assert excinfo.group_contains(RuntimeError, match=r".* 123 .*")
    assert not excinfo.group_contains(TypeError)


def test_excinfo_group_contains_at_depth() -> None:
    """
    Verify nested ExceptionGroup levels using the depth argument of group_contains().

    Verifica níveis aninhados de ExceptionGroup usando o parâmetro depth de group_contains().
    """
    with pytest.raises(ExceptionGroup) as excinfo:
        raise ExceptionGroup(
            "Group message",
            [
                RuntimeError(),
                ExceptionGroup("Nested group", [TypeError()]),
            ],
        )

    assert excinfo.group_contains(RuntimeError, depth=1)
    assert excinfo.group_contains(TypeError, depth=2)
    assert not excinfo.group_contains(RuntimeError, depth=2)
    assert not excinfo.group_contains(TypeError, depth=1)


@pytest.mark.xfail(raises=IndexError)
def test_xfail_single_exception() -> None:
    """
    Mark a test as expected to fail specifically with IndexError.

    Marca um teste como falha esperada especificamente com a exceção IndexError.
    """
    raise_index_error()


@pytest.mark.xfail(raises=pytest.RaisesGroup(IndexError))
def test_xfail_exception_group() -> None:
    """
    Mark a test as expected to fail specifically with an ExceptionGroup containing IndexError.

    Marca um teste como falha esperada especificamente com a exceção ExceptionGroup contendo IndexError.
    """
    raise_index_error_group()


def test_set_and_object_comparison() -> None:
    """
    Verify set equality/difference and custom Foo object comparisons.

    Verifica igualdade/diferença de conjuntos e comparações personalizadas de objetos Foo.
    """
    set1 = set("1308")
    set2 = set("8035")
    assert set1 != set2
    assert set1 - set2 == {"1"}
    assert set2 - set1 == {"5"}

    assert Foo(1) == Foo(1)
    assert Foo(1) != Foo(2)


@pytest.mark.parametrize(
    ["a", "b", "expected"],
    [
        [1, 2, 5],
        [2, 3, 9],
        [5, 3, 18],
    ],
)
def test_parametrized_assert(a: int, b: int, expected: int) -> None:
    """
    Use assert (never return) inside a parametrized pytest function.

    Usa assert (nunca return) dentro de uma função parametrizada do pytest.
    """
    assert multiply_and_add(a, b) == expected
