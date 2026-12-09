# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Errors of licensing the Pro add-ons."""

from __future__ import annotations

from equicast.errors._base import EquiCastError, ValidationError


class NoAddonsError(EquiCastError):
    """Raised when a license action needs add-ons and none are installed."""


class LicenseError(ValidationError):
    """Raised when a license unlocks none of the installed add-ons."""
