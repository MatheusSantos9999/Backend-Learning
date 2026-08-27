""" Calculates how many bills of each denomination are needed to dispense a requested amount """

bills50 = 0
bills20 = 0
bills10 = 0
bills1 = 0


while True:

   
    amount = int(input('\nEnter the amount to withdraw: $ '))

    bills50 = amount // 50
    remainder = amount % 50

    bills20 = remainder // 20
    remainder = remainder % 20

    bills10 = remainder // 10
    remainder = remainder % 10

    bills1 = remainder

    
    keep_going = input('\nIf you want to keep withdrawing enter [S], if you want to stop [N]: ').lower()[0]

    if keep_going == 'n':
        break


print(f'There will be a total of {bills50} $50 bills, {bills20} $20 bills, {bills10} $10 bills and {bills1} $1 bills')

