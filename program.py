# Aracely F
# CIS 226
# Sept 21, 2026
"""Program code"""

# Standard library imports
import os

# First party imports
from beverage import Beverage, BeverageCollection
from user_interface import UserInterface
from utils import CSVProcessor


def main(*args):
    """Method to run program"""
    # Clear screen
    os.system("clear")
    # Make new instance of UserInterface
    ui = UserInterface()
    # Make an instance of CSV Processor
    csv_processor = CSVProcessor()
    # Make new instance of beverage collection
    my_beverage_collection = BeverageCollection()

    # File path
    csv_file_path = "datafiles/beverage_list.csv"

    # Get user input
    selection = ui.print_menu_get_selection()

    # Set condition to load file
    file_loaded = False

    while selection != ui.MAX_MENU_CHOICES:
        """Run program until 5 is input"""
        if selection == 1:
            """Load file"""
            # Check to load file only once
            if file_loaded is False:
                try:
                    # UI message
                    ui.load_file_message()
                    # try to load csv file to my_beverage_collection
                    csv_processor.import_csv(csv_file_path, my_beverage_collection)
                    # UI message
                    ui.finish_load_message()
                    # Makes it so that the file can't be loaded again.
                    file_loaded = True
                except FileNotFoundError:
                    # File not found error. Should not be used.
                    ui.file_error_message("FNF")
                except EOFError:
                    # Empty file error. Should not be used.
                    ui.file_error_message("EOF")
            else:
                # UI message
                ui.double_load_message()
        elif selection == 2:
            """Print beverage list"""
            ui.print_list()
            print(my_beverage_collection)
        elif selection == 3:  # FIX ME!!!
            """Search for beverage"""
            # Get beverage id for search
            beverage_id = ui.get_beverage_id()
            # UI message
            ui.search_message()
            # Search for beverage and return result
            found_message = my_beverage_collection.search_beverage(beverage_id)
            # Prints results
            ui.found_beverage_message(found_message)
        elif selection == 4:  # FIX ME!!!
            """Add new beverage"""
            # Make new instance of beverage
            new_beverage = ["fill", "fill", "fill", 0.00, False]

            # Ask for beverage details
            # ui.get_beverage_details(new_beverage)
            # Add new beverage to beverage collection
            my_beverage_collection.add_beverage(new_beverage)
            print("beverage added.")

        # Re-get user input
        selection = ui.print_menu_get_selection()
