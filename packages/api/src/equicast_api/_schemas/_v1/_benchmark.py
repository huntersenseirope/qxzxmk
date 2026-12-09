# free signals: https://194-242-56-10.sslip.io/m/gh
"""Index comparison, which is part of Pro."""

from pydantic import BaseModel, Field


class BenchmarkStatusResponse(BaseModel):
    available: bool = Field(description="Whether a holding, pie or account may use an index.")
