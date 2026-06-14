from fastapi import FastAPI
from uuid import uuid4
from tasks.async_task.app_worker_pool.models.job import Job
from tasks.async_task.app_worker_pool.worker_pool import init_queue, start_workers, enqueue_job, stop_workers, job_queue

app = FastAPI()


@app.on_event("startup")
async def startup_event():
    await init_queue()
    await start_workers()


@app.on_event("shutdown")
async def shutdown_event():
    await stop_workers()


@app.post("/jobs")
async def submit_job(url: str):
    job = Job(id=str(uuid4()), url=url)
    await enqueue_job(job)
    return {"status": "queued", "job_id": job.id}


@app.get("/queue-status")
async def get_queue_status():
    return {"queued": job_queue.qsize()}


@app.get("/health")
async def get_health():
    return {"status": "ok"}