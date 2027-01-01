"""
fib_core
The Invariant Core Package for the FIB Universal Engine (1.0 -> 3 x 0.3333 + 0.0001).
"""

from fib_core.kernel import FIBKernel, SystemState
from fib_core.audit import audit_kernel

__all__ = ["FIBKernel", "SystemState", "audit_kernel"]
__version__ = "1.0.0"
