"""Landsat sensor configuration"""

COLLECTION_ID = "landsat-c2-l2"

# Band mappings: common_name -> STAC asset name
BANDS = {
    "coastal": "SR_B1",
    "blue": "SR_B2",
    "green": "SR_B3",
    "red": "SR_B4",
    "nir": "SR_B5",
    "swir16": "SR_B6",
    "swir22": "SR_B7",
    "qa": "SR_QA_AEROSOL",
}

# Native resolutions per band (meters)
RESOLUTIONS = {
    "coastal": 30,
    "blue": 30,
    "green": 30,
    "red": 30,
    "nir": 30,
    "swir16": 30,
    "swir22": 30,
    "qa": 30,
}

# Default bands for common operations
DEFAULT_BANDS = ["blue", "green", "red", "nir"]
