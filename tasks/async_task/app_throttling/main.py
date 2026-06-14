from fastapi import FastAPI
from tasks.async_task.app_throttling.services.parallel_fetch import fetch_parallel_throttled
from tasks.async_task.app_throttling.config import settings


app = FastAPI()

@app.get("/parallel_throttled")
async def parallel_throttled():
    result = await fetch_parallel_throttled(settings.TARGET_URL)
    return {"result": result}

