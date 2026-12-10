/**
 * Demonstrate nested function calls by doubling a user-provided integer once and twice.
 *
 * Demonstra chamadas aninhadas de funções dobrando um inteiro fornecido pelo usuário uma e duas vezes.
 */

#include <iostream>

/**
 * Return double the value of the given integer.
 *
 * Retorna o dobro do valor do inteiro informado.
 */
int doubled(int x)
{
    return x * 2;
}

/**
 * Entry point that reads an integer and displays its double and quadruple values.
 *
 * Ponto de entrada que lê um inteiro e exibe o seu dobro e o dobro do dobro.
 */
int main()
{
    int x{};

    std::cout << "Please input a number: ";
    std::cin >> x;

    std::cout << "The double is: " << doubled(x) << '\n';
    std::cout << "The double of the double is: " << doubled(doubled(x)) << '\n';

    return 0;
}
