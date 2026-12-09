# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import sys

import cornea
import pytest

from tests.unit.fakes import FakeShell


@pytest.fixture
def shell_on_windows(monkeypatch: pytest.MonkeyPatch) -> type[FakeShell]:
    FakeShell.instances = []
    monkeypatch.setattr(sys, "platform", "win32")
    monkeypatch.setattr(cornea, "Shell", FakeShell)
    return FakeShell
