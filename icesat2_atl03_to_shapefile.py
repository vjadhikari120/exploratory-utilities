"""Convert downloaded ICESat-2 ATL03 HDF5 files to point shapefiles (first valid beam per file, signal confidence >= 0)."""

import glob
import os

import geopandas as gpd
import h5py
import pandas as pd
from shapely.geometry import Point

# 1. Setup paths
DATA_DIR = os.environ.get("THESIS_DATA_DIR", "data")

folder_path = os.path.join(DATA_DIR, "gandaki_river_atl03", "2023-2026", "gandaki_river_atl03")
h5_files = glob.glob(os.path.join(folder_path, "*.h5"))

shp_output_folder = os.path.join(folder_path, "icesat2_shapefiles")
os.makedirs(shp_output_folder, exist_ok=True)

# Sequentially check beams based on satellite orientation
beams_to_check = ["gt1r", "gt2r", "gt3r", "gt1l", "gt2l", "gt3l"]

print(f"Found {len(h5_files)} HDF5 files. Beginning direct Shapefile conversion...")

for file_idx, h5_file_path in enumerate(h5_files, 1):
    filename = os.path.basename(h5_file_path)
    print(f"\n[{file_idx}/{len(h5_files)}] Processing: {filename}")

    try:
        with h5py.File(h5_file_path, "r") as h5:
            # Dynamically look for an active laser beam
            beam = None
            for b in beams_to_check:
                if b in h5 and "heights" in h5[b]:
                    beam = b
                    break

            if beam is None:
                print(f"--> Skipping: No valid beam data found in this HDF5 file.")
                continue

            beam_group = h5[beam]
            latitudes = beam_group["heights/lat_ph"][:]
            total_photons = len(latitudes)

            if total_photons == 0:
                print(f"--> Skipping: 0 photon records found.")
                continue

            # Initialize direct dictionary mapping out arrays from HDF5
            photon_data = {
                "Latitude": latitudes,
                "Longitude": beam_group["heights/lon_ph"][:],
                "Elev_m": beam_group["heights/h_ph"][:],
                "Confidence": beam_group["heights/signal_conf_ph"][:, 0],
            }

            # Extract secondary matching attributes directly from HDF5 memory structure
            def direct_extract(name, obj):
                if isinstance(obj, h5py.Dataset):
                    # Keep short column names to respect Shapefile's strict 10-character header cap
                    col_name = name.split("/")[-1][:10]

                    if obj.shape and obj.shape == total_photons and col_name not in photon_data:
                        if obj.ndim == 1:
                            photon_data[col_name] = obj[:]
                        elif obj.ndim == 2:
                            photon_data[col_name] = obj[:, 0]

            beam_group.visititems(direct_extract)

            # Convert dictionary arrays natively to a Pandas DataFrame
            df = pd.DataFrame(photon_data)

            # Filter out random atmospheric vacuum noise (Keep real ground reflections)
            df_surface = df[df["Confidence"] >= 0]

            if df_surface.empty:
                print("--> Skipping: No ground surface points remained after signal filter.")
                continue

            # Fill any remaining structural blanks with -9999 (Shapefiles fail on true NaNs)
            df_surface = df_surface.fillna(-9999)

            # Create coordinate geometries
            geometry = [Point(xy) for xy in zip(df_surface["Longitude"], df_surface["Latitude"])]

            # Map into a GeoDataFrame assigned to the native WGS84 projection
            gdf = gpd.GeoDataFrame(df_surface, geometry=geometry, crs="EPSG:4326")

            # Save Shapefile output
            shp_name = filename.replace(".h5", ".shp")
            shp_path = os.path.join(shp_output_folder, shp_name)

            gdf.to_file(shp_path, driver="ESRI Shapefile")
            print(f"--> Success! Created direct Shapefile: {shp_name} ({len(gdf)} spatial points)")

    except Exception as e:
        print(f"--> Error converting file: {str(e)}")

print(
    f"\nProcessing complete! All shapefile components are stored cleanly in:\n{shp_output_folder}"
)
