# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""InstrumentDetails model."""

from dataclasses import dataclass


@dataclass(frozen=True)
class InstrumentDetails:
    """The identifying details of one security, as shown on its own page."""

    symbol: str
    name: str = ""
    exchange: str = ""
    quote_type: str = ""
    isin: str = ""
    tax_domicile: str = ""
    website: str = ""
