"""Constants and configuration registry"""

# STAC Configuration
CATALOG_URL = "https://earth-search.aws.element84.com/v1"

# Satellite collections registry: collection_id -> module path
SATELLITE_COLLECTIONS = {
    "sentinel-2-l2a": "satellite_collections.sentinel2",
    "landsat-c2-l2": "satellite_collections.landsat",
}

# Coordinate reference systems
EPSG_WGS84 = "EPSG:4326"

# Default chunking for dask
DEFAULT_CHUNKS = {"x": 1000, "y": 1000}
