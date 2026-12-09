# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Errors about holdings."""

from __future__ import annotations

from equicast.errors._base import AlreadyExistsError, NotFoundError


class HoldingExistsError(AlreadyExistsError):
    """Raised when the account already holds this ticker."""


class UnknownHoldingError(NotFoundError):
    """Raised when a holding to move is not in the account or the pie."""
