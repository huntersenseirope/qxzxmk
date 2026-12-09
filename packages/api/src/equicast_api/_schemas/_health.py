# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Models for the health routes."""

from typing import Literal

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"


class ReadyResponse(BaseModel):
    status: Literal["ready"] = "ready"
    version: str = Field(description="Version of the running service.")
