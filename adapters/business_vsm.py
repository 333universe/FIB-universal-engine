"""
adapters/business_vsm.py
Domain Branch 2: Viable System Model (VSM) Organization built on the FIBKernel.
Models VSM Systems 1-5 and converts customer/market shocks into strategic pivots.
"""

from typing import Any, Dict, Optional
from fib_core.kernel import FIBKernel, SystemState


def business_foundation(state: SystemState, directive: str) -> Dict[str, Any]:
    """Phi_1 (0.3333): VSM Systems 1 & 2 — Operational rules, compliance, and active offerings."""
    base_offerings = ["core_product_v1"]
    active_offerings = list(dict.fromkeys(base_offerings + state.emergent_capabilities))
    return {
        "rules": {
            "vsm_s1_s2_coordination": "ACTIVE",
            "compliance_status": "VERIFIED",
            "active_offerings": active_offerings,
        }
    }


def business_environment(state: SystemState, directive: str) -> Dict[str, Any]:
    """Phi_2 (0.3333): VSM Systems 3 & 4 — Internal resource audit & external market radar."""
    offerings = state.foundation_rules.get("active_offerings", [])
    return {
        "context": {
            "market_directive": directive,
            "current_offerings": offerings,
            "vsm_s3_s4_homeostasis": "BALANCED",
        }
    }


def business_structure(state: SystemState, directive: str) -> Dict[str, Any]:
    """Phi_3 (0.3333): VSM System 5 — Policy identity & market execution."""
    offerings = state.environment_context.get("current_offerings", [])
    directive_lower = directive.lower()

    if "churn" in directive_lower and "self_serve_onboarding" not in offerings:
        return {
            "output": f"FRICTION: '{directive}' exposed onboarding bottleneck.",
            "anomaly": {
                "type": "ALGEDONIC_PAIN",
                "pivot": "self_serve_onboarding",
                "delta_v": 0.90,
            },
        }

    if "enterprise" in directive_lower and "enterprise_sla_tier" not in offerings:
        return {
            "output": f"FRICTION: '{directive}' requires enterprise security & SLA.",
            "anomaly": {
                "type": "ALGEDONIC_OPPORTUNITY",
                "pivot": "enterprise_sla_tier",
                "delta_v": 0.85,
            },
        }

    return {
        "output": f"EXECUTED: '{directive}' delivered via {offerings}.",
        "anomaly": None,
    }


def business_algedonic(state: SystemState, signal: Dict[str, Any]) -> Optional[str]:
    """Algedonic Operator A(eps * Delta_V): Escalates edge signals to System 5 to launch pivots."""
    if signal.get("type") in ("ALGEDONIC_PAIN", "ALGEDONIC_OPPORTUNITY"):
        return signal.get("pivot")
    return None


def create_business_vsm(name: str = "FIB_VSM_Enterprise", epsilon: float = 0.0001) -> FIBKernel:
    """Factory function to instantiate a VSM-compliant business simulation."""
    return FIBKernel(
        name=name,
        foundation_fn=business_foundation,
        environment_fn=business_environment,
        structure_fn=business_structure,
        algedonic_handler=business_algedonic,
        epsilon=epsilon,
    )
