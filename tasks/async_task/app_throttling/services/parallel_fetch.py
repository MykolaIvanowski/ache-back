import asyncio
import aiohttp
from tasks.async_task.app_throttling.http_client import get_session
from tasks.async_task.app_throttling.config import settings
from tasks.async_task.app_throttling.services.throttle import semaphore

async def fetch_one(url: str):
    async with semaphore: # ммаксисум N одночасно
        session = await get_session()

        for attempt in range(settings.HTTP_RETRIES + 1):
            try:
                async with session.get(url) as response:
                    return await response.json()


            except aiohttp.ClientError:
                await asyncio.sleep(0.2 * (attempt + 1))

        return {"error": "failer"}


async def fetch_parallel_throttled(url: str):
    urls = [url * settings.PARALLEL_URLS]
    tasks = [asyncio.create_task(fetch_one(u)) for u in urls]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    return results
