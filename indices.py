"""Spectral indices calculations"""

from typing import List, Optional
import xarray as xr
import numpy as np


def ndvi(dataset: xr.Dataset, nir_band: str = "nir", red_band: str = "red") -> xr.DataArray:
    """
    Normalized Difference Vegetation Index
    
    NDVI = (NIR - Red) / (NIR + Red)
    
    Range: -1 to 1
    - High values (>0.3): Dense vegetation
    - Low values (<0.1): Bare soil, water, urban
    """
    nir = dataset[nir_band].astype(float)
    red = dataset[red_band].astype(float)
    
    ndvi_result = (nir - red) / (nir + red)
    ndvi_result.name = "ndvi"
    ndvi_result.attrs["description"] = "Normalized Difference Vegetation Index"
    ndvi_result.attrs["range"] = "-1 to 1"
    
    return ndvi_result


def ndwi(dataset: xr.Dataset, green_band: str = "green", nir_band: str = "nir") -> xr.DataArray:
    """
    Normalized Difference Water Index
    
    NDWI = (Green - NIR) / (Green + NIR)
    
    Range: -1 to 1
    - High values (>0.3): Water
    - Low values (<0): Vegetation, soil
    """
    green = dataset[green_band].astype(float)
    nir = dataset[nir_band].astype(float)
    
    ndwi_result = (green - nir) / (green + nir)
    ndwi_result.name = "ndwi"
    ndwi_result.attrs["description"] = "Normalized Difference Water Index"
    ndwi_result.attrs["range"] = "-1 to 1"
    
    return ndwi_result


def ndbi(dataset: xr.Dataset, swir_band: str = "swir16", nir_band: str = "nir") -> xr.DataArray:
    """
    Normalized Difference Built-up Index
    
    NDBI = (SWIR - NIR) / (SWIR + NIR)
    
    Range: -1 to 1
    - High values (>0.3): Built-up areas
    - Low values (<0): Vegetation, water
    """
    swir = dataset[swir_band].astype(float)
    nir = dataset[nir_band].astype(float)
    
    ndbi_result = (swir - nir) / (swir + nir)
    ndbi_result.name = "ndbi"
    ndbi_result.attrs["description"] = "Normalized Difference Built-up Index"
    ndbi_result.attrs["range"] = "-1 to 1"
    
    return ndbi_result


def evi(dataset: xr.Dataset, nir_band: str = "nir", red_band: str = "red", 
        blue_band: str = "blue") -> xr.DataArray:
    """
    Enhanced Vegetation Index
    
    EVI = 2.5 * (NIR - Red) / (NIR + 6*Red - 7.5*Blue + 1)
    
    Better than NDVI in high biomass areas
    """
    nir = dataset[nir_band].astype(float)
    red = dataset[red_band].astype(float)
    blue = dataset[blue_band].astype(float)
    
    evi_result = 2.5 * (nir - red) / (nir + 6 * red - 7.5 * blue + 1)
    evi_result.name = "evi"
    evi_result.attrs["description"] = "Enhanced Vegetation Index"
    
    return evi_result


def savi(dataset: xr.Dataset, nir_band: str = "nir", red_band: str = "red", 
         soil_factor: float = 0.5) -> xr.DataArray:
    """
    Soil-Adjusted Vegetation Index
    
    SAVI = ((NIR - Red) / (NIR + Red + L)) * (1 + L)
    
    L = soil adjustment factor (default 0.5)
    """
    nir = dataset[nir_band].astype(float)
    red = dataset[red_band].astype(float)
    
    savi_result = ((nir - red) / (nir + red + soil_factor)) * (1 + soil_factor)
    savi_result.name = "savi"
    savi_result.attrs["description"] = "Soil-Adjusted Vegetation Index"
    savi_result.attrs["soil_factor"] = soil_factor
    
    return savi_result


# Index registry
AVAILABLE_INDICES = {
    "ndvi": {
        "func": ndvi,
        "description": "Normalized Difference Vegetation Index",
        "bands": ["nir", "red"],
    },
    "ndwi": {
        "func": ndwi,
        "description": "Normalized Difference Water Index",
        "bands": ["green", "nir"],
    },
    "ndbi": {
        "func": ndbi,
        "description": "Normalized Difference Built-up Index",
        "bands": ["swir16", "nir"],
    },
    "evi": {
        "func": evi,
        "description": "Enhanced Vegetation Index",
        "bands": ["nir", "red", "blue"],
    },
    "savi": {
        "func": savi,
        "description": "Soil-Adjusted Vegetation Index",
        "bands": ["nir", "red"],
    },
}
