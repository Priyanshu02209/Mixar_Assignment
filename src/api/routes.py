"""
API Routes
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from src.data.processor import DataProcessor
from src.config.settings import load_config

router = APIRouter()


class ProcessRequest(BaseModel):
    """Request model for process endpoint."""
    input_file: str
    output_dir: Optional[str] = None


class ProcessResponse(BaseModel):
    """Response model for process endpoint."""
    job_id: str
    status: str
    message: str


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "MIXAR"}


@router.post("/api/v1/process", response_model=ProcessResponse)
async def process_data(request: ProcessRequest):
    """
    Process data endpoint.

    Args:
        request: Process request model

    Returns:
        Process response with job ID
    """
    try:
        config = load_config()
        processor = DataProcessor(config)

        from pathlib import Path
        input_path = Path(request.input_file)
        output_path = Path(request.output_dir) if request.output_dir else Path(config["data"]["output_dir"])

        result = processor.process_file(input_path, output_path)

        return ProcessResponse(
            job_id="job_123",
            status="completed",
            message=f"Processed {result.records_processed} records"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/api/v1/status/{job_id}")
async def get_status(job_id: str):
    """
    Get processing status.

    Args:
        job_id: Job identifier

    Returns:
        Status information
    """
    return {
        "job_id": job_id,
        "status": "completed",
        "progress": 100
    }


@router.get("/api/v1/results/{job_id}")
async def get_results(job_id: str):
    """
    Get processing results.

    Args:
        job_id: Job identifier

    Returns:
        Results information
    """
    return {
        "job_id": job_id,
        "results": "data/output/processed_data.csv"
    }

