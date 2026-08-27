from open_duck_typing import *

def main():

    a = Door()
    b = Enteurneprise()
    c = Egg()
    d = Rock()

    try_open(a)
    try_open(b)
    try_open(c)
    try_open(d)

if __name__ == "__main__":
    main()