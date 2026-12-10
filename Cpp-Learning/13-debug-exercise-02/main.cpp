/**
 * Debugging exercise 02: read two integers and print their integer quotient.
 *
 * Exercício de depuração 02: lê dois inteiros e imprime o quociente inteiro deles.
 */

#include <iostream>

/**
 * Prompt the user for an integer and return the entered value.
 *
 * Solicita um número inteiro ao usuário e retorna o valor digitado.
 */
int readNumber(int x)
{
    std::cout << "Please enter a number: ";
    std::cin >> x;
    return x;
}

/**
 * Print the calculated quotient to standard output.
 *
 * Imprime o quociente calculado na saída padrão.
 */
void writeAnswer(int x)
{
    std::cout << "The quotient is: " << x << '\n';
}

/**
 * Entry point that reads two numbers and prints the result of integer division.
 *
 * Ponto de entrada que lê dois números e imprime o resultado da divisão inteira.
 */
int main()
{
    int x{};
    int y{};
    x = readNumber(x);
    y = readNumber(y);
    writeAnswer(x / y);

    return 0;
}
