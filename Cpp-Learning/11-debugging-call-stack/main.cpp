/**
 * Demonstrate nested function calls for inspecting the call stack in a debugger.
 *
 * Demonstra chamadas de funções aninhadas para inspecionar a pilha de chamadas (call stack) no depurador.
 */

#include <iostream>

/**
 * Print a trace message indicating that a() was called.
 *
 * Imprime uma mensagem de rastreamento indicando que a() foi chamada.
 */
void a()
{
    std::cout << "a() called\n";
}

/**
 * Print a trace message for b() and then invoke a().
 *
 * Imprime uma mensagem de rastreamento para b() e em seguida chama a().
 */
void b()
{
    std::cout << "b() called\n";
    a();
}

/**
 * Entry point that calls a() directly and then calls b().
 *
 * Ponto de entrada que chama a() diretamente e depois chama b().
 */
int main()
{
    a();
    b();

    return 0;
}
