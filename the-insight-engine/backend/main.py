from fastapi import FastAPI
from core.logger import log

# 1. Initialize the FastAPI application
app = FastAPI(
    title="The Insight Engine API",
    version="1.0.0",
    description="Backend for the distributed research aggregator"
)

# 2. Define a startup event
@app.on_event("startup")
async def startup_event():
    log.info("System Boot: The Insight Engine Backend is initializing...")

# 3. Define the root endpoint
@app.get("/")
async def health_check():
    log.debug("Health check endpoint pinged by client.")
    return {
        "status": "online",
        "message": "The Insight Engine is running securely."
    }