"""Order and download ICESat-2 ATL03 granules over the study area with icepyx (needs an Earthdata login)."""

import os

import icepyx as ipx

# 1. Define the dataset product short name
short_name = "ATL03"

# 2. Define the spatial bounding box around the cross-section
spatial_extent = [84.1, 27.5, 84.7, 27.9]

# 3. Define the temporal range
date_range = ["2023-01-01", "2026-08-31"]

print("Initializing ICESat-2 Data Query...")
region = ipx.Query(short_name, spatial_extent, date_range)

print(f"Available granules found: {len(region.avail_granules())}")

# 4. Prepare output folder
output_folder = "./gandaki_river_atl03"
os.makedirs(output_folder, exist_ok=True)

# 5. Order and download data
# An Earthdata login prompt appears in the terminal
print(f"Downloading files to {output_folder}...")
region.order_granules()
region.download_granules(path=output_folder)

print("Download complete!")
