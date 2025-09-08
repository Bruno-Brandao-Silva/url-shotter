from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.router import url_shortter
from src.lifespan import lifespan
import time
from starlette.requests import Request
from starlette.responses import Response

app = FastAPI(
    title="URL Shortener",
    version="1.0.0",
    description="A simple URL shortening service",
    lifespan=lifespan,
)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()
    response: Response = await call_next(request)
    process_time = time.perf_counter() - start_time
    log_details = (
        f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] "
        f"{request.method} {request.url.path} "
        f"Status: {response.status_code} "
        f"ProcessTime: {process_time * 1000:.2f}ms"
    )
    print(log_details)
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(url_shortter.router)
