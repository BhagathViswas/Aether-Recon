"""
Top-level application: wires container into pipeline and exposes async entrypoint.
"""
import asyncio
from .container import build_container
from .pipeline.discover import run_discovery
from .reporters.json_reporter import write_json
from .reporters.csv_reporter import write_csv
from .utils.logging import configure_logging
import os, logging

configure_logging()
logger = logging.getLogger(__name__)

async def run(target: str, out_json: str = "report.json", out_csv: str = None, fast: bool = False, concurrency: int = 10):
    container = build_container()
    adapters = container["adapters"]
    # concurrency safety
    assets = await run_discovery(adapters, target, fast=fast, concurrency=concurrency)
    logger.info("Discovery finished: %d assets", len(assets))
    write_json(assets, out_json)
    if out_csv:
        write_csv(assets, out_csv)
    return assets

def run_sync(*, target: str, out_json: str = "report.json", out_csv: str = None, fast: bool = False, concurrency: int = 10):
    return asyncio.run(run(target=target, out_json=out_json, out_csv=out_csv, fast=fast, concurrency=concurrency))
