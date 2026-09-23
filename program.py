# Aracely F
# CIS 226
# Sept 21, 2026
"""Program code"""

# First party imports
from beverage import Beverage
from user_interface import UserInterface
# from beverage import BeverageCollection


def main(*args):
    """Method to run program"""
    # Make new instance of UserInterface
    ui = UserInterface()

    # make new instance of beverage
    my_beverage = Beverage("n/a", "n/a", "n/a", 0.00, False)

    # Get user input
    selection = ui.print_menu_get_selection()

    while selection != ui.MAX_MENU_CHOICES:
        """Run program until 5 is input"""
        if selection == 1:  # FIX ME!!!
            """Load file"""
        if selection == 2:  # FIX ME!!!
            """Print beverage list"""
        if selection == 3:  # FIX ME!!!
            """Search for beverage"""
        if selection == 4:  # FIX ME!!!
            """Add new beverage"""

        # Re-get user input
        selection = ui.print_menu_get_selection()
