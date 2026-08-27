""" Calculates the employee's salary after a 15% raise """

salary = float(input('Enter the employee salary $: '))

raise_amount = salary * 0.15

print(f'The employee salary was $ {salary} and was adjusted to $ {(salary + raise_amount):.2f}')
