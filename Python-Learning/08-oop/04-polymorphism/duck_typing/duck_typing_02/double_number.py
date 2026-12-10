"""
Demonstrates duck typing by defining unrelated classes with a shared double() behavior and handling unsupported objects.

Demonstra duck typing definindo classes não relacionadas com um comportamento double() compartilhado e tratando objetos incompatíveis.
"""


class Number:
    """
    Represents a numeric wrapper whose value can be doubled.

    Representa um invólucro numérico cujo valor pode ser dobrado.
    """

    def __init__(self, value: int | float = 0):
        """
        Initializes the number with the given numeric value.

        Inicializa o número com o valor numérico fornecido.
        """
        self.value = value

    def double(self):
        """
        Multiplies the stored numeric value by two.

        Multiplica o valor numérico armazenado por dois.
        """
        self.value *= 2

    def __str__(self):
        """
        Returns a readable string representation of the stored number.

        Retorna uma representação em texto legível do número armazenado.
        """
        return f'I have the value {self.value} within the number'


class Text:
    """
    Represents a text wrapper whose content can be duplicated.

    Representa um invólucro de texto cujo conteúdo pode ser duplicado.
    """

    def __init__(self, txt: str = ''):
        """
        Initializes the text wrapper with the given string.

        Inicializa o invólucro de texto com a string fornecida.
        """
        self.txt = txt

    def double(self):
        """
        Duplicates the stored text separated by a space.

        Duplica o texto armazenado separado por um espaço.
        """
        self.txt = self.txt + " " + self.txt

    def __str__(self):
        """
        Returns a readable string representation of the stored text.

        Retorna uma representação em texto legível do texto armazenado.
        """
        return f"I have the text '{self.txt}' within the text"


class List:
    """
    Represents a list wrapper whose items can be duplicated.

    Representa um invólucro de lista cujos itens podem ser duplicados.
    """

    def __init__(self, lst: list | None = None):
        """
        Initializes the list wrapper with the provided list or an empty list.

        Inicializa o invólucro de lista com a lista fornecida ou uma lista vazia.
        """
        self.lst = lst if lst is not None else []

    def double(self):
        """
        Doubles the list by appending a copy of its current items to itself.

        Dobra a lista adicionando uma cópia dos seus itens atuais a si mesma.
        """
        self.lst += self.lst

    def __str__(self):
        """
        Returns a readable string representation of the stored list items.

        Retorna uma representação em texto legível dos itens armazenados na lista.
        """
        return f'I have the items {self.lst} within the list'


class Paper:
    """
    Represents a sheet of paper that can be folded using the double() method.

    Representa uma folha de papel que pode ser dobrada usando o método double().
    """

    def __init__(self):
        """
        Initializes a new unfolded sheet of paper.

        Inicializa uma folha de papel nova e desdobrada.
        """
        self.folded = False

    def double(self):
        """
        Marks the paper as folded.

        Marca o papel como dobrado.
        """
        self.folded = True

    def __str__(self):
        """
        Returns a string describing whether the paper is new or folded.

        Retorna uma string descrevendo se o papel está novo ou dobrado.
        """
        return f"The paper is {'new' if not self.folded else 'folded'}"


class House:
    """
    Represents a house, which does not implement the double() behavior.

    Representa uma casa, que não implementa o comportamento double().
    """

    def __init__(self):
        """
        Initializes a house instance.

        Inicializa uma instância de casa.
        """
        pass

    def __str__(self):
        """
        Returns a friendly label for the house.

        Retorna um rótulo amigável para a casa.
        """
        return 'Happy House'


# DUCK TYPING


def try_doubling(obj):
    """
    Attempts to call double() on any object, returning an error message if unsupported.

    Tenta chamar double() em qualquer objeto, retornando uma mensagem de erro caso não seja suportado.
    """
    try:
        obj.double()
    except Exception:
        return f'I had difficulty doubling {obj.__class__.__name__}'
