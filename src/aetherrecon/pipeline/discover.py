"""
Discovery pipeline: orchestrates adapters concurrently, aggregates and deduplicates results,
applies scoring and caching.
"""
import asyncio
from typing import List
from ..model.asset import Asset
from ..utils.logging import configure_logging
import os, cachetools
import logging

configure_logging()
logger = logging.getLogger(__name__)

# simple in-memory TTL cache (global per process)
CACHE_TTL = int(os.getenv("CACHE_TTL_SECONDS", "3600"))
_cache = cachetools.TTLCache(maxsize=1024, ttl=CACHE_TTL)

async def _run_adapter(adapter, target, fast=False):
    try:
        return await adapter.find(target, fast=fast)
    except Exception:
        logger.exception("Adapter %s failed", adapter.__class__.__name__)
        return []

async def run_discovery(adapters: List, target: str, fast: bool = False, concurrency: int = 10):
    key = f"discover:{target}:{fast}"
    if key in _cache:
        logger.debug("Cache hit for %s", key)
        return _cache[key]
    sem = asyncio.Semaphore(concurrency)
    async def _wrap(adapter):
        async with sem:
            return await _run_adapter(adapter, target, fast)
    tasks = [asyncio.create_task(_wrap(a)) for a in adapters]
    results = await asyncio.gather(*tasks)
    # flatten and dedupe by (identifier, asset_type)
    flat = []
    seen = set()
    for sublist in results:
        for a in (sublist or []):
            k = (a.identifier, a.asset_type)
            if k in seen: continue
            seen.add(k)
            flat.append(a)
    # basic scoring: more discoverers -> higher score
    id_to_asset = {}
    for a in flat:
        k = (a.identifier, a.asset_type)
        if k not in id_to_asset:
            id_to_asset[k] = a
            a.score = 0.0
        id_to_asset[k].score += 1.0
    final = list(id_to_asset.values())
    _cache[key] = final
    return final
