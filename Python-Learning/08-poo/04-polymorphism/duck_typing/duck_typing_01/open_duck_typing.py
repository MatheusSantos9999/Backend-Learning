class Door:
    def open(self):
        print('Turn the doorknob and push/pull the door')

class Enteurneprise:
    def open(self):
        print('Go to the Entrepeneur Portal with all the documentation to open a CNPJ')

class Egg:
    def open(self):
        print('Crack the egg shell')

class Rock:
    pass

#Rcomendação do Python
#MÉTODO PYTHONICO POLIMORFICO DUCK TYPING

def try_open(obj):
    try:
        obj.open()
    except:
        print(f'problems found trying open the object type {obj.__class__.__name__}')