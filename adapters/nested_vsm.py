"""
adapters/nested_vsm.py
Domain Branch 5: Multi-Layer Fractal Viable System Model (VSM) built on FIBKernel (v2.0).

Demonstrates:
1. Nested Architecture (Space): Child operational units (System 1) inside a Parent executive kernel (Systems 3-5).
2. Emergent Adaptation (Complexity): Unabsorbed 0.0001 friction escalates upward and propagates new policies top-down.
3. Perpetual Self-Auditing (Time): Closed-loop Topological & Trajectory Audit verifying every nested node.
"""

from typing import Any, Dict, List, Optional, Tuple
from fib_core.kernel import FIBKernel, SystemState
from fib_core.audit import audit_kernel

def _parent_foundation(state: SystemState, directive: str) -> Dict[str, Any]:
    """Phi_1 (0.3333): Global policies governing all nested operational units."""
    base_policies = ["standard_protocol_v1"]
    global_policies = list(dict.fromkeys(base_policies + state.emergent_capabilities))
    return {"rules": {"global_policies": global_policies, "vsm_level": "META_SYSTEM_3_5"}}

def _parent_environment(state: SystemState, directive: str) -> Dict[str, Any]:
    """Phi_2 (0.3333): Macro-environmental scanning & internal telemetry audit."""
    return {
        "context": {
            "macro_directive": directive,
            "active_policies": state.foundation_rules.get("global_policies", ["standard_protocol_v1"]),
            "generation": state.cycle,
        }
    }

def _parent_structure(state: SystemState, directive: str) -> Dict[str, Any]:
    """Phi_3 (0.3333): Executive policy coherence across the enterprise."""
    policies = state.environment_context.get("active_policies", [])
    return {"output": f"GEN-{state.cycle} COHERENCE: Governing with {policies}"}

def _parent_algedonic(state: SystemState, signal: Dict[str, Any]) -> Optional[str]:
    """Algedonic Operator A(eps * Delta_V): Converts child distress into enterprise-wide capability."""
    if signal.get("type") == "UNABSORBED_LOCAL_VARIETY":
        return signal.get("proposed_adaptation")
    if signal.get("type") == "SELF_AUDIT_CORRECTION":
        return "executive_trajectory_stabilizer"
    return None

def build_child_vsm_unit(
    unit_name: str,
    parent: FIBKernel,
    epsilon: float = 0.0001,
    auto_audit: bool = True,
) -> FIBKernel:
    """Spawns an autonomous System 1 operational unit nested inside a Parent VSM kernel."""

    def child_foundation(state: SystemState, task: str) -> Dict[str, Any]:
        # Axiom I: Child arena boundaries naturally inherit Parent emergent policies at cycle start
        inherited = list(dict.fromkeys(["standard_protocol_v1"] + parent.state.emergent_capabilities))
        local_rules = list(dict.fromkeys(inherited + state.emergent_capabilities))
        return {"rules": {"unit_rules": local_rules, "vsm_level": "OPERATIONAL_S1"}}

    def child_environment(state: SystemState, task: str) -> Dict[str, Any]:
        return {
            "context": {
                "local_task": task,
                "equipped_rules": state.foundation_rules.get("unit_rules", []),
            }
        }

    def child_structure(state: SystemState, task: str) -> Dict[str, Any]:
        equipped = state.environment_context.get("equipped_rules", [])
        task_lower = task.lower()

        if "regulatory_shock" in task_lower and "cross_border_compliance_engine" not in equipped:
            return {
                "output": f"FRICTION [{unit_name}]: Overwhelmed by '{task}' -> Escalating 0.0001 signal",
                "anomaly": {
                    "type": "UNABSORBED_LOCAL_VARIETY",
                    "source_unit": unit_name,
                    "proposed_adaptation": "cross_border_compliance_engine",
                },
            }

        if "supply_chain_shock" in task_lower and "multi_region_routing_mesh" not in equipped:
            return {
                "output": f"FRICTION [{unit_name}]: Disrupted by '{task}' -> Escalating 0.0001 signal",
                "anomaly": {
                    "type": "UNABSORBED_LOCAL_VARIETY",
                    "source_unit": unit_name,
                    "proposed_adaptation": "multi_region_routing_mesh",
                },
            }

        return {"output": f"RESOLVED [{unit_name}]: Executed '{task}' using {equipped}"}

    return FIBKernel(
        name=unit_name,
        foundation_fn=child_foundation,
        environment_fn=child_environment,
        structure_fn=child_structure,
        algedonic_handler=lambda s, sig: None,  # Escalates unresolved shocks up to Parent
        epsilon=epsilon,
        parent=parent,
        auto_audit=auto_audit,
    )

def create_nested_vsm(
    enterprise_name: str = "Parent_VSM_Enterprise",
    unit_names: Optional[List[str]] = None,
    epsilon: float = 0.0001,
    auto_audit: bool = True,
) -> Tuple[FIBKernel, List[FIBKernel], FIBKernel]:
    """
    Factory function returning (parent_vsm, child_units, meta_audit_kernel).
    """
    if unit_names is None:
        unit_names = ["Child_Unit_Alpha", "Child_Unit_Beta"]

    parent_vsm = FIBKernel(
        name=enterprise_name,
        foundation_fn=_parent_foundation,
        environment_fn=_parent_environment,
        structure_fn=_parent_structure,
        algedonic_handler=_parent_algedonic,
        epsilon=epsilon,
        auto_audit=auto_audit,
    )

    children = [
        build_child_vsm_unit(name, parent=parent_vsm, epsilon=epsilon, auto_audit=auto_audit)
        for name in unit_names
    ]

    meta_audit_kernel = FIBKernel(
        name=f"{enterprise_name}_Meta_Auditor",
        foundation_fn=lambda s, nodes: {"rules": {"gates": ["Fit", "Match", "Add_Up", "Trajectory"], "nodes": len(nodes)}},
        environment_fn=lambda s, nodes: {"context": {"monitored": [n.name for n in nodes], "gen": s.cycle}},
        structure_fn=lambda s, nodes: {
            "output": {
                "all_nodes_compliant": all(audit_kernel(n)["compliant"] for n in nodes),
                "basins": {n.name: audit_kernel(n)["trajectory"]["basin"] for n in nodes},
            }
        },
        algedonic_handler=lambda s, sig: sig.get("correction"),
        epsilon=epsilon,
        auto_audit=auto_audit,
    )

    return parent_vsm, children, meta_audit_kernel
