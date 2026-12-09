# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from equicast.screener._db import _models


def test_package_exports_the_tables() -> None:
    assert _models.__all__ == ["_Base", "_InstrumentTable", "_MetaTable"]
