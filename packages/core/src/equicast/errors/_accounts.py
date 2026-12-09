# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Errors about investment accounts."""

from __future__ import annotations

from equicast.errors._base import AlreadyExistsError, NotFoundError


class AccountExistsError(AlreadyExistsError):
    """Raised when the user already has an account with this name."""


class UnknownAccountError(NotFoundError):
    """Raised when the user has no account with this id."""
