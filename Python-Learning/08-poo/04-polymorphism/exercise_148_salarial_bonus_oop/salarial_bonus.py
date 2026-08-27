from abc import ABC

class Employee(ABC):
    def __init__(self, name:str = None, salary:float|int = 0):
        self.name = None
        self.__salary = 0

        self.verified_name = name
        self.salary = salary


    def calculate_bonus(self):
        bonus = self.__salary * 0.05
        return(f'{self.name} earns $ {self.__salary:,.2f}, and his bonus is $ {bonus:,.2f}')

    @property
    def verified_name(self):
        return self.name

    @verified_name.setter
    def verified_name(self, name:str):

        if name.isalpha():
            if len(name) > 1:
                self.name = name
            else:
                raise ValueError('Invalid Name')
        else:
            raise ValueError('Invalid Name')

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value:float|int):
        if isinstance(value, float|int):
            if value >= self.__salary:
                self.__salary = value
            else:
                raise ValueError('You cannot set a salary lower than the previous one')
        else:
            raise ValueError('Invalid value for a salary')


class Manager(Employee):

    def __init__(self, name:str = None, salary:float|int = 0):
        super().__init__(name, salary)
       
    def calculate_bonus(self):
        bonus = self.salary * 0.15
        return bonus

    def __str__(self):
        bonus = self.calculate_bonus()
        return(f'{self.name} is {self.__class__.__name__} and earns $ {self.salary:,.2f}, and his bonus is $ {bonus:,.2f}')


class Designer(Employee):
    def __init__(self, name:str = None, salary:float|int = 0):
        super().__init__(name, salary)

    def calculate_bonus(self):
        bonus = self.salary * 0.10
        return bonus
    
    def __str__(self):
        bonus = self.calculate_bonus()
        return(f'{self.name} is {self.__class__.__name__} and earns $ {self.salary:,.2f}, and his bonus is $ {bonus:,.2f}')
  

class Developer(Employee):
    def __init__(self, name:str = None, salary:float|int = 0):
        super().__init__(name, salary)
     
    def calculate_bonus(self):
        bonus = self.salary * 0.08
        return bonus

    def __str__(self):
        bonus = self.calculate_bonus()
        return(f'{self.name} is {self.__class__.__name__} and earns $ {self.salary:,.2f}, and his bonus is $ {bonus:,.2f}')
    
   