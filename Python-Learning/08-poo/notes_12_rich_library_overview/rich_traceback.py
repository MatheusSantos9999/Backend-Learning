#from rich.traceback import Traceback
from rich.traceback import install
install()

def division (x, y):
    d = x/y
    return d

value = division(50,0)

print(value)

