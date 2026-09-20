"""Program code"""

# First party imports
from beverage import Beverage


def main(*args):
    """Method to run program"""
    # Make new instance of beverage
    my_beverage = Beverage(None, None, None, None, None)

    my_beverage.beverage_id = "n/a"
    my_beverage.name = "n/a"
    my_beverage.pack = "n/a"
    my_beverage.price = 0.00
    my_beverage.active = False

    print(my_beverage)
