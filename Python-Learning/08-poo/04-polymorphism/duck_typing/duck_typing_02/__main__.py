from double_number import *

def main():
    a = Number(200)
    b = Text('Grasshoper')
    c = List([1,2,3])
    d = Paper()
    e = House()

    list_objects = [a, b, c, d, e]

    for obj in list_objects:

        if obj != d:
            try_doubling(obj)
            
        print(obj)

if __name__ == "__main__":
    main()