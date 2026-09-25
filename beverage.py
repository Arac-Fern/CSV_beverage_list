# Aracely F
# CIS 226
# Sept 21, 2026
"""Beverage Module"""

# First party imports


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

    def __init__(self):
        """Constructor"""
        self.beverages = []

    def __str__(self):
        """String method"""
        # Starts the string
        beverages_str = ""
        # Counter for while function
        i = 0
        while i < len(self.beverages):
            # Adds each beverage to beverages_str
            beverages_str = beverages_str + f"{self.beverages[i]}\n"
            # Increases counter
            i = i + 1

        return beverages_str

    # Methods
    def add_beverage(self, parts):  # FIX ME!!!
        """Add beverage to Beverage_collection"""
        self.beverages.append(Beverage(parts[0], parts[1], parts[2], parts[3], parts[4]))

    def search_beverage(self, beverage_list):  # FIX ME!!!
        """Search for beverage in Beverage_collection"""
