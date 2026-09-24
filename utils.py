# Aracely F
# CIS 226
# Sept 24, 2026
"""Utils module"""

# First party imports
from beverage import Beverage


class CSVProcessor:
    """Process CSV files"""

    # No constructor needed but possible.

    def import_csv(self, csv_file_path, beverage_list):
        """Import and process CSV file"""

        with open(csv_file_path, "r", encoding="utf-8") as file:
            # Prepare file
            line = file.readline().replace("\n", "")
            # Process lines
            while line:
                self.__process_line(beverage_list, line)
                # Read next line
                line = file.readline().replace("\n", "")

    def __process_line(self, beverage_list, line):  # FIX ME!!!
        """Process a line from csv file"""
        parts = line.split(",")

        # Make instance of beverage to beverage list
        beverage_list.append(Beverage(parts[0], parts[1], parts[2], parts[3], parts[4]))
