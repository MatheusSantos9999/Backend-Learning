"""
Demonstrates Python's recommended pythonic polymorphic approach: duck typing, using try/except instead of type checking.

Demonstra a abordagem polimórfica pythonica recomendada pelo Python: duck typing, usando try/except em vez de checagem de tipo.
"""


class Door:
    """
    Represents a door that can be opened by turning the doorknob.

    Representa uma porta que pode ser aberta girando a maçaneta.
    """

    def open(self):
        """
        Prints the instructions for opening a door.

        Exibe as instruções para abrir uma porta.
        """
        print('Turn the doorknob and push/pull the door')


class Enterprise:
    """
    Represents a business enterprise that is "opened" through official registration.

    Representa uma empresa que é "aberta" através de registro oficial.
    """

    def open(self):
        """
        Prints the instructions for registering and opening a business enterprise.

        Exibe as instruções para registrar e abrir uma empresa.
        """
        print('Go to the Entrepreneur Portal with all the documentation to open a CNPJ')


class Egg:
    """
    Represents an egg that can be opened by cracking its shell.

    Representa um ovo que pode ser aberto quebrando sua casca.
    """

    def open(self):
        """
        Prints the action of cracking an egg shell open.

        Exibe a ação de quebrar a casca do ovo para abri-lo.
        """
        print('Crack the egg shell')


class Rock:
    """
    Represents a rock, which has no way of being "opened".

    Representa uma pedra, que não tem nenhuma forma de ser "aberta".
    """

    pass


# Python's recommendation
# PYTHONIC POLYMORPHIC DUCK TYPING METHOD


def try_open(obj):
    """
    Attempts to call the open() method on any object, regardless of its type, catching any failure.

    Tenta chamar o método open() em qualquer objeto, independente do seu tipo, capturando qualquer falha.
    """
    try:
        obj.open()
    except Exception:
        print(f'Problems found trying to open the object of type {obj.__class__.__name__}')
