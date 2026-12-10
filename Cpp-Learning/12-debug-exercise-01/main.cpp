/**
 * Debugging exercise 01: read two integers and print their sum.
 *
 * Exercício de depuração 01: lê dois inteiros e imprime a soma deles.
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
 * Print the calculated sum to standard output.
 *
 * Imprime a soma calculada na saída padrão.
 */
void writeAnswer(int x)
{
    std::cout << "The sum is: " << x << '\n';
}

/**
 * Entry point that reads two numbers, computes their sum, and prints the answer.
 *
 * Ponto de entrada que lê dois números, calcula a soma e imprime a resposta.
 */
int main()
{
    int x{};
    int y{};
    x = readNumber(x);
    y = readNumber(y);
    int z{ x + y };
    writeAnswer(z);

    return 0;
}
