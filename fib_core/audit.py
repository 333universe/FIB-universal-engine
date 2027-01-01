"""
fib_core/audit.py
Automated 5-Point FIB Standard Compliance & Failure-Mode Diagnostic.
"""

from typing import Any, Dict, List
from fib_core.kernel import FIBKernel


def audit_kernel(kernel: FIBKernel) -> Dict[str, Any]:
    """
    Runs the 5-point FIB Standard Compliance Checklist against any FIBKernel instance
    and diagnoses structural, environmental, or algedonic failure modes.
    """
    state = kernel.state
    checks: Dict[str, Dict[str, Any]] = {}
    warnings: List[str] = []

    # 1. [1.0] SOURCE CHECK: Unified potential & execution activity
    has_potential = state.potential > 0 and state.cycle > 0
    checks["1.0_source"] = {
        "status": "PASS" if has_potential else "FAIL",
        "detail": f"Cycle {state.cycle} active at potential {state.potential}"
        if has_potential
        else "Failure mode: Dormant or aimless state (0 cycles executed).",
    }
    if not has_potential:
        warnings.append("SOURCE_DORMANT: Run at least one step() cycle before auditing.")

    # 2. [0.3333] FOUNDATION CHECK (Phi_1): Arena rules & boundaries
    has_rules = len(state.foundation_rules) > 0
    is_over_constrained = state.epsilon <= 0.0
    if not has_rules:
        f_status = "FAIL"
        f_detail = "Failure mode: Missing Foundation rules (Chaos risk)."
        warnings.append("FOUNDATION_MISSING: No rules registered in Phi_1.")
    elif is_over_constrained:
        f_status = "WARN"
        f_detail = "Failure mode: 100% rigid boundaries (eps=0; zero emergence possible)."
        warnings.append("FOUNDATION_RIGID: Set epsilon > 0 to unlock adaptation.")
    else:
        f_status = "PASS"
        f_detail = f"{len(state.foundation_rules)} active boundary rules with open flexibility."
    checks["0.3333_foundation"] = {"status": f_status, "detail": f_detail}

    # 3. [0.3333] ENVIRONMENT CHECK (Phi_2): Sensory medium & context routing
    has_context = len(state.environment_context) > 0
    checks["0.3333_environment"] = {
        "status": "PASS" if has_context else "FAIL",
        "detail": f"{len(state.environment_context)} active context signals routed."
        if has_context
        else "Failure mode: Siloed isolation; parts lack a shared medium.",
    }
    if not has_context:
        warnings.append("ENVIRONMENT_ISOLATED: Populate environment_context in Phi_2.")

    # 4. [0.3333] STRUCTURE CHECK (Phi_3): Tangible locked-in outputs
    valid_outputs = [o for o in state.structure_outputs if o is not None]
    has_structure = len(valid_outputs) > 0
    checks["0.3333_structure"] = {
        "status": "PASS" if has_structure else "FAIL",
        "detail": f"{len(valid_outputs)} tangible outputs compiled."
        if has_structure
        else "Failure mode: Analysis paralysis; open blanks never locked into form.",
    }
    if not has_structure:
        warnings.append("STRUCTURE_EMPTY: Phi_3 is not producing concrete outputs.")

    # 5. [0.0001] REMAINDER CHECK (epsilon): Algedonic bus & emergence health
    if state.epsilon <= 0.0:
        r_status = "FAIL"
        r_detail = "Failure mode: Suppressed remainder (eps=0); system frozen in equilibrium."
        warnings.append("REMAINDER_ZERO: Algedonic channel disabled.")
    elif state.epsilon >= 0.5:
        r_status = "FAIL"
        r_detail = f"Failure mode: Excessive remainder (eps={state.epsilon}); chaotic collapse."
        warnings.append("REMAINDER_OVERFLOW: Reduce epsilon below 0.5 to preserve structure.")
    else:
        r_status = "PASS"
        r_detail = (
            f"Healthy asymmetry (eps={state.epsilon}); "
            f"{len(state.emergent_capabilities)} capabilities emerged."
        )
    checks["0.0001_remainder"] = {"status": r_status, "detail": r_detail}

    overall_compliant = all(c["status"] == "PASS" for c in checks.values())

    return {
        "system": kernel.name,
        "compliant": overall_compliant,
        "regime": state.regime,
        "allocation": f"3x{state.slot_weight} + {state.epsilon} = {state.potential}",
        "checks": checks,
        "warnings": warnings,
    }
