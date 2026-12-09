# LUSAS API (LPI) EXAMPLES
# (https://github.com/LUSAS-Software/LUSAS-API-Examples/)
#
# Example:      11_Create_and_assign_section.py
# Description:  Create an arbitrary section utility from a simple polygon.
# Author:       Finite Element Analysis Ltd
#

# Libraries:
# LUSAS LPI module (easier connection and autocomplete)
from shared.LPI import *

# Connect to LUSAS and check if a model is open
lusas = get_lusas_modeller()

# ---------------------------------------------------------------------------
# User input

SECTION_NAME = "Coordinate section"

# Section polygon coordinates in mm:
# - (x, y) points in a XY plane.
# - The polygon must not intersect itself.
COORDINATES = [
    (0.0, 0.0),
    (300, 0.0),
    (300, 50),
    (175, 50),
    (175, 400),
    (125, 400),
    (125, 50),
    (0.0, 50),
]


# ---------------------------------------------------------------------------
# Polygon validation

TOL = 1.0e-12

def same_point(a, b):
    """Compare two points for equality within a tolerance."""
    return abs(a[0] - b[0]) <= TOL and abs(a[1] - b[1]) <= TOL

def signed_area(points):
    """Calculate the signed area of a polygon defined by a list of points."""
    area2 = 0.0
    for i in range(len(points)):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % len(points)]
        area2 += x1 * y2 - x2 * y1
    return 0.5 * area2

def clean_polygon(raw_points):
    """Clean the polygon by removing duplicate points and ensuring counter-clockwise order."""
    points = [(float(p[0]), float(p[1])) for p in raw_points]

    if len(points) > 1 and same_point(points[0], points[-1]):
        points.pop()

    cleaned = []
    for point in points:
        if not cleaned or not same_point(point, cleaned[-1]):
            cleaned.append(point)

    if len(cleaned) > 1 and same_point(cleaned[0], cleaned[-1]):
        cleaned.pop()
    if len(cleaned) < 3:
        lusas.AfxMsgBox("At least three distinct coordinates are required.")
        raise SystemExit

    area = signed_area(cleaned)
    if abs(area) <= TOL:
        lusas.AfxMsgBox("The polygon has zero area.")
        raise SystemExit

    # Ear clipping below assumes counter-clockwise order.
    if area < 0.0:
        cleaned.reverse()

    return cleaned


# ---------------------------------------------------------------------------
# LUSAS model creation

model_db = lusas.db()
points = clean_polygon(COORDINATES)

# Opening an Arbitrary Sections Property Calculator (ASPC) database
aspc_db = lusas.newASPCDatabase(SECTION_NAME)
# Set units to mm
aspc_db.setModelUnits(lusas.getUnitSet("N,mm,t,s,C"))

# Create the cross section surface
geometry_data = lusas.newGeometryData().setAllDefaults()
geometry_data.setLowerOrderGeometryType("coordinates")
geometry_data.setCreateMethod("coons")

for x, y in points:
    geometry_data.addCoords(x, y, 0.0)

created = aspc_db.createSurface(geometry_data)

# Check the created surface
if created.count("Surface") != 1:
    lusas.AfxMsgBox("LUSAS could not create the cross-sectional surface.")
    aspc_db.close()
    raise SystemExit

# Create the arbitrary-section utility in the original model 
arbitrary_section = model_db.createArbitrarySection(SECTION_NAME)
arbitrary_section.fromDatabase(aspc_db)
aspc_db.close()

# Print calculated section properties
property_names = arbitrary_section.getSectionPropertyNames()
property_values = arbitrary_section.getSectionProperties()

text_window = lusas.getTextWindow()
text_window.writeLine("--------------------------------", 54)
text_window.writeLine("Arbitrary section: " + SECTION_NAME, 54)
text_window.writeLine("Section points: " + str(len(points)), 54)
text_window.writeLine("Calculated section properties:", 54)

for name, value in zip(property_names, property_values):
    text_window.writeLine("  {0} = {1:.12g}".format(name, value), 54)
