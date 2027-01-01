"""
fib_core (v2.0.0)
The Invariant Core Package for the FIB Universal Engine (1.0 -> 3 x 0.3333 + 0.0001).
Includes Closed-Loop Self-Auditing and Topological/Trajectory Pattern Recognition.
"""

from fib_core.kernel import FIBKernel, SystemState
from fib_core.audit import audit_kernel, evaluate_trajectory

__all__ = ["FIBKernel", "SystemState", "audit_kernel", "evaluate_trajectory"]
__version__ = "2.0.0"
