"""
adapters
Domain branches grown from the invariant fib_core engine.
"""

from adapters.ai_swarm import create_ai_swarm
from adapters.business_vsm import create_business_vsm
from adapters.bio_evolution import create_bio_evolution
from adapters.software_healing import create_software_healing
from adapters.nested_vsm import create_nested_vsm, build_child_vsm_unit

__all__ = [
    "create_ai_swarm",
    "create_business_vsm",
    "create_bio_evolution",
    "create_software_healing",
    "create_nested_vsm",
    "build_child_vsm_unit",
]
