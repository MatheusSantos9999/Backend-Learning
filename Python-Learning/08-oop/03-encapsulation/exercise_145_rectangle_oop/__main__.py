"""
Demonstrates the Rectangle class by setting its base and height, then displaying its measures.

Demonstra a classe Rectangle definindo sua base e altura, e então exibindo suas medidas.
"""

from rectangle import Rectangle


def main():
    rectangle = Rectangle()

    try:
        rectangle.base = 32
        rectangle.height = 16
    
    except Exception as e:
        print(f'An error of type: {type(e).__name__}: {e} has occurred')

    print(rectangle.measures)

if __name__ == "__main__":
    main()