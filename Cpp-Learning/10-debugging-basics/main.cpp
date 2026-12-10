/**
 * Minimal program for practicing debugger stepping, breakpoints, and variable inspection.
 *
 * Programa mínimo para praticar execução passo a passo, breakpoints e inspeção de variáveis no depurador.
 */

#include <iostream>

/**
 * Print an integer value followed by a newline.
 *
 * Imprime um valor inteiro seguido de uma quebra de linha.
 */
void printValue(int value)
{
    std::cout << value << '\n';
}

/**
 * Entry point that invokes printValue() sequentially with sample integers.
 *
 * Ponto de entrada que chama printValue() sequencialmente com inteiros de exemplo.
 */
int main()
{
    printValue(5);
    printValue(6);
    printValue(7);

    return 0;
}
