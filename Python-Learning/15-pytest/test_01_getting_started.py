"""
Practice pytest Getting Started fundamentals: test discovery, plain assert statements,
pytest.raises() exception matching, test classes with isolated instances per test,
floating-point comparison with pytest.approx(), and the built-in tmp_path fixture.

Pratica os fundamentos do Get Started do pytest: descoberta automática de testes,
asserts puros, validação de exceções com pytest.raises(), classes de teste com
instâncias isoladas por método, comparação de floats com pytest.approx() e a fixture tmp_path.
"""

from pathlib import Path

import pytest


def increment(x: int) -> int:
    """
    Return the integer incremented by one.

    Retorna o inteiro incrementado em uma unidade.
    """
    return x + 1


def exit_with_code() -> None:
    """
    Raise SystemExit with status code 1 to demonstrate pytest.raises().

    Lança SystemExit com código 1 para demonstrar pytest.raises().
    """
    raise SystemExit(1)


def test_increment_answer() -> None:
    """
    Verify that increment(3) returns 4 using a plain assert statement.

    Verifica que increment(3) retorna 4 usando assert puro.
    """
    assert increment(3) == 4


def test_raises_system_exit() -> None:
    """
    Verify that exit_with_code() raises SystemExit(1).

    Verifica que exit_with_code() lança SystemExit(1).
    """
    with pytest.raises(SystemExit) as exc_info:
        exit_with_code()
    assert exc_info.value.code == 1


class TestStringChecks:
    """
    Group related string tests inside a pytest test class.

    Agrupa testes relacionados a strings dentro de uma classe de teste do pytest.
    """

    def test_substring_membership(self) -> None:
        """
        Check substring membership with the 'in' operator.

        Verifica pertinência de substring com o operador 'in'.
        """
        text = "this"
        assert "h" in text

    def test_string_attributes(self) -> None:
        """
        Check valid and missing attributes on a str object using hasattr().

        Verifica atributos existentes e inexistentes em um objeto str usando hasattr().
        """
        text = "hello"
        assert hasattr(text, "upper")
        assert not hasattr(text, "check")


class TestClassDemoInstance:
    """
    Demonstrate that pytest creates a fresh class instance for each test method.

    Demonstra que o pytest cria uma nova instância isolada da classe para cada método de teste.
    """

    value = 0

    def test_one_mutates_instance_attribute(self) -> None:
        """
        Mutate self.value inside test_one without leaking state to other tests.

        Altera self.value em test_one sem vazar estado para os outros testes.
        """
        self.value = 1
        assert self.value == 1

    def test_two_receives_clean_instance(self) -> None:
        """
        Confirm that test_two sees the original class attribute value (0).

        Confirma que test_two enxerga o valor original do atributo de classe (0).
        """
        assert self.value == 0


def test_float_sum_approx() -> None:
    """
    Compare floating-point arithmetic safely using pytest.approx().

    Compara aritmética de ponto flutuante de forma segura usando pytest.approx().
    """
    assert (0.1 + 0.2) == pytest.approx(0.3)


def test_temporary_directory_fixture(tmp_path: Path) -> None:
    """
    Use the built-in tmp_path fixture to write and read an isolated temporary file.

    Usa a fixture embutida tmp_path para gravar e ler um arquivo temporário isolado.
    """
    sample_file = tmp_path / "hello.txt"
    sample_file.write_text("pytest tmp_path works", encoding="utf-8")

    assert tmp_path.exists()
    assert sample_file.read_text(encoding="utf-8") == "pytest tmp_path works"
