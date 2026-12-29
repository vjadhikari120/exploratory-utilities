"""Convert the IRIS river dataset from GeoPackage to CSV (attribute table) and Shapefile."""

import os

import geopandas as gpd

# 1. Load the GPKG file
DATA_DIR = os.environ.get("THESIS_DATA_DIR", "data")

gpkg_path = os.path.join(DATA_DIR, "IRIS Dataset", "IRIS_3.3.gpkg")
gdf = gpd.read_file(gpkg_path)

# 2. Export to CSV (Attribute Table)
csv_out = os.path.join(DATA_DIR, "IRIS Dataset", "IRIS_3.3.csv")
gdf.to_csv(csv_out, index=False)

# 3. Export to Shapefile for ArcGIS
shp_out = os.path.join(DATA_DIR, "IRIS Dataset", "IRIS_3.3.shp")
gdf.to_file(shp_out)

print("Successfully converted IRIS_3.3 to CSV and Shapefile!")
