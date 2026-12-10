"""
Entry point demonstrating polymorphic payment confirmation.

Ponto de entrada que demonstra a confirmação polimórfica de pagamento.
"""

from payment import *


def main():
    """
    Confirms a sample credit payment using the polymorphic confirm_payment helper.

    Confirma um pagamento de exemplo no crédito usando a função polimórfica confirm_payment.
    """
    confirm_payment(Credit(), 1)


if __name__ == "__main__":
    main()
