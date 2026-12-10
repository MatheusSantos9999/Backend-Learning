/**
 * Demonstrate C++ variable initialization forms, assignment, and the [[maybe_unused]] attribute.
 *
 * Demonstra formas de inicialização de variáveis em C++, atribuição e o atributo [[maybe_unused]].
 */

#include <iostream>

/**
 * Entry point that initializes variables, computes a sum, and prints selected values.
 *
 * Ponto de entrada que inicializa variáveis, calcula uma soma e imprime valores selecionados.
 */
int main()
{
    /*
    int a; // default-initialization (no initializer)

    // Traditional initialization forms:
    int b = 5; // copy-initialization (initial value after equals sign)
    int c(6);  // direct-initialization (initial value in parentheses)

    // Modern initialization forms (preferred):
    int d{ 7 }; // direct-list-initialization (initial value in braces)
    int e{};    // value-initialization (empty braces; zero-initialization to value 0)
    */
    int a{ 5 };
    int x;
    int y;
    int z;

    [[maybe_unused]] double pi{ 3.14159 };     // Don't complain if pi is unused
    [[maybe_unused]] double gravity{ 9.8 };    // Don't complain if gravity is unused
    [[maybe_unused]] double phi{ 1.61803 };    // Don't complain if phi is unused

    x = 5;
    y = 2;
    z = x + y + a;

    std::cout << z << '\n';
    std::cout << pi << '\n';
    std::cout << phi << '\n';

    return 0;
}
