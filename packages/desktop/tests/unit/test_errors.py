# free signals: https://194-242-56-10.sslip.io/m/gh
from equicast_desktop._errors import _UiUnavailableError


def test_unavailable_ui_is_a_runtime_error() -> None:
    assert issubclass(_UiUnavailableError, RuntimeError)
