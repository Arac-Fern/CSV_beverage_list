# Aracely F
# CIS 226
# Sept 21, 2026
"""User_interface Module"""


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

        # Return user selection as ans int value
        return int(selection)

    def file_error_message(self, error_type):
        """Message for file errors"""
        print(f"ERROR: Unexpected file error: {error_type}")
        print("Should not show up for this assignment.")
        print()

    def load_file_message(self):
        """Print load file message"""
        print("Loading file.")
        print()

    def double_load_message(self):
        """Print message when trying to load file again"""
        print("File already loaded.")
        print()

    def __print_menu(self):
        """Print menu to user"""
        print("What would you like to do?")
        print("1. Load list")
        print("2. Print list")
        print("3. Search list")
        print("4. Add new beverage")
        print("5. Exit")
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

    def __print_input_error(self):
        """Prints error message for invalid user input"""
        print("ERROR: Invalid input option given.")
        print("Please enter a valid option.")
        print()
