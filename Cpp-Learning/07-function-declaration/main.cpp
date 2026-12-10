/**
 * Demonstrate forward function declarations in C++ before defining the function body.
 *
 * Demonstra declarações antecipadas de funções em C++ antes de definir o corpo da função.
 */

#include <iostream>

// Forward declaration of sum()
int sum(int a, int b);

/**
 * Entry point that reads two integers and prints their sum via the forward-declared function.
 *
 * Ponto de entrada que lê dois inteiros e imprime a soma usando a função declarada antecipadamente.
 */
int main()
{
    std::cout << "Input a number: ";
    int a{};
    std::cin >> a;

    std::cout << "Input a second number: ";
    int b{};
    std::cin >> b;

    std::cout << "The sum is: " << sum(a, b) << '\n';

    return 0;
}

/**
 * Return the sum of two integers.
 *
 * Retorna a soma de dois inteiros.
 */
int sum(int a, int b)
{
    return a + b;
}
