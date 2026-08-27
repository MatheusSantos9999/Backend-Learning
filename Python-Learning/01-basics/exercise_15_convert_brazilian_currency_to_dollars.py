""" Converts an amount in Brazilian reais into dollars """

number = float(input('Enter how many Brazilian reais you have in your wallet: '))


print(f'You have R$ {number:.2f} in your wallet and you can convert it to $ {(number/5.20):.2f}')
