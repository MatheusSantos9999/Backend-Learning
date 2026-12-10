"""
Displays a counter with default initial values or a custom range based on user input.

Exibe um contador com valores iniciais padrão ou um intervalo personalizado com base na entrada do usuário.
"""


def counter(a, b, c):
    """
    Displays a counter, either the default initial counts or a custom range based on the parameters.

    Exibe um contador, seja com as contagens iniciais padrão ou com um intervalo personalizado com base nos parâmetros.

    Args:
        a (int): The starting value of the count.
        b (int): The ending value of the count.
        c (int): The step used to increment or decrement the count.

    Returns:
        None
    """
    if a == 0 and b == 0 and c == 0:


        print('Count from 1 to 10, step by 1')
        
        for i in range(1,10+1):
            
        
            print(f'{i}', end = " ")
        print()
       

        print('Count from 10 to 0, step by 2')

        
        for j in range(10, 0 - 2, -2):
            
        
            print(f'{j}', end = " ")
        print()


    print('\nNow it\'s your turn to customize the count: ')
    if a > b:

        for k in range(a - 1, b - c , c - (c * 2)):
            print(f'{k}', end=" ")
    
    if a < b:

        for k in range(a - 1, b + c , c):
            print(f'{k}', end=" ")



    
start = end = step = 0

counter(start, end, step)

start = int(input('Enter the counter start: '))
end = int(input('Enter the counter end: '))
step = int(input('Enter the counter step: '))
converted_step = abs(step)


start += 1



counter(start, end, converted_step)


    





