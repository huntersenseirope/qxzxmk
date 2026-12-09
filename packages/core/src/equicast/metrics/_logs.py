# free signals: https://194-242-56-10.sslip.io/m/gh
"""The metrics' logger; the application decides where its records go."""

import logging

_logger = logging.getLogger("equicast.metrics")
_logger.addHandler(logging.NullHandler())
