"""
Entry point demonstrating type-based method overloading with Analyzer.

Ponto de entrada que demonstra sobrecarga de métodos baseada em tipo com Analyzer.
"""

from polymorphism_overloading_01 import Analyzer


def main():
    """
    Creates an Analyzer instance and analyzes a floating-point value.

    Cria uma instância de Analyzer e analisa um valor de ponto flutuante.
    """
    x = Analyzer()
    x.analyzer(8.5)


if __name__ == "__main__":
    main()
