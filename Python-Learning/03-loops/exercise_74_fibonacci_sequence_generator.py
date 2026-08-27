""" Generates and displays a Fibonacci sequence with the length entered by the user """

number = int(input('Enter the length of the sequence: '))

a = 0
b = 1
counter = 0


while counter < number :

    print(a,end="")

    counter += 1

    if counter < number:
        print(" → ", end="")

        a, b = b, a + b

     
                                                                                                           