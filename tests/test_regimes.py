"""
tests/test_regimes.py
Automated Regime Verification & Fractal Nesting Tests for the FIB Universal Engine.

Verifies:
1. Regime 1 (eps = 0.0): Frozen equilibrium — zero emergence under shock.
2. Regime 2 (eps = 0.0001): Generative emergence — algedonic loop adapts & complies.
3. Regime 3 (eps >= 0.5): Chaotic collapse — over-unconstrained regime detection.
4. Fractal Recursion: Child VSM unit escalating unresolved 0.0001 signals to parent.
"""

import unittest
from fib_core.kernel import FIBKernel
from fib_core.audit import audit_kernel
from adapters.ai_swarm import create_ai_swarm
from adapters.business_vsm import create_business_vsm
from adapters.bio_evolution import create_bio_evolution
from adapters.software_healing import create_software_healing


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
        """When epsilon = 0.0001, all four domain branches must self-adapt and pass audit."""
        scenarios = [
            (create_ai_swarm(epsilon=0.0001), "Scrape live web data", "web_browser_agent"),
            (create_business_vsm(epsilon=0.0001), "High user churn spike", "self_serve_onboarding"),
            (create_bio_evolution(epsilon=0.0001), "Severe arid drought", "water_retention_cuticle"),
            (create_software_healing(epsilon=0.0001), "Traffic spike timeout", "adaptive_circuit_breaker"),
        ]

        for engine, shock_input, expected_trait in scenarios:
            # Cycle 1: Hits shock and triggers 0.0001 algedonic adaptation
            r1 = engine.step(shock_input)
            self.assertIn(expected_trait, r1["emerged_this_cycle"])
            self.assertIn("GENERATIVE_EMERGENCE", r1["regime"])

            # Cycle 2: Uses newly locked-in 0.3333 capability to resolve cleanly
            r2 = engine.step(shock_input)
            self.assertEqual(r2["emerged_this_cycle"], [])
            self.assertIn(expected_trait, r2["active_capabilities"])

            # Verify 5-Point FIB Standard Compliance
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

        # Child unit handles local tasks, but escalates enterprise-level shocks upward
        child_unit = FIBKernel(
            name="Local_Unit_S1",
            foundation_fn=lambda s, x: {"rules": {"unit_active": True}},
            environment_fn=lambda s, x: {"context": {"task": x}},
            structure_fn=lambda s, x: {
                "output": "Escalating unknown shock",
                "anomaly": {"type": "ALGEDONIC_OPPORTUNITY", "pivot": "enterprise_sla_tier"},
            },
            algedonic_handler=lambda s, sig: None,  # Child cannot solve locally
            epsilon=0.0001,
            parent=parent_vsm,
        )

        child_res = child_unit.step("Enterprise client request")
        self.assertEqual(len(child_res["escalated_to_parent"]), 1)

        # Parent processes the escalated 0.0001 remainder on its next cycle
        parent_res = parent_vsm.step("Review escalated signals")
        self.assertIn("enterprise_sla_tier", parent_res["emerged_this_cycle"])


if __name__ == "__main__":
    unittest.main()

