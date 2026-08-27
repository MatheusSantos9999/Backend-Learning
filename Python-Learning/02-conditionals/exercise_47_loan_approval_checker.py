""" Checks whether a loan is approved based on the monthly payment vs 30% of the buyer's salary """

house_price = float(input('\n Enter the price of the house you want to buy: $ '))
buyer_salary = float(input('\n Enter your salary: $ '))
payment_years = int(input('\n Enter how many years you will pay: '))


monthly_payment = house_price/(payment_years * 12)


if monthly_payment > (buyer_salary * 0.30):
    print('Loan denied')
else:
    print('Loan approved')

