from class_override_exemple import *

def main():
    person1 = Mother('Jaciara')
    person2 = Son('Matheus')
    person3 = Daughter('Geovanna')

    person1.do_flan()
    person1.fry_coxinha()

    person2.do_flan()
    person2.fry_coxinha()

    person3.do_flan()
    person3.fry_coxinha()

    

if __name__ == "__main__":
    main()