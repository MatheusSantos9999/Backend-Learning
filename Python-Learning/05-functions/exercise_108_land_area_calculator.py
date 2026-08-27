""" Calculates the area of a piece of land based on its width and length """

def area(w, l):
    """
    Calculates and displays the area of a piece of land.

    Args:
        w (float): The width of the land.
        l (float): The length of the land.
    
    Returns:
        None
    """


    a = w * l
    print(f' the land is {w:.2f}x{l:.2f}')
    print(f'\nThe land area is {a:.2f} square meters')

v1 = float(input('\nEnter the land width: '))
v2 = float(input('\nEnter the land length: '))

area(v1,v2)