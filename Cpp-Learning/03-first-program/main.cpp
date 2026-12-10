/**
 * Read two integers from standard input and print their product.
 *
 * Lê dois números inteiros da entrada padrão e imprime o produto deles.
 */

#include <iostream>

/**
 * Entry point that prompts for two numbers and displays their multiplication result.
 *
 * Ponto de entrada que solicita dois números e exibe o resultado da multiplicação.
 */
int main()
{
    int firstNumber{};
    int secondNumber{};
    int expressionValue{};

    std::cout << "Input the first number: ";
    std::cin >> firstNumber;

    std::cout << "Input the second number: ";
    std::cin >> secondNumber;

    expressionValue = firstNumber * secondNumber;

    std::cout << "The product of " << firstNumber << " and " << secondNumber << " is " << expressionValue << '\n';

    return 0;
}
