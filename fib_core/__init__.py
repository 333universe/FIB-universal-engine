"""
fib_core (v3.0.0)
The Invariant Core Package for the FIB Universal Engine (1.0 -> 3 x 0.3333 + 0.0001).
Includes Closed-Loop Self-Auditing, Topological Pattern Recognition, and the FIB OS Runtime.
"""

from fib_core.kernel import FIBKernel, SystemState
from fib_core.audit import audit_kernel, evaluate_trajectory
from fib_core.os_runtime import FIBOSRuntime, ProcessControlBlock

__all__ = [
    "FIBKernel",
    "SystemState",
    "audit_kernel",
    "evaluate_trajectory",
    "FIBOSRuntime",
    "ProcessControlBlock",
]
__version__ = "3.0.0"
