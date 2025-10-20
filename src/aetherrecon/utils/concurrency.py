"""
Helpers to run synchronous blocking operations in the default executor
wrapped for async code.
"""
import asyncio
from typing import Callable, Any

async def run_blocking(func: Callable[..., Any], *args, **kwargs) -> Any:
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(None, lambda: func(*args, **kwargs))
