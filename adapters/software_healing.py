"""
adapters/software_healing.py
Domain Branch 4: Self-Healing Software Architecture built on the FIBKernel.
Models API contracts, telemetry routing, and automated circuit-breaker/schema patches.
"""

from typing import Any, Dict, Optional
from fib_core.kernel import FIBKernel, SystemState


def software_foundation(state: SystemState, request: str) -> Dict[str, Any]:
    """Phi_1 (0.3333): API schemas, security policies, and active resilience modules."""
    base_modules = ["schema_validator_v1", "rate_limiter"]
    active_modules = list(dict.fromkeys(base_modules + state.emergent_capabilities))
    return {
        "rules": {
            "api_contract": "STRICT",
            "active_modules": active_modules,
            "zero_trust_auth": True,
        }
    }


def software_environment(state: SystemState, request: str) -> Dict[str, Any]:
    """Phi_2 (0.3333): Telemetry bus, latency metrics, and payload context."""
    modules = state.foundation_rules.get("active_modules", [])
    return {
        "context": {
            "incoming_payload": request,
            "loaded_middleware": modules,
            "telemetry_status": "STREAMING",
        }
    }


def software_structure(state: SystemState, request: str) -> Dict[str, Any]:
    """Phi_3 (0.3333): Microservice execution or unhandled exception escalation."""
    modules = state.environment_context.get("loaded_middleware", [])
    req_lower = request.lower()

    if ("spike" in req_lower or "timeout" in req_lower) and "adaptive_circuit_breaker" not in modules:
        return {
            "output": f"DEGRADED: '{request}' caused upstream latency cascade.",
            "anomaly": {
                "type": "RUNTIME_EXCEPTION",
                "patch": "adaptive_circuit_breaker",
                "delta_v": 0.87,
            },
        }

    if ("schema_drift" in req_lower or "v2_field" in req_lower) and "dynamic_schema_adapter" not in modules:
        return {
            "output": f"REJECTED: '{request}' failed strict v1 payload validation.",
            "anomaly": {
                "type": "SCHEMA_MISMATCH",
                "patch": "dynamic_schema_adapter",
                "delta_v": 0.79,
            },
        }

    return {
        "output": f"200 OK: '{request}' served cleanly via {modules}.",
        "anomaly": None,
    }


def software_algedonic(state: SystemState, signal: Dict[str, Any]) -> Optional[str]:
    """Algedonic Operator A(eps * Delta_V): Deploys hot-patches from production anomalies."""
    if signal.get("type") in ("RUNTIME_EXCEPTION", "SCHEMA_MISMATCH"):
        return signal.get("patch")
    return None


def create_software_healing(name: str = "FIB_Self_Healing_Service", epsilon: float = 0.0001) -> FIBKernel:
    """Factory function to instantiate a self-healing microservice runtime."""
    return FIBKernel(
        name=name,
        foundation_fn=software_foundation,
        environment_fn=software_environment,
        structure_fn=software_structure,
        algedonic_handler=software_algedonic,
        epsilon=epsilon,
    )
