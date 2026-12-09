# LUSAS API (LPI) EXAMPLES
# (https://github.com/LUSAS-Software/LUSAS-API-Examples/)
#
# Example:      110_Extract_Result_Loadcases_as_Images.py
# Description:  Extracts result images for each Result Loadcase in the model
# Author:       Finite Element Analysis Ltd
# 

# Set the active view window with the results and layers you want to capture in the images before running this script.

# Add parent directory to sys.path so that we can load libraries from the parent directory
import os
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
import sys
sys.path.append(parent_dir)

# Libraries:
# LUSAS LPI module (easier connection and autocomplete)
from shared.LPI import *


# Change this to your desired output directory
output_dir = r"C:\\my\\path\\to\\output"   


#--------------
# Extract images

# Connect to LUSAS and check if a model is open
lusas = get_lusas_modeller()

# Get all Results Loadcases (type 1 loadsets)
results_cases = [ls for ls in lusas.database().getLoadsets("all") if ls.getTypeCode() == 1]

# Set view to isometric
lusas.view().setIsometric()

# Iterate through each loadcase, set it active, and save the view as an image
for index, loadcase in enumerate(results_cases, 1):
    # Set the loadcase as active in the view
    lusas.view().setActiveLoadset(loadcase)

    # Set the view to scaled to fit and update it
    lusas.view().setScaledToFit(True)
    lusas.view().update(True)

    filename = f"{loadcase.getID():02d}_{loadcase.getName()}.jpg"
    full_path = output_dir + "\\\\" + filename

    # Save the view as a JPEG image
    lusas.view().savePicture(full_path, "JPEG", 1920, 1080)

    print(f"Saved image for loadcase: {loadcase.getName()} at {full_path}")
