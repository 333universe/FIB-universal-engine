"""
fib_core/kernel.py (v2.0)
The Universal Fill-in-the-Blank (FIB) Recursive State Machine with Closed-Loop Self-Auditing.

Implements:
    Psi_{n+1} = Sum_{i=1..3} [ ((1 - eps) / 3) * Phi_i(Psi_n) ] + A(eps * Delta_V_n)
"""

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional

@dataclass
class SystemState:
    """Holds the unified potential (1.0) and active slot states across cycles."""
    cycle: int = 0
    potential: float = 1.0
    epsilon: float = 0.0001  # Irreducible remainder constant
    foundation_rules: Dict[str, Any] = field(default_factory=dict)
    environment_context: Dict[str, Any] = field(default_factory=dict)
    structure_outputs: List[Any] = field(default_factory=list)
    algedonic_queue: List[Dict[str, Any]] = field(default_factory=list)
    emergent_capabilities: List[str] = field(default_factory=list)

    @property
    def slot_weight(self) -> float:
        """Calculates (1 - epsilon) / 3 = 0.3333 for each structural slot."""
        return round((self.potential - self.epsilon) / 3.0, 6)

    @property
    def regime(self) -> str:
        """Identifies which mathematical regime the system is currently operating in."""
        if self.epsilon <= 0.0:
            return "FROZEN_EQUILIBRIUM (Zero Remainder)"
        if self.epsilon >= 0.5:
            return "CHAOTIC_COLLAPSE (Over-Unconstrained)"
        return "GENERATIVE_EMERGENCE (FIB Sweet Spot)"

SlotFunction = Callable[[SystemState, Any], Dict[str, Any]]
AlgedonicOperator = Callable[[SystemState, Dict[str, Any]], Optional[str]]

class FIBKernel:
    """
    Invariant Universal Core Engine (v2.0).
    Supports optional closed-loop self-auditing (`auto_audit=True`), wiring the
    Topological & Trajectory Audit directly into the 0.0001 algedonic reflex bus.
    """

    def __init__(
        self,
        name: str,
        foundation_fn: SlotFunction,
        environment_fn: SlotFunction,
        structure_fn: SlotFunction,
        algedonic_handler: AlgedonicOperator,
        epsilon: float = 0.0001,
        parent: Optional["FIBKernel"] = None,
        auto_audit: bool = False,
    ):
        if not (0.0 <= epsilon <= 1.0):
            raise ValueError("Epsilon (remainder) must be between 0.0 and 1.0.")

        self.name = name
        self.foundation_fn = foundation_fn
        self.environment_fn = environment_fn
        self.structure_fn = structure_fn
        self.algedonic_handler = algedonic_handler
        self.state = SystemState(epsilon=epsilon)
        self.parent = parent
        self.auto_audit = auto_audit
        self.history: List[Dict[str, Any]] = []

    def emit_algedonic(self, signal: Dict[str, Any]) -> None:
        """Injects an unabsorbed variety signal (Delta_V) into the 0.0001 bus."""
        self.state.algedonic_queue.append(signal)

    def _process_algedonic_bus(self) -> tuple[List[str], List[Dict[str, Any]]]:
        """Drains the 0.0001 remainder queue via the Algedonic Operator A(eps * Delta_V)."""
        emerged: List[str] = []
        escalated: List[Dict[str, Any]] = []

        if self.state.epsilon > 0.0:
            while self.state.algedonic_queue:
                signal = self.state.algedonic_queue.pop(0)
                new_capability = self.algedonic_handler(self.state, signal)

                if new_capability:
                    if new_capability not in self.state.emergent_capabilities:
                        self.state.emergent_capabilities.append(new_capability)
                        emerged.append(new_capability)
                elif self.parent is not None:
                    self.parent.emit_algedonic(signal)
                    escalated.append(signal)
        else:
            self.state.algedonic_queue.clear()

        return emerged, escalated

    def step(
        self,
        raw_input: Any,
        external_shock: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Executes one complete 1.0 -> (3 x 0.3333) + 0.0001 recursive cycle."""
        self.state.cycle += 1
        w = self.state.slot_weight

        # 1. SLOT I (0.3333): Foundation — Arena, rules, and VSM Systems 1-2
        f_res = self.foundation_fn(self.state, raw_input)
        self.state.foundation_rules.update(f_res.get("rules", {}))

        # 2. SLOT II (0.3333): Environment — Context, sensory audit, VSM Systems 3-4
        e_res = self.environment_fn(self.state, raw_input)
        self.state.environment_context.update(e_res.get("context", {}))

        # 3. SLOT III (0.3333): Structure — Execution, identity, VSM System 5
        s_res = self.structure_fn(self.state, raw_input)
        output = s_res.get("output")
        self.state.structure_outputs.append(output)

        # 4. REMAINDER (0.0001): Algedonic Bus — Captures edge friction (Delta_V_n)
        if s_res.get("anomaly"):
            self.emit_algedonic(s_res["anomaly"])
        if external_shock:
            self.emit_algedonic(external_shock)

        emerged, escalated = self._process_algedonic_bus()

        # 5. CLOSED-LOOP SELF-AUDIT (v2.0): Inline Topological & Trajectory Immune Reflex
        self_audit_verdict = None
        if self.auto_audit:
            from fib_core.audit import audit_kernel

            self_audit_verdict = audit_kernel(self)
            if not self_audit_verdict["compliant"]:
                # Automatically clamp chaotic drift back to the 0.0001 FIB sweet spot
                if self.state.epsilon >= 0.5:
                    self.state.epsilon = 0.0001

                # Inject corrective algedonic signal for any failed topological gate
                for warn in self_audit_verdict["warnings"]:
                    self.emit_algedonic({
                        "type": "SELF_AUDIT_CORRECTION",
                        "warning": warn,
                        "trajectory": self_audit_verdict["trajectory"]["basin"],
                    })

                # Process immediate immune response
                immune_emerged, immune_escalated = self._process_algedonic_bus()
                emerged.extend(immune_emerged)
                escalated.extend(immune_escalated)

        record = {
            "system": self.name,
            "cycle": self.state.cycle,
            "regime": self.state.regime,
            "allocation": f"3x{w} + {self.state.epsilon} = {self.state.potential}",
            "output": output,
            "emerged_this_cycle": emerged,
            "escalated_to_parent": escalated,
            "active_capabilities": list(self.state.emergent_capabilities),
            "self_audit_compliant": self_audit_verdict["compliant"] if self_audit_verdict else None,
        }
        self.history.append(record)
        return record
