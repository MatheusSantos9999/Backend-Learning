"""
Entry point demonstrating styled console messages using the Message hierarchy.

Ponto de entrada que demonstra mensagens estilizadas no console usando a hierarquia Message.
"""

from messages import Message, Warning, Error


def main():
    """
    Creates and displays a sample notice message.

    Cria e exibe uma mensagem de aviso de exemplo.
    """
    Message('Hello').show()


if __name__ == "__main__":
    main()
