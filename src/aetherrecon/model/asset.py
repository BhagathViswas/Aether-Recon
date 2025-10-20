from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List

class Asset(BaseModel):
    identifier: str = Field(..., description="Host/IP/S3 name/Resource identifier")
    asset_type: str = Field(..., description="domain|ip|s3_bucket|azure_storage|gcp_bucket|other")
    metadata: Optional[Dict[str, Any]] = {}
    discovered_by: List[str] = []
    score: Optional[float] = 0.0  # priority score for triage
