# Exploratory utilities

Small scripts used while exploring other datasets for the project. None of them are part of the final discharge workflow.

Part of the M.S. thesis on a SWOT-based virtual river gauging station on the Narayani (Gandaki) River at Devghat, Nepal.

## Scripts

| Script | What it does | Main outputs |
|---|---|---|
| `icesat2_download.py` | Orders and downloads ICESat-2 ATL03 granules over the study area with icepyx (Earthdata login required). | HDF5 files |
| `icesat2_atl03_to_shapefile.py` | Converts downloaded ATL03 HDF5 files to point shapefiles. | one shapefile per file |
| `gpkg_to_shapefile.py` | Converts the IRIS river dataset from GeoPackage to CSV and Shapefile. | CSV, SHP |

## Data

Paths follow `THESIS_DATA_DIR` as in the other projects.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

Python 3.10 or newer. Set `THESIS_DATA_DIR` to the folder that holds the input data
(default `./data`) and `THESIS_OUTPUT_DIR` where results are written (default `./outputs`).

## Usage

```bash
python icesat2_download.py
python icesat2_atl03_to_shapefile.py
python gpkg_to_shapefile.py
```
ICESat-2 was not used in the thesis because overpasses are sparse (about 90-day repeat) and no track crosses the site.

## Author

Bijaya Adhikari, M.S. Geography and Anthropology, Louisiana State University.
