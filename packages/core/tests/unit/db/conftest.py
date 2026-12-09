# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from pathlib import Path

import pytest

from equicast._db import Database


@pytest.fixture
def database(tmp_path: Path) -> Database:
    return Database(tmp_path / "test.db")
