"""
MIXAR API Server
"""

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routes import router
from src.config.settings import load_config
from src.utils.logger import setup_logger


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application.

    Returns:
        FastAPI application instance
    """
    # Load configuration
    config = load_config()

    # Setup logger
    logger = setup_logger(config.get("logging", {}))

    # Create FastAPI app
    app = FastAPI(
        title="MIXAR API",
        description="MIXAR Data Processing API",
        version="1.0.0",
    )

    # Configure CORS
    api_config = config.get("api", {})
    cors_origins = api_config.get("cors_origins", ["*"])

    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(router)

    @app.on_event("startup")
    async def startup_event():
        logger.info("MIXAR API Server starting up...")

    @app.on_event("shutdown")
    async def shutdown_event():
        logger.info("MIXAR API Server shutting down...")

    return app


def main():
    """Main function to run the API server."""
    config = load_config()
    api_config = config.get("api", {})

    host = api_config.get("host", "0.0.0.0")
    port = api_config.get("port", 8000)
    workers = api_config.get("workers", 4)

    app = create_app()

    uvicorn.run(
        app,
        host=host,
        port=port,
        workers=workers if workers > 1 else None,
    )


if __name__ == "__main__":
    main()

