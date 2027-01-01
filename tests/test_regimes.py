"""
tests/test_regimes.py
Automated Regime, Trajectory, Self-Referential & Nested VSM Tests for FIB Universal Engine v2.0.
"""

import unittest
from fib_core.kernel import FIBKernel
from fib_core.audit import audit_kernel
from adapters.ai_swarm import create_ai_swarm
from adapters.business_vsm import create_business_vsm
from adapters.bio_evolution import create_bio_evolution
from adapters.software_healing import create_software_healing
from adapters.nested_vsm import create_nested_vsm

class TestFIBRegimes(unittest.TestCase):

    def test_regime_1_frozen_equilibrium(self):
        """When epsilon = 0, algedonic emergence must be completely disabled."""
        frozen_swarm = create_ai_swarm(name="Frozen_Swarm", epsilon=0.0)
        frozen_swarm.step("Extract pricing from live web")
        res = frozen_swarm.step("Extract pricing from live web")

        self.assertEqual(res["emerged_this_cycle"], [])
        self.assertEqual(res["active_capabilities"], [])
        self.assertIn("FROZEN_EQUILIBRIUM", res["regime"])

        report = audit_kernel(frozen_swarm)
        self.assertFalse(report["compliant"])

    def test_regime_2_generative_emergence_all_adapters(self):
        """When epsilon = 0.0001, all four single-layer domain branches must self-adapt."""
        scenarios = [
            (create_ai_swarm(epsilon=0.0001), "Scrape live web data", "web_browser_agent"),
            (create_business_vsm(epsilon=0.0001), "High user churn spike", "self_serve_onboarding"),
            (create_bio_evolution(epsilon=0.0001), "Severe arid drought", "water_retention_cuticle"),
            (create_software_healing(epsilon=0.0001), "Traffic spike timeout", "adaptive_circuit_breaker"),
        ]

        for engine, shock_input, expected_trait in scenarios:
            r1 = engine.step(shock_input)
            self.assertIn(expected_trait, r1["emerged_this_cycle"])
            self.assertIn("GENERATIVE_EMERGENCE", r1["regime"])

            r2 = engine.step(shock_input)
            self.assertEqual(r2["emerged_this_cycle"], [])
            self.assertIn(expected_trait, r2["active_capabilities"])

            report = audit_kernel(engine)
            self.assertTrue(report["compliant"], f"{engine.name} failed audit: {report['warnings']}")

    def test_regime_3_chaotic_collapse(self):
        """When epsilon >= 0.5, the system must flag chaotic over-unconstrained operation."""
        chaotic_org = create_business_vsm(name="Chaotic_Startup", epsilon=0.6)
        res = chaotic_org.step("Standard operation")
        self.assertIn("CHAOTIC_COLLAPSE", res["regime"])

        report = audit_kernel(chaotic_org)
        self.assertFalse(report["compliant"])

    def test_fractal_vsm_parent_escalation(self):
        """Unresolved 0.0001 anomalies in a child kernel must escalate to the parent VSM layer."""
        parent_vsm = create_business_vsm(name="Parent_Enterprise", epsilon=0.0001)

        child_unit = FIBKernel(
            name="Local_Unit_S1",
            foundation_fn=lambda s, x: {"rules": {"unit_active": True}},
            environment_fn=lambda s, x: {"context": {"task": x}},
            structure_fn=lambda s, x: {
                "output": "Escalating unknown shock",
                "anomaly": {"type": "ALGEDONIC_OPPORTUNITY", "pivot": "enterprise_sla_tier"},
            },
            algedonic_handler=lambda s, sig: None,
            epsilon=0.0001,
            parent=parent_vsm,
        )

        child_res = child_unit.step("Enterprise client request")
        self.assertEqual(len(child_res["escalated_to_parent"]), 1)

        parent_res = parent_vsm.step("Review escalated signals")
        self.assertIn("enterprise_sla_tier", parent_res["emerged_this_cycle"])

    def test_orbital_trap_trajectory(self):
        """Audit must catch a system heading within bounds that fails to land within a resolution."""
        trapped_system = FIBKernel(
            name="Trapped_Loop",
            foundation_fn=lambda s, x: {"rules": {"active": True}},
            environment_fn=lambda s, x: {"context": {"input": x}},
            structure_fn=lambda s, x: {"output": "BLOCKED: Recurring unresolved friction"},
            algedonic_handler=lambda s, sig: None,
            epsilon=0.0001,
        )

        for _ in range(3):
            trapped_system.step("Unresolvable shock")

        report = audit_kernel(trapped_system)
        self.assertTrue(report["trajectory"]["heading_within"])
        self.assertFalse(report["trajectory"]["landing_within"])
        self.assertIn("ORBITAL_TRAP", report["trajectory"]["basin"])
        self.assertFalse(report["compliant"])

    def test_self_referential_audit(self):
        """The Topological Audit running inside a FIBKernel must evaluate itself as compliant."""
        target = create_ai_swarm(name="Target_Swarm", epsilon=0.0001)
        target.step("Analyze CSV")

        meta_audit_engine = FIBKernel(
            name="Self_Auditing_Meta_Kernel",
            foundation_fn=lambda s, k: {"rules": {"invariants": ["fit", "match", "add_up", "trajectory"]}},
            environment_fn=lambda s, k: {"context": {"target_system": k.name, "target_cycle": k.state.cycle}},
            structure_fn=lambda s, k: {"output": audit_kernel(k)},
            algedonic_handler=lambda s, sig: sig.get("upgrade"),
            epsilon=0.0001,
        )

        meta_step = meta_audit_engine.step(target)
        self.assertTrue(meta_step["output"]["compliant"])

        self_verdict = audit_kernel(meta_audit_engine)
        self.assertTrue(self_verdict["compliant"], f"Self-audit failed: {self_verdict['warnings']}")

    def test_v2_closed_loop_self_audit_healing(self):
        """With auto_audit=True, the kernel detects its own orbital trap and self-heals."""
        def adaptive_algedonic(state, signal):
            if signal.get("type") == "SELF_AUDIT_CORRECTION":
                return "trajectory_stabilizer_patch"
            return None

        self_healing_core = FIBKernel(
            name="V2_Autonomous_Kernel",
            foundation_fn=lambda s, x: {"rules": {"patches": list(s.emergent_capabilities)}},
            environment_fn=lambda s, x: {"context": {"input": x}},
            structure_fn=lambda s, x: {
                "output": (
                    "RESOLVED: Stabilized via emergent patch"
                    if "trajectory_stabilizer_patch" in s.emergent_capabilities
                    else "BLOCKED: Recurring unknown friction"
                )
            },
            algedonic_handler=adaptive_algedonic,
            epsilon=0.0001,
            auto_audit=True,
        )

        self_healing_core.step("Unknown shock")
        self_healing_core.step("Unknown shock")
        c3 = self_healing_core.step("Unknown shock")

        self.assertIn("trajectory_stabilizer_patch", c3["emerged_this_cycle"])

        c4 = self_healing_core.step("Unknown shock")
        self.assertIn("RESOLVED", c4["output"])
        self.assertTrue(c4["self_audit_compliant"])

    def test_nested_vsm_multi_layer_inheritance(self):
        """Nested VSM children escalate shocks up to Parent and inherit emerged policy top-down."""
        parent, children, meta_auditor = create_nested_vsm(
            enterprise_name="Test_VSM_Org",
            unit_names=["Alpha", "Beta"],
            epsilon=0.0001,
            auto_audit=True,
        )
        alpha, beta = children

        # Gen 1: Alpha hits shock and escalates 0.0001 remainder to Parent
        res_a1 = alpha.step("EU regulatory_shock")
        res_b1 = beta.step("Normal sync")
        res_p1 = parent.step("Gen 1 synthesis")

        self.assertEqual(len(res_a1["escalated_to_parent"]), 1)
        self.assertIn("RESOLVED", res_b1["output"])
        self.assertIn("cross_border_compliance_engine", res_p1["emerged_this_cycle"])

        # Gen 2: Both Alpha and Beta inherit Parent policy in Slot I and resolve shocks immediately
        res_a2 = alpha.step("EU regulatory_shock")
        res_b2 = beta.step("APAC regulatory_shock")
        parent.step("Gen 2 synthesis")
        meta_res = meta_auditor.step([parent, alpha, beta])

        self.assertIn("RESOLVED", res_a2["output"])
        self.assertIn("RESOLVED", res_b2["output"])
        self.assertTrue(meta_res["output"]["all_nodes_compliant"])
        self.assertTrue(meta_res["self_audit_compliant"])

if __name__ == "__main__":
    unittest.main()
