/**
 * Simple introductory two-number calculator demonstrating modular helper functions.
 *
 * Calculadora simples introdutória de dois números demonstrando funções auxiliares modulares.
 */

#include <iostream>

/**
 * Prompt the user for an integer and return the entered value.
 *
 * Solicita um número inteiro ao usuário e retorna o valor digitado.
 */
int getNumber()
{
    std::cout << "Please input a number: ";
    int value{};
    std::cin >> value;
    return value;
}

/**
 * Prompt the user to select an arithmetic operator (+, -, *, or /).
 *
 * Solicita ao usuário que selecione um operador aritmético (+, -, * ou /).
 */
char getMathematicalOperation()
{
    std::cout << "Select the mathematical operation (+, -, *, /): ";
    char operation{};
    std::cin >> operation;
    return operation;
}

/**
 * Compute and display the result of applying the chosen arithmetic operation to two integers.
 *
 * Calcula e exibe o resultado de aplicar a operação aritmética escolhida a dois inteiros.
 */
void printResult(int x, char operation, int y)
{
    if (operation == '+')
        std::cout << x << " + " << y << " = " << (x + y) << '\n';
    else if (operation == '-')
        std::cout << x << " - " << y << " = " << (x - y) << '\n';
    else if (operation == '*')
        std::cout << x << " * " << y << " = " << (x * y) << '\n';
    else if (operation == '/')
    {
        if (y == 0)
            std::cout << "Error: Division by zero is not allowed.\n";
        else
            std::cout << x << " / " << y << " = " << (x / y) << '\n';
    }
    else
        std::cout << "Error: Invalid mathematical operation.\n";
}

/**
 * Entry point that reads two numbers and an operator, then prints the calculated result.
 *
 * Ponto de entrada que lê dois números e um operador, e então imprime o resultado calculado.
 */
int main()
{
    int firstNumber{ getNumber() };
    char operation{ getMathematicalOperation() };
    int secondNumber{ getNumber() };

    printResult(firstNumber, operation, secondNumber);

    return 0;
}
