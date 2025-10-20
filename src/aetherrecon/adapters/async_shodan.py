"""
Async Shodan adapter using aiohttp.
Note: requires SHODAN_API_KEY env var. If not set, returns empty list.
Read-only: only uses host/search endpoint.
"""
import os, asyncio, aiohttp
from typing import List
from ..model.asset import Asset
from .base import BaseAdapter
from ..utils.async_rate_limiter import AsyncRateLimiter
from ..utils.logging import configure_logging
import logging

logger = logging.getLogger(__name__)
configure_logging()

SHODAN_SEARCH_URL = "https://api.shodan.io/shodan/host/search"

class AsyncShodanAdapter(BaseAdapter):
    def __init__(self, api_key: str = None, rate_per_sec: float = 1.0):
        self.api_key = api_key or os.getenv("SHODAN_API_KEY")
        self.rate = float(os.getenv("SHODAN_RATE_PER_SEC", rate_per_sec))
        self._limiter = AsyncRateLimiter(rate=self.rate)

    async def find(self, target: str, fast: bool = False) -> List[Asset]:
        if not self.api_key:
            logger.debug("Shodan API key not configured; skipping Shodan lookup.")
            return []
        query = target
        params = {"key": self.api_key, "query": query, "page": 1}
        results = []
        async with aiohttp.ClientSession() as session:
            async with self._limiter:
                async with session.get(SHODAN_SEARCH_URL, params=params, timeout=15) as resp:
                    if resp.status != 200:
                        text = await resp.text()
                        logger.warning("Shodan search returned %s: %s", resp.status, text[:200])
                        return []
                    data = await resp.json()
                    for match in data.get("matches", []):
                        ip = match.get("ip_str") or match.get("host")
                        meta = {"ports": match.get("ports"), "org": match.get("org"), "hostnames": match.get("hostnames")}
                        score = 0.0
                        if match.get("port"):
                            score += 1.0
                        results.append(Asset(identifier=str(ip), asset_type="ip", metadata=meta, discovered_by=["shodan"], score=score))
        return results
