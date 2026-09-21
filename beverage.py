# Aracely F
# CIS 226
# Sept 21, 2026
# """Beverage Module"""


class Beverage:
    """Class to load individual beverages"""

    # Constructor
    def __init__(self, beverage_id, name, pack, price, active):
        """Constructor"""
        self.beverage_id = beverage_id
        self.name = name
        self.pack = pack
        self.price = price
        self.active = active

    # String method
    def __str__(self):
        """String Method"""
        return f"{self.beverage_id} {self.name} {self.pack} {self.price} {self.active}"

    # Properties
    @property
    def formatted_price(self):
        """Property for beverage price formatted as currency"""
        return self.__format_decimal(self.price)

    # Methods
    def __format_decimal(self, value):
        """Format decimal to 2 decimal places"""
        return f"${value:.2f}"


class BeverageCollection:
    """Class to hold all instances of Beverage"""

    # Constructor
    def __init__(self, __beverages):
        """Constructor"""
        self.__beverages = __beverages

    # String method
    def __str__(self):
        """String Method"""
        return f"{self.__beverages}"

    # Methods
    def add():  # FIX ME!!!
        """Add beverage to Beverage_collection"""
        return

    def search():  # FIX ME!!!
        """Search for a beverage within Beverage_collection"""
        return
