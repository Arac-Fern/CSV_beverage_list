# Aracely F
# CIS 226
# Sept 21, 2026
"""Program code"""

# First party imports
from beverage import Beverage
from user_interface import UserInterface
from utils import CSVProcessor
# from beverage import BeverageCollection


def main(*args):
    """Method to run program"""
    # Make new instance of UserInterface
    ui = UserInterface()
    # Make an instance of CSV Processor
    csv_processor = CSVProcessor()
    # Make new instance of beverage
    my_beverage = Beverage("n/a", "n/a", "n/a", 0.00, False)
    # Make new instance of beverage collection
    # my_beverage_collection = beverageCollection()

    # File path
    file_path = "beverage_list.csv"

    # Get user input
    selection = ui.print_menu_get_selection()

    while selection != ui.MAX_MENU_CHOICES:
        """Run program until 5 is input"""
        if selection == 1:  # FIX ME!!!
            """Load file"""
            # Make beverage_list
            beverage_list = []

            try:
                # try to load csv file to beverage_list
                csv_processor.import_csv(file_path, beverage_list)
            except FileNotFoundError:
                # File not found error. Should not be used.
                ui.file_error_message("FNF")
            except EOFError:
                # Empty file error. Should not be used.
                ui.file_error_message("EOF")
        if selection == 2:  # FIX ME!!!
            """Print beverage list"""
            print("test line 2")
        if selection == 3:  # FIX ME!!!
            """Search for beverage"""
            # my_beverage_collection.search_beverage()
            print("test line 3")
        if selection == 4:  # FIX ME!!!
            """Add new beverage"""
            # my_beverage_collection.add_beverage()
            print("test line 4")

        # Re-get user input
        selection = ui.print_menu_get_selection()
