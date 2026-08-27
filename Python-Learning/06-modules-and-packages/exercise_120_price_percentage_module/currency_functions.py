""" Provides utility functions to increase, decrease, double and halve a price"""

def increase(percentage, price):
   
   """
    Calculates and returns the percentage increase of a value.

    Args:
      percentage (int): The percentage of the increase.
      price (float): The original value.
    
    Returns:
      float: The increased value
   """

   new_percentage = percentage/100
   increased_amount = price * new_percentage
   increased_price = price + increased_amount
   return increased_price

def decrease(percentage, price):
    """
    Calculates and returns the percentage decrease of a value.

    Args:
        percentage (int): The percentage of the decrease.
        price (float): The original value.

    Returns:
        float: The decreased value.
    """
    new_percentage = percentage/100
    decrease_amount = price * new_percentage
    decrease_price = price - decrease_amount
    return decrease_price

def double(price):
    """
    Calculates and returns double the value.

    Args:
        price (float): The value entered by the user.
    
    Returns:
        float: The doubled value.
    """
    return price * 2

def half(price):
    """
    Calculates and returns half of a value.

    Args:
        price (float): The value entered by the user.
    
    Returns:
        float: Half of the value.
    """
    return price/2