import asyncio
from typing import List

from tasks.async_task.app_worker_pool.config import settings
from tasks.async_task.app_worker_pool.services.job_executor import execute_job

job_queue: asyncio.Queue | None = None
worker: List[asyncio.Task] = []

async def init_queue():
    global job_queue
    job_queue = asyncio.Queue(maxsize=settings.JOB_QUEUE_MAXIMIZE)


async def enqueue_job(job):
    await job_queue.put(job)

async def worker_loop(worker_id: int):
    print(f"[WORKER {worker_id}] starting]")
    while True:
        job = job_queue.get()
        try:
            await execute_job(job)
        finally:
            job_queue.task_done()

async def start_workers():
    global workers
    for i in range(settings.WORKER_COUNT):
        task = asyncio.create_task(worker_loop(i))
        worker.append(task)


async def stop_workers():
    for task in worker:
        task.cancel()
    await asyncio.gather(*worker, return_exceptions=True)
