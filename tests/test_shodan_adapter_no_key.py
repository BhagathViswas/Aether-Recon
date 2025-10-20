import pytest, asyncio
from aetherrecon.adapters.async_shodan import AsyncShodanAdapter

@pytest.mark.asyncio
async def test_shodan_no_key():
    a = AsyncShodanAdapter(api_key=None)
    res = await a.find("example.com")
    assert res == []  # if no key configured, adapter returns empty
