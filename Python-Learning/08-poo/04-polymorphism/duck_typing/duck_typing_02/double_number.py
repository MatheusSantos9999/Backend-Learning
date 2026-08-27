class Number:

    def __init__(self, value: int|float = 0):
        self.value = value

    def double(self):
        self.value *= 2

    def __str__(self):
        return f'i have the value {self.value} within the number'

class Text:

    def __init__(self, txt:str = ''):
        self.txt = txt

    def double(self):
        self.txt = self.txt + " " + self.txt

    def __str__(self):
        return f"i have the text '{self.txt}' within the text"

class List:

    def __init__(self, lst: list = []):
        self.lst = lst

    def double(self):
        self.lst += self.lst

    def __str__(self):
        return f'i have the items {self.lst} within the list'

class Paper:

    def __init__(self):
        self.folded = False

    def double(self):
        self.folded = True

    def __str__(self):
        return f"The paper is {'new' if not self.folded else 'folded'}"

class House:

    def __init__(self):
        pass

    def __str__(self):
        return f'Happy House'


# DUCK TYPING

def try_doubling(obj):
    try:
        obj.double()
    except:
        return f'I had difficulty doubling {obj.__class__.__name__}'

