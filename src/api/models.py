"""
API Models
"""

from pydantic import BaseModel
from typing import Optional, List


class HealthResponse(BaseModel):
    """Health check response model."""
    status: str
    service: str


class ProcessRequest(BaseModel):
    """Process request model."""
    input_file: str
    output_dir: Optional[str] = None
    config: Optional[dict] = None


class ProcessResponse(BaseModel):
    """Process response model."""
    job_id: str
    status: str
    message: str
    records_processed: Optional[int] = None
    records_failed: Optional[int] = None


class StatusResponse(BaseModel):
    """Status response model."""
    job_id: str
    status: str
    progress: int
    message: Optional[str] = None


class ResultsResponse(BaseModel):
    """Results response model."""
    job_id: str
    results: str
    records_processed: int
    records_failed: int

