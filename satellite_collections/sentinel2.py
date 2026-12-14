"""Sentinel-2 sensor configuration"""

COLLECTION_ID = "sentinel-2-l2a"

# Band mappings: common_name -> STAC asset name
BANDS = {
    "coastal": "B01",
    "blue": "B02",
    "green": "B03",
    "red": "B04",
    "rededge1": "B05",
    "rededge2": "B06",
    "rededge3": "B07",
    "nir": "B08",
    "nir08": "B8A",
    "nir09": "B09",
    "swir16": "B11",
    "swir22": "B12",
    "scl": "SCL",
}

# Native resolutions per band (meters)
RESOLUTIONS = {
    "coastal": 60,
    "blue": 10,
    "green": 10,
    "red": 10,
    "rededge1": 20,
    "rededge2": 20,
    "rededge3": 20,
    "nir": 10,
    "nir08": 20,
    "nir09": 60,
    "swir16": 20,
    "swir22": 20,
    "scl": 20,
}

# Default bands for common operations
DEFAULT_BANDS = ["blue", "green", "red", "nir"]
