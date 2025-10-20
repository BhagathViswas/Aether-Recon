import pytest, asyncio
from aetherrecon.pipeline.discover import run_discovery
from aetherrecon.model.asset import Asset

class DummyAdapter:
    async def find(self, target, fast=False):
        return [Asset(identifier=f"{target}-dummy", asset_type="domain", discovered_by=["dummy"])]

@pytest.mark.asyncio
async def test_run_discovery(tmp_path):
    adapters = [DummyAdapter()]
    results = await run_discovery(adapters, "example.com", fast=True, concurrency=2)
    assert any(a.identifier.endswith("-dummy") for a in results)
