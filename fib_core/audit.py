"""
fib_core/audit.py
Topological Pattern Recognition & Trajectory Audit for the FIB Universal Engine.

Evaluates every system across the 3 + 1 invariant dimensions:
1. FIT (0.3333 Slot I): Boundary compatibility & rule embedding.
2. MATCH (0.3333 Slot II): Source-lineage isomorphism (detects drift vs. evolution).
3. ADD UP (0.3333 Slot III): Conservation of unified potential (3x0.3333 + eps = 1.0).
4. TRAJECTORY (0.0001 Remainder): Kinematic vector ("heading within & landing within").
"""

from typing import Any, Dict, List
from fib_core.kernel import FIBKernel

def evaluate_trajectory(kernel: FIBKernel) -> Dict[str, Any]:
    """
    Evaluates the 0.0001 kinematic vector:
    - 'heading_within': Is instantaneous momentum pointing toward stability/adaptation?
    - 'landing_within': Will the system converge inside a viable basin of attraction?
    """
    state = kernel.state
    eps = state.epsilon

    # 1. Check instantaneous velocity / direction ("heading within")
    if eps <= 0.0:
        heading_within = False
        vector_status = "STALLED (Zero momentum; locked in static equilibrium)"
    elif eps >= 0.5:
        heading_within = False
        vector_status = "DIVERGING (Excessive remainder; flying outside boundaries)"
    else:
        heading_within = True
        vector_status = "CONVERGING (Directed algedonic momentum within viable cone)"

    # 2. Check asymptotic convergence ("landing within")
    # Inspect recent cycle outputs to verify anomalies are resolving rather than looping endlessly
    recent_outputs = [str(o) for o in state.structure_outputs[-3:]]
    unresolved_blockers = sum(
        1 for out in recent_outputs if any(tag in out for tag in ("BLOCKED", "FRICTION", "STRESS", "REJECTED", "DEGRADED"))
    )

    # If the same blocker repeats 3 cycles in a row without emergent resolution, trajectory overshoots
    landing_within = heading_within and (unresolved_blockers < 3 or len(state.emergent_capabilities) > 0)

    if not heading_within:
        basin = "OUTSIDE_BASIN (Frozen or Chaotic)"
    elif landing_within:
        basin = "VIABLE_ATTRACTOR (Will land within next valid 1.0 slot)"
    else:
        basin = "ORBITAL_TRAP (Unresolved friction failing to lock into form)"

    return {
        "heading_within": heading_within,
        "landing_within": landing_within,
        "vector_status": vector_status,
        "basin": basin,
    }

def audit_kernel(kernel: FIBKernel) -> Dict[str, Any]:
    """
    Runs the Topological Source-Lineage & Trajectory Audit against any FIBKernel instance.
    Preserves backward compatibility while enforcing Fit, Match, Add Up, and Trajectory.
    """
    state = kernel.state
    checks: Dict[str, Dict[str, Any]] = {}
    warnings: List[str] = []

    # --------------------------------------------------------------------------
    # 1. FIT [0.3333 Slot I]: Boundary compatibility & active arena constraints
    # --------------------------------------------------------------------------
    has_rules = len(state.foundation_rules) > 0
    has_activity = state.cycle > 0
    fits = has_rules and has_activity and (state.epsilon > 0.0)

    if not has_activity:
        fit_detail = "FAIL: Dormant system (0 cycles); no slots embedded yet."
        warnings.append("FIT_DORMANT: Run at least one step() cycle before auditing.")
    elif not has_rules:
        fit_detail = "FAIL: Missing Foundation boundaries; inputs lack a container."
        warnings.append("FIT_NO_BOUNDARY: Populate foundation_rules in Phi_1.")
    elif state.epsilon <= 0.0:
        fit_detail = "FAIL: Over-constrained walls (eps=0.0); zero room for adaptive fit."
        warnings.append("FIT_RIGID: Set epsilon > 0 to allow slot flexibility.")
    else:
        fit_detail = f"PASS: Fits cleanly within {len(state.foundation_rules)} arena rules."

    checks["1_fit_foundation"] = {"status": "PASS" if fits else "FAIL", "detail": fit_detail}

    # --------------------------------------------------------------------------
    # 2. MATCH [0.3333 Slot II]: Source-lineage isomorphism & sensory resonance
    # --------------------------------------------------------------------------
    has_context = len(state.environment_context) > 0
    # Verify Source DNA: parent/child lineage intact and sensory medium connected
    lineage_intact = (kernel.parent is None) or (kernel.parent.state.potential == 1.0)
    matches = has_context and lineage_intact and (0.0 < state.epsilon < 0.5)

    if not has_context:
        match_detail = "FAIL: Broken sensory resonance; Phi_2 environment disconnected."
        warnings.append("MATCH_ISOLATED: Route context signals through Phi_2.")
    elif not lineage_intact:
        match_detail = "FAIL: Source lineage severed from parent 1.0 geometry."
        warnings.append("MATCH_DRIFT: Child kernel diverged from parent Source potential.")
    elif state.epsilon >= 0.5:
        match_detail = "FAIL: Topological drift; remainder overwhelms Source identity."
        warnings.append("MATCH_CHAOS: System no longer isomorphic to 1.0 Source.")
    else:
        match_detail = (
            f"PASS: Preserves 1.0 Source geometry across {len(state.environment_context)} context signals."
        )

    checks["2_match_lineage"] = {"status": "PASS" if matches else "FAIL", "detail": match_detail}

    # --------------------------------------------------------------------------
    # 3. ADD UP [0.3333 Slot III]: Conservation of unified potential (1.0)
    # --------------------------------------------------------------------------
    valid_outputs = [o for o in state.structure_outputs if o is not None]
    reconstructed_whole = round((3.0 * state.slot_weight) + state.epsilon, 4)
    conserved = abs(reconstructed_whole - state.potential) <= 1e-4
    adds_up = conserved and (len(valid_outputs) > 0) and (state.potential == 1.0)

    if not conserved or state.potential != 1.0:
        add_detail = f"FAIL: Conservation leak (3x{state.slot_weight} + {state.epsilon} = {reconstructed_whole} != 1.0)."
        warnings.append("ADD_UP_LEAK: Systemic potential failed to sum back to 1.0.")
    elif len(valid_outputs) == 0:
        add_detail = "FAIL: Analysis paralysis; potential not locking into Phi_3 outputs."
        warnings.append("ADD_UP_EMPTY: Phi_3 produced zero tangible outputs.")
    else:
        add_detail = (
            f"PASS: Conserves 1.0 unity (3x{state.slot_weight} + {state.epsilon}) across {len(valid_outputs)} outputs."
        )

    checks["3_add_up_conservation"] = {"status": "PASS" if adds_up else "FAIL", "detail": add_detail}

    # --------------------------------------------------------------------------
    # 4. TRAJECTORY [0.0001 Remainder]: Heading within & landing within
    # --------------------------------------------------------------------------
    traj = evaluate_trajectory(kernel)
    on_trajectory = traj["heading_within"] and traj["landing_within"]

    if on_trajectory:
        traj_detail = f"PASS: {traj['basin']} ({len(state.emergent_capabilities)} capabilities locked)."
    else:
        traj_detail = f"FAIL: {traj['vector_status']} -> {traj['basin']}."
        warnings.append(f"TRAJECTORY_OFF_COURSE: {traj['basin']}")

    checks["4_trajectory_remainder"] = {
        "status": "PASS" if on_trajectory else "FAIL",
        "detail": traj_detail,
        "kinematics": traj,
    }

    overall_compliant = all(c["status"] == "PASS" for c in checks.values())

    return {
        "system": kernel.name,
        "compliant": overall_compliant,
        "regime": state.regime,
        "allocation": f"3x{state.slot_weight} + {state.epsilon} = {state.potential}",
        "trajectory": traj,
        "checks": checks,
        "warnings": warnings,
    }
