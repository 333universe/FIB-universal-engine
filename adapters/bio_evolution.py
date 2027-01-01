"""
adapters/bio_evolution.py
Domain Branch 3: Biological Evolution & Niche Adaptation built on the FIBKernel.
Models genetic expression, ecological selection, and emergent traits from 0.0001 mutations.
"""

from typing import Any, Dict, Optional
from fib_core.kernel import FIBKernel, SystemState


def bio_foundation(state: SystemState, stimulus: str) -> Dict[str, Any]:
    """Phi_1 (0.3333): Cellular homeostasis, genetic code, and expressed adaptive traits."""
    base_traits = ["cellular_respiration", "homeostatic_membrane"]
    expressed_traits = list(dict.fromkeys(base_traits + state.emergent_capabilities))
    return {
        "rules": {
            "genetic_integrity": "STABLE",
            "expressed_traits": expressed_traits,
            "metabolic_floor": 1.0,
        }
    }


def bio_environment(state: SystemState, stimulus: str) -> Dict[str, Any]:
    """Phi_2 (0.3333): Ecological niche conditions, climate pressure, and nutrient gradients."""
    traits = state.foundation_rules.get("expressed_traits", [])
    return {
        "context": {
            "environmental_pressure": stimulus,
            "active_phenotype": traits,
            "generation": state.cycle,
        }
    }


def bio_structure(state: SystemState, stimulus: str) -> Dict[str, Any]:
    """Phi_3 (0.3333): Organism survival & reproduction or mutation stress signal."""
    traits = state.environment_context.get("active_phenotype", [])
    pressure = stimulus.lower()

    if ("drought" in pressure or "arid" in pressure) and "water_retention_cuticle" not in traits:
        return {
            "output": f"STRESS: '{stimulus}' threatens hydration balance.",
            "anomaly": {
                "type": "SELECTION_PRESSURE",
                "mutation": "water_retention_cuticle",
                "delta_v": 0.88,
            },
        }

    if ("toxin" in pressure or "salinity" in pressure) and "osmotic_efflux_pump" not in traits:
        return {
            "output": f"STRESS: '{stimulus}' disrupts cellular ion gradient.",
            "anomaly": {
                "type": "SELECTION_PRESSURE",
                "mutation": "osmotic_efflux_pump",
                "delta_v": 0.92,
            },
        }

    return {
        "output": f"THRIVING: Organism adapted to '{stimulus}' via {traits}.",
        "anomaly": None,
    }


def bio_algedonic(state: SystemState, signal: Dict[str, Any]) -> Optional[str]:
    """Algedonic Operator A(eps * Delta_V): Locks beneficial 0.0001 mutations into the genome."""
    if signal.get("type") == "SELECTION_PRESSURE":
        return signal.get("mutation")
    return None


def create_bio_evolution(name: str = "FIB_Bio_Organism", epsilon: float = 0.0001) -> FIBKernel:
    """Factory function to instantiate a biological niche-adaptation simulation."""
    return FIBKernel(
        name=name,
        foundation_fn=bio_foundation,
        environment_fn=bio_environment,
        structure_fn=bio_structure,
        algedonic_handler=bio_algedonic,
        epsilon=epsilon,
    )
