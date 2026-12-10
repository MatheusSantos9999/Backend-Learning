/**
 * Demonstrate defining and calling a helper function that adds two integers.
 *
 * Demonstra a definição e a chamada de uma função auxiliar que soma dois inteiros.
 */

#include <iostream>

/**
 * Return the sum of two integer values.
 *
 * Retorna a soma de dois valores inteiros.
 */
int sumNumbers(int x, int y)
{
    int c{};

    c = x + y;

    return c;
}

/**
 * Entry point that reads two numbers and prints their sum using sumNumbers().
 *
 * Ponto de entrada que lê dois números e imprime a soma usando sumNumbers().
 */
int main()
{
    int x{};
    int y{};
    int result{};

    std::cout << "Input a number: ";
    std::cin >> x;

    std::cout << "Input a second number: ";
    std::cin >> y;

    result = sumNumbers(x, y);

    std::cout << "The sum of " << x << " and " << y << " is " << result << '\n';

    return 0;
}
