import aiohttp
import asyncio

async def execute_job(job) -> dict:
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(job.url) as response:
                data = await response.json()
                print(f"[job: {job.id} ] done, length = {len()}")
        except aiohttp.ClientError as e:
            print(f"[job: {job.id} ] error = {e}")
            await asyncio.sleep(0.5) # this is back off imitation