import asyncio
from tasks.async_task.app_throttling.config import settings


semaphore = asyncio.Semaphore(settings.MAX_CONCURRENCY)
