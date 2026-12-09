# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""The market data providers."""

from enum import StrEnum


class Provider(StrEnum):
    """A source of market data."""

    YAHOO_FINANCE = "yahoo_finance"
