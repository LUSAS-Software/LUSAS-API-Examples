# LUSAS API (LPI) EXAMPLES
# (https://github.com/LUSAS-Software/LUSAS-API-Examples/)
#
# Example:      40_Dialogs.py
# Description:  Creates user dialog 4 rows / 1 column.
#               The data introduced in the dialog is used as parameters of the
#               functions sliceHorizontal and sliceVertical.
#               If OK is pressed in the dialog, slices are generated.
# Author:       Finite Element Analysis Ltd
#

# Libraries:
# LUSAS LPI module (easier connection and autocomplete)
from shared.LPI import *

title = "LUSAS 3D Section Slice"
columnLabels = ["Column 1"] # Column label will not be displayed when only one column is present
rowLabels = ["Direction (H)oriz or (V)ertical", "Start", "Finish", "Interval"]

# Parameters is a 2D list with one column and four rows
# Populate with default values for each row of the column
parameters: list[list[str]] = [
    ["H", "0", "100", "25"]
]


# Connect to LUSAS and check if a model is open
lusas = get_lusas_modeller()

# Throw error if no model is open
if not lusas.existsDatabase():
    raise Exception("A model must be open before running this code")

ok_pressed, parameters = lusas.createSimpleDialog(title, rowLabels, columnLabels, parameters)

# If OK was pressed then attempt to cut slices
if ok_pressed:
    # Extract input
    direct = parameters[0][0]
    start = float(parameters[0][1])
    finish = float(parameters[0][2])
    inc = float(parameters[0][3])

    # Check for errors
    if inc <= 0:
        lusas.AfxMsgBox("Error increment must be +ve")
    else:
        # Slice model
        val = start
        db = lusas.getDatabase()

        while val <= finish:
            if "H" in direct.upper():
                db.sliceHorizontal(val)
            else:
                db.sliceVertical(val)
            val += inc
else:
    print("Dialog cancelled. No slices generated.")
