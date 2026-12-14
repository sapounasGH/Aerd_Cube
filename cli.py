"""CLI for Aerd Cube - Satellite data analysis tool"""

import importlib
from typing import Optional
import typer
import config
from stac_loader import StacLoader
from indices import AVAILABLE_INDICES
import consts

app = typer.Typer(
    help="Aerd Cube CLI - Load and analyze satellite data from STAC catalogs",
    add_completion=False,
)


def get_collection_module(collection_id: str):
    """Dynamically load a collection module"""
    if collection_id not in consts.SATELLITE_COLLECTIONS:
        typer.echo(f"Unknown collection: {collection_id}")
        typer.echo(f"Available: {', '.join(consts.SATELLITE_COLLECTIONS.keys())}")
        raise typer.Exit(1)
    
    module_path = consts.SATELLITE_COLLECTIONS[collection_id]
    return importlib.import_module(module_path)


@app.command()
def search(
    collection: Optional[str] = typer.Option(
        None,
        "--collection",
        "-c",
        help="STAC collection name (default: from .aerdcube)",
    ),
    bbox: Optional[str] = typer.Option(
        None,
        "--bbox",
        help="Bounding box as 'west south east north' (default: from .aerdcube)",
    ),
    datetime: Optional[str] = typer.Option(
        None,
        "--datetime",
        "-d",
        help="Date range (default: from .aerdcube)",
    ),
) -> None:
    """Search STAC catalog for available items"""
    cfg = config.load_config()
    defaults = config.get_defaults(cfg)
    aoi = config.get_aoi(cfg)
    
    collection = collection or defaults["collection"]
    bbox_list = [float(x) for x in bbox.split()] if bbox else aoi
    datetime = datetime or defaults["datetime"]
    
    loader = StacLoader()
    
    query = loader.search(
        collections=[collection],
        bbox=bbox_list,
        datetime=datetime,
    )
    
    items = list(query.items())
    typer.echo(f"Found {len(items)} items")
    
    for i, item in enumerate(items[:5], 1):
        typer.echo(f"  {i}. {item.id} - {item.datetime}")
    
    if len(items) > 5:
        typer.echo(f"  ... and {len(items) - 5} more items")


@app.command()
def load(
    collection: Optional[str] = typer.Option(
        None,
        "--collection",
        "-c",
        help="STAC collection name (default: from .aerdcube)",
    ),
    bbox: Optional[str] = typer.Option(
        None,
        "--bbox",
        help="Bounding box as 'west south east north' (default: from .aerdcube)",
    ),
    datetime: Optional[str] = typer.Option(
        None,
        "--datetime",
        "-d",
        help="Date range (default: from .aerdcube)",
    ),
    bands: Optional[str] = typer.Option(
        None,
        "--bands",
        "-b",
        help="Comma-separated band names (default: sensor defaults)",
    ),
    resolution: Optional[int] = typer.Option(
        None,
        "--resolution",
        "-r",
        help="Resolution in meters (default: from .aerdcube)",
    ),
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o",
        help="Output file path (NetCDF format)",
    ),
) -> None:
    """Load satellite data into xarray dataset"""
    cfg = config.load_config()
    defaults = config.get_defaults(cfg)
    aoi = config.get_aoi(cfg)
    
    collection = collection or defaults["collection"]
    bbox_list = [float(x) for x in bbox.split()] if bbox else aoi
    datetime = datetime or defaults["datetime"]
    resolution = resolution or defaults["resolution"]
    
    # Get collection module for default bands
    collection_module = get_collection_module(collection)
    bands_list = [b.strip() for b in bands.split(",")] if bands else collection_module.DEFAULT_BANDS
    
    loader = StacLoader()
    
    typer.echo(f"Searching for data...")
    query = loader.search(
        collections=[collection],
        bbox=bbox_list,
        datetime=datetime,
    )
    
    typer.echo(f"Loading {len(bands_list)} bands at {resolution}m resolution...")
    xx = loader.load(
        query=query,
        bands=bands_list,
        resolution=resolution,
    )
    
    typer.echo(f"Loaded dataset with dimensions: {dict(xx.sizes)}")
    
    if output:
        typer.echo(f"Saving to {output}...")
        xx.to_netcdf(output)
        typer.echo(f"Saved to {output}")
    else:
        typer.echo(xx)


@app.command()
def index(
    index_name: str = typer.Argument(
        ...,
        help=f"Index to calculate ({', '.join(AVAILABLE_INDICES.keys())})",
    ),
    input_file: str = typer.Option(
        ...,
        "--input",
        "-i",
        help="Input NetCDF file",
    ),
    output: Optional[str] = typer.Option(
        None,
        "--output",
        "-o",
        help="Output file path (NetCDF format)",
    ),
) -> None:
    """Calculate spectral index from loaded data"""
    import xarray as xr
    
    if index_name not in AVAILABLE_INDICES:
        typer.echo(f"Unknown index: {index_name}")
        typer.echo(f"Available: {', '.join(AVAILABLE_INDICES.keys())}")
        raise typer.Exit(1)
    
    typer.echo(f"Loading {input_file}...")
    ds = xr.open_dataset(input_file)
    
    info = AVAILABLE_INDICES[index_name]
    typer.echo(f"Calculating {info['description']}...")
    
    result = info["func"](ds)
    
    if output:
        result.to_netcdf(output)
        typer.echo(f"Saved to {output}")
    else:
        typer.echo(result)


@app.command()
def info() -> None:
    """Show current configuration"""
    cfg = config.load_config()
    
    typer.echo("Current configuration (.aerdcube):")
    typer.echo("")
    
    aoi = config.get_aoi(cfg)
    typer.echo(f"  AOI bbox: {aoi}")
    
    defaults = config.get_defaults(cfg)
    typer.echo(f"  Collection: {defaults['collection']}")
    typer.echo(f"  Datetime: {defaults['datetime']}")
    typer.echo(f"  Resolution: {defaults['resolution']}m")
    
    typer.echo("")
    typer.echo(f"Available collections: {', '.join(consts.SATELLITE_COLLECTIONS.keys())}")
    typer.echo(f"Available indices: {', '.join(AVAILABLE_INDICES.keys())}")


@app.command()
def init() -> None:
    """Initialize .aerdcube config file"""
    from pathlib import Path
    
    config_path = Path(".aerdcube")
    if config_path.exists():
        overwrite = typer.confirm(".aerdcube already exists. Overwrite?")
        if not overwrite:
            raise typer.Abort()
    
    default_cfg = config.get_default_config()
    config.save_config(default_cfg)
    typer.echo("Created .aerdcube with default configuration")


if __name__ == "__main__":
    app()
