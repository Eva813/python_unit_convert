"""FastAPI application entry point - Backend API Server (Port 8000)."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# TODO: Import router from app.routes
# from app.routes import router

app = FastAPI(
    title="Unit Converter API",
    description="REST API for converting between different units of measurement",
    version="1.0.0",
)

# TODO: Enable CORS for frontend communication from Port 3000
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://127.0.0.1:3000"],  # Frontend URL
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# TODO: Include router from app.routes
# app.include_router(router, prefix="/api")

@app.get("/")
async def root():
    """API health check endpoint."""
    return {
        "message": "Unit Converter API is running",
        "docs_url": "/docs"
    }


if __name__ == "__main__":
    import uvicorn
    
    # Start backend API server
    # Usage: uv run uvicorn main:app --reload --host 127.0.0.1 --port 8000
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
