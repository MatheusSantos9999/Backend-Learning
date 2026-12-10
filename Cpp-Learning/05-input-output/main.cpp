/**
 * Read two integers from user input and display their sum using std::cin and std::cout.
 *
 * Lê dois inteiros da entrada do usuário e exibe a soma usando std::cin e std::cout.
 */

#include <iostream>

/**
 * Entry point that prompts the user for two numbers and outputs their sum.
 *
 * Ponto de entrada que solicita dois números ao usuário e exibe a soma deles.
 */
int main()
{
    int x{};
    int y{};
    int z{};

    std::cout << "Please input the first number: \n";
    std::cin >> x;

    std::cout << "Please input the second number: \n";
    std::cin >> y;

    z = x + y;

    std::cout << "The sum of " << x << " and " << y << " is " << z << '\n';

    return 0;
}
