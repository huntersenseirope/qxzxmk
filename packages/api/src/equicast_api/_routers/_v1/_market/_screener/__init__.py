# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""The Screener, served under ``/api/v1/market/screener``."""

from fastapi import APIRouter

from equicast_api._routers._v1._market._screener import (
    _lists,
    _query,
    _scope,
    _status,
    _ticker_request,
)

router = APIRouter()
router.include_router(_query.router)
router.include_router(_lists.router)
router.include_router(_scope.router)
router.include_router(_status.router)
router.include_router(_ticker_request.router)

__all__ = ["router"]
