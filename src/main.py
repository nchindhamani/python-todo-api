import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from src.api import todos, health
from src.utils.logging import setup_logger

# Set up logger
logger = setup_logger("main")

# Create FastAPI app
app = FastAPI(
    title="Todo API",
    description="A simple API for managing todo items",
    version="0.1.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(todos.router)
app.include_router(health.router)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log request and response details."""
    start_time = time.time()
    
    # Log request
    logger.info(f"Request: {request.method} {request.url.path}")
    
    # Process request
    response = await call_next(request)
    
    # Calculate processing time
    process_time = time.time() - start_time
    
    # Log response
    logger.info(f"Response: {response.status_code} (took {process_time:.4f}s)")
    
    return response


@app.on_event("startup")
async def startup_event():
    """Log when the application starts."""
    logger.info("Application startup")


@app.on_event("shutdown")
async def shutdown_event():
    """Log when the application shuts down."""
    logger.info("Application shutdown") 