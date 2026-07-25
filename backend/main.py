from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import merge, split, compress, watermark, invoice
from utils.file_handler import cleanup_old_temp_files

app = FastAPI(title="PDF Toolkit API")

# Allow the frontend (running on a different port/origin) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # tighten this to your real domain before going live
    allow_methods=["*"],
    allow_headers=["*"],
)

# Each router owns one tool - keeps main.py from becoming a dumping ground
app.include_router(merge.router, tags=["Merge"])
app.include_router(split.router, tags=["Split"])
app.include_router(compress.router, tags=["Compress"])
app.include_router(watermark.router, tags=["Watermark"])
app.include_router(invoice.router, tags=["Invoice"])


@app.get("/")
def health_check():
    # Simple endpoint to confirm the API is alive
    return {"status": "ok", "service": "pdf-toolkit"}


@app.on_event("startup")
def startup_cleanup():
    # Wipe any stale temp files left over from a previous run
    cleanup_old_temp_files()