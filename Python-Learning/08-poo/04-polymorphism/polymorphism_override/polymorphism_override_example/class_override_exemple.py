class Mother:
    def __init__(self, name:str = 'Mother'):
        self.name = name

    def do_flan(self):
        print(f'{self.name} makes flan with condensed milk and syrup')

    def fry_coxinha(self):
        print(f'{self.name} deep-fry the coxinha in soybean oil')
    

class Daughter(Mother):
    def do_flan(self):
        print(f'{self.name} make pudding with powdered milk and Nutella')

class Son(Mother):
    def fry_coxinha(self):
        print(f'{self.name} Air-Fry Coxinha')