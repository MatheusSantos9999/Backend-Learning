from polimorfismo_overloading_02 import *

def main():
    c1 = Wallet(100)
    c2 = Wallet(1050)
    

    c1 += 1000
    c1 -= 50
    
    if (c1 == c2):
        print('you have the same wallet balance')
    else:
        print('The wallet balance is different')

    if (c1 < c2):
        print('The second wallet have more money than the first')
    elif (c1 > c2):
        print('The first wallet have more money than the second')
    else:
        pass
    
    print(c1)

if __name__ == "__main__":
    main()