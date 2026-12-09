# free signals: https://194-242-56-10.sslip.io/m/gh
"""The market package's logger; the application decides where its records go."""

import logging

_logger = logging.getLogger("equicast.market")
_logger.addHandler(logging.NullHandler())
