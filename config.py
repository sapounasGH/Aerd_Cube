"""Configuration management for .aerdcube"""

from pathlib import Path
from typing import Dict, Any, Optional
import json

CONFIG_FILE = ".aerdcube"


def get_config_path() -> Path:
    """Get the path to the .aerdcube config file"""
    return Path.cwd() / CONFIG_FILE


def load_config() -> Dict[str, Any]:
    """Load configuration from .aerdcube file"""
    config_path = get_config_path()
    
    if not config_path.exists():
        return get_default_config()
    
    with open(config_path, "r") as f:
        return json.load(f)


def save_config(config: Dict[str, Any]) -> None:
    """Save configuration to .aerdcube file"""
    config_path = get_config_path()
    
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)


def get_default_config() -> Dict[str, Any]:
    """Get default configuration"""
    return {
        "aoi": {
            "bbox": [10.0, 50.0, 10.1, 50.1],
            "name": "default_aoi"
        },
        "defaults": {
            "collection": "sentinel-2-l2a",
            "datetime": "2023-01-01/2023-01-07",
            "resolution": 100
        },
        "paths": {
            "output_dir": "./output"
        }
    }


def get_aoi(config: Optional[Dict[str, Any]] = None) -> list:
    """Get AOI bbox from config"""
    if config is None:
        config = load_config()
    return config.get("aoi", {}).get("bbox", get_default_config()["aoi"]["bbox"])


def get_defaults(config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Get default settings from config"""
    if config is None:
        config = load_config()
    return config.get("defaults", get_default_config()["defaults"])
