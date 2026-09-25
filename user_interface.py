# Aracely F
# CIS 226
# Sept 21, 2026
"""User_interface Module"""

# First party imports
from beverage import Beverage, BeverageCollection


class UserInterface:
    """Class to handle the screen's inputs and outputs for the program"""

    # Menu choices constant
    MAX_MENU_CHOICES = 5

    # No constructor needed but possible.

    def print_menu_get_selection(self):
        """Print menu and get user input"""

        # Print menu
        self.__print_menu()
        self.__print_prompt()

        # Get user menu selection
        selection = input()

        # Verify user selection
        while not self.__verify_menu_selection(selection):
            # Print error message
            self.__print_input_error()
            # Re-print menu
            self.__print_menu()
            self.__print_prompt()
            # Re-get user menu selection
            selection = input()

        # Return user selection as an int value
        return int(selection)

    def file_error_message(self, error_type):
        """Message for file errors"""
        print(f"ERROR: Unexpected file error: {error_type}")
        print("Should not show up for this assignment.")
        print()

    def load_file_message(self):
        """Print load file message"""
        print("Loading file...")
        print()

    def finish_load_message(self):
        """Print finished loading file message"""
        print("File loaded.")
        print()

    def double_load_message(self):
        """Print message when trying to load file again"""
        print("File already loaded.")
        print()

    def print_list(self):
        """Print out list"""
        print("Printing out list...")
        print()
        print(f"{'|ID|':<7}{'|Beverage Name|':<50}{'|Pack|':<14}{'|Price|':<10}{'|Active|':<6}")

    def get_beverage_id(self):
        """Get beverage id for search"""
        # Prints prompt
        print("What is the beverage id? (ids are 5 characters)")
        self.__print_prompt()
        # Get beverage id from user
        beverage_id = input().strip()

        while not self.__verify_beverage_id(beverage_id):
            # Print error message
            self.__print_input_error()
            # Re-print prompt
            print("What is the beverage id? (ids are 5 characters)")
            self.__print_prompt()
            # Re-get beverage id from user
            beverage_id = input().strip()

        return beverage_id

    def search_message(self):
        """Print search message"""
        print("Looking for beverage...")
        print()

    def found_beverage_message(self, message):
        """Print message from search result"""
        print(message)
        print()

    def get_beverage_details(self, beverage_collection):
        """Get details for a new beverage"""
        parts = ["n/a", "n/a", "n/a", 0.00, False]

        parts[0] = self.get_beverage_id()
        parts[1] = self.__get_beverage_name()
        parts[2] = self.__get_beverage_pack()
        parts[3] = self.__get_beverage_price()
        parts[4] = self.__get_beverage_active()

        beverage_collection.add_beverage(parts)

    def add_beverage_message(self):
        """Print message when beverage has been added."""
        print("Your new beverage has been added.")
        print()

    def __print_menu(self):
        """Print menu to user"""
        print("=================================================")
        print(" What would you like to do?")
        print(" 1. Load list")
        print(" 2. Print list")
        print(" 3. Search list")
        print(" 4. Add new beverage")
        print(" 5. Exit")
        print()

    def __print_prompt(self):
        """Print prompt for user"""
        print("> ", end="")

    def __verify_menu_selection(self, selection):
        """Verify menu selection"""
        # Set return value
        return_value = False

        try:
            # Change choice into an int value
            choice = int(selection)

            # If choice is between 0 and max menu choices, return value is true.
            if choice > 0 and choice <= self.MAX_MENU_CHOICES:
                return_value = True
        # Value error exception return value stays False
        except ValueError:
            return_value = False

        # Return the return value
        return return_value

    def __verify_beverage_id(self, beverage_id):
        """Verify beverage id"""
        # Set return value
        return_value = False

        # If beverage_id is 5 characters long, return value is true.
        if len(beverage_id) == 5:
            return_value = True
        # Return value stays False.
        else:
            return_value = False

        # Return the return value
        return return_value

    def __get_beverage_name(self):
        """Get beverage name from user"""
        print("What is the beverage name?")
        self.__print_prompt()
        beverage_name = input()

        return beverage_name

    def __get_beverage_pack(self):  # FIX ME!!!
        """Get beverage name from user"""
        # Prints prompt
        self.__pack_measure_menu()
        self.__print_prompt()
        # Get pack measurement from user
        selection = input()

        # Verify user selection
        while not self.__verify_menu_selection(selection):
            # Print error message
            self.__print_input_error()
            # Re-prints prompt
            self.__pack_measure_menu()
            self.__print_prompt()
            # Re-get pack measurement from user
            selection = input()

        # Sets pack's unit of measurement
        pack_unit = self.__set_pack_unit(int(selection))

        # Print prompt
        print("What is the pack volume? (Enter integer or float)")
        self.__print_prompt()
        # Get user input
        pack_measure = input()

        while not self.__verify_pack_num(pack_measure):
            # Print error message
            self.__print_input_error()
            # Re-print prompt
            print("What is the pack volume? (Enter integer or float)")
            self.__print_prompt()
            # Get user input
            pack_measure = input()

        return f"{pack_measure}{pack_unit}"

    def __get_beverage_price(self):  # FIX ME!!!
        """Get beverage name from user"""
        # Print prompt
        print("What is the beverage price? (Enter integer)")
        self.__print_prompt()
        # Get user input
        beverage_price = input()

        while not self.__verify_float(beverage_price):
            # Print error message
            self.__print_input_error()
            # Re-print prompt
            print("What is the beverage price? (Enter integer)")
            self.__print_prompt()
            # Re-get user input
            beverage_price = input()

        return beverage_price

    def __get_beverage_active(self):  # FIX ME!!!
        """Get beverage name from user"""
        # Print prompt
        print("What is the beverage active status? (Enter True or False)")
        self.__print_prompt()
        # Get user input
        beverage_active = input().strip()

        while not self.__verify_bool(beverage_active):
            # Print error message
            self.__print_input_error()
            # Print prompt
            print("What is the beverage active status? (Enter True or False)")
            self.__print_prompt()
            # Get user input
            beverage_active = input().strip()

        return beverage_active

    def __pack_measure_menu(self):
        """Prints options for pack measurements"""
        print("What is the beverage pack measurement?")
        print("1. oz")
        print("2. ml")
        print("3. lit")
        print("4. bbl")
        print("5. gal")
        print()

    def __set_pack_unit(self, selection):
        """Set pack unit of measure based on input"""
        pack_unit = "fill"

        if selection == 1:
            pack_unit = "oz."
        elif selection == 2:
            pack_unit = "ml"
        elif selection == 3:
            pack_unit = "lit"
        elif selection == 4:
            pack_unit = "bbl"
        elif selection == 5:
            pack_unit = "gal"

        return pack_unit

    def __verify_pack_num(self, num):
        """Verifies that num is a number"""
        # Return value
        return_val = False

        # Split paths if num is a float or an integer
        if "." in num:
            # Try to turn num into a positive float. Return val becomes true.
            try:
                num = abs(float(num))
                return_val = True
            except ValueError:
                self.__print_input_error
        else:
            # Try to turn num into a positive integer. Return val becomes true.
            try:
                num = abs(int(num))
                return_val = True
            except ValueError:
                self.__print_input_error

        return return_val

    def __verify_float(self, num):
        """Verify float for price"""
        # Return value
        return_val = False

        # Try to turn num into a positive float. Return val becomes True.
        try:
            num = abs(float(num))
            return_val = True
        except ValueError:
            self.__print_input_error()

        return return_val

    def __verify_bool(self, active_bool):
        """Verify input boolean"""
        # return value
        return_val = False

        # Checks that input is either true or false. return value become true.
        if active_bool.lower() == "false":
            active_bool = False
            return_val = True
        elif active_bool.lower() == "true":
            active_bool = True
            return_val = True
        else:
            self.__print_input_error()

        return return_val

    def __print_input_error(self):
        """Prints error message for invalid user input"""
        print("ERROR: Invalid input option given.")
        print("Please enter a valid option.")
        print()
