from animal_class import *

def main():
    a = Dog('Bandit')
    b = Cat('Mouse')
    c = Duck('Quack')
    d = Chicken('Little')
    e = Spitz('Joao')
    f = Pitbull('Kio')

    a.make_sound()
    b.make_sound()
    c.make_sound()
    d.make_sound()
    e.make_sound()
    f.make_sound()

if __name__ == "__main__":
    main()