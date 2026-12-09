# LUSAS API (LPI) EXAMPLES
# (https://github.com/LUSAS-Software/LUSAS-API-Examples/)
#
# Example:      17_Get_attribute_type_by_name.py
# Description:  This example asks the user for an attribute name and prints the attribute type(s) in the log window.
# Author:       Finite Element Analysis Ltd
#

# Libraries:
# LUSAS LPI module (easier connection and autocomplete)
from shared.LPI import *

# Connect to LUSAS and check if a model is open
lusas = get_lusas_modeller()

# Throw error if no model is open
if not lusas.existsDatabase():
    raise Exception("A model must be open before running this code")

db = lusas.getDatabase()

def get_attribute_types(attribute_name: str):
    """
    Retrieves and prints attribute types based on the given attribute name.
    """

    # Trim whitespace from the input and convert to lowercase
    attribute_name = attribute_name.strip()
    attribute_name_lc = attribute_name.lower()

    if attribute_name != "":

        # Create a set to store unique attribute types
        attribute_types = set()

        # Find and collect attribute types
        no_attributes_found = True
        all_attributes = db.getAttributes("All")

        for attr in all_attributes:
            if (
                attr.getName().lower() == attribute_name_lc
                or attribute_name_lc == "all"
            ):
                attr_type = attr.getAttributeType()
                attribute_types.add(attr_type)
                no_attributes_found = False


        # If no exact matches are found, search for names starting with input
        is_starting_name = not no_attributes_found

        if no_attributes_found:
            length = len(attribute_name_lc)
            for attr in all_attributes:
                if attr.getName().lower()[:length] == attribute_name_lc:
                    attr_type = attr.getAttributeType()
                    attribute_types.add(attr_type)
                    no_attributes_found = False


        # If attributes were found by partial match, append "..."
        if is_starting_name and not no_attributes_found:
            attribute_name = attribute_name + "..."


        # Print output in python log
        if no_attributes_found:
            print(f'No attributes found named or starting with "{attribute_name}"')

        elif len(attribute_types) == 1:
            print("--------------------------------------------------")
            print(f'Attribute type of "{attribute_name}":')
            print(next(iter(attribute_types)))

        elif attribute_name_lc == "all":
            print("--------------------------------------------------")
            print("Attribute types of all attributes in model:")
            for attr_type in attribute_types:
                print(attr_type)

        else:
            print("--------------------------------------------------")
            print(f'Attribute types of attributes named "{attribute_name}":')
            for attr_type in attribute_types:
                print(attr_type)


# ---------------------------------------------------------
# Prompt user for attribute name(s)
# ---------------------------------------------------------

user_input = input("Enter attribute name(s) separated by \";\": ")
attribute_names = user_input.split(";")

# Loop through supplied attribute names and print attribute types
for attribute_name in attribute_names:
    get_attribute_types(attribute_name)