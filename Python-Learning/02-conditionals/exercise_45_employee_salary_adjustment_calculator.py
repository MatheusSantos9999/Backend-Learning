""" Calculates the employee's salary adjustment: 10% if above $1250.00, otherwise 15% """

employee_salary = float(input('\n Enter the employee salary in $: '))


if employee_salary > 1250.00:
    salary_adjustment = employee_salary + (employee_salary * 0.10)
    print(f'With the salary adjustment, the salary went to $ {salary_adjustment:.2f}')

else:
    salary_adjustment = employee_salary + (employee_salary * 0.15)
    print(f'With the salary adjustment, the salary went to $ {salary_adjustment:.2f}')