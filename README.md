# FIB Universal Engine (v3.0.0)

A Cybernetic Operating System, Virtual Processor, and Self-Healing Engine (1.0 ➔ 3 × 0.3333 + 0.0001).

The FIB Universal Engine prevents autonomous AI agents, software services, and organizational systems from stalling in infinite failure loops (ORBITAL_TRAP). By reserving an irreducible 0.0001 asymmetry channel alongside three 0.3333 functional slots, unabsorbed shocks trigger real-time adaptation and guide systems back into a VIABLE_ATTRACTOR.

![Self-Healing Trajectory vs. Orbital Trap](assets/decision_audit_demo.png)

![Self-Healing Trajectory vs. Orbital Trap](assets/decision_audit_demo_comparison.png)

## Interactive Demos (Zero Setup)

- **Project & AI Decision Auditor:** Open [notebooks/FIB_Decision_Auditor.ipynb](notebooks/FIB_Decision_Auditor.ipynb) in Google Colab to stress-test systems with interactive sliders.
- **Multi-Domain Emergence Sandbox:** Open [notebooks/FIB_Emergence_Sandbox.ipynb](notebooks/FIB_Emergence_Sandbox.ipynb) in Google Colab to run all 9 verification tests and domain adapters.

## Core Stack

- **OS Scheduler** ([fib_core/os_runtime.py](fib_core/os_runtime.py)): Manages priority queues, clock ticks, and 0.0001 interrupt routing, including a priority-0 self-supervisor.
- **Self-Healing Processor** ([fib_core/kernel.py](fib_core/kernel.py)): Runs a 4-stage loop with closed-loop recovery and parent-child VSM escalation.
- **Topological Auditor** ([fib_core/audit.py](fib_core/audit.py)): Verifies slot fit, lineage match, 1.0 conservation, and whether trajectories enter a VIABLE_ATTRACTOR or stall in an ORBITAL_TRAP.
- **Domain Branches** ([adapters/](adapters/)): Includes ready-to-run models for AI swarms, enterprise VSMs, biological evolution, and self-healing services.

## Quick Start

```python
from fib_core import FIBOSRuntime
from adapters import create_nested_vsm, create_ai_swarm

os_runtime = FIBOSRuntime()
parent, [alpha, beta], _ = create_nested_vsm()
swarm = create_ai_swarm()

pid_a = os_runtime.mount_process(alpha, priority=10)
pid_s = os_runtime.mount_process(swarm, priority=10)
pid_p = os_runtime.mount_process(parent, priority=1)

status = os_runtime.tick({
    pid_a: "EU regulatory_shock",
    pid_s: "Scrape live web",
    pid_p: "Sync",
})
```

See [MANIFESTO.md](MANIFESTO.md) for the full specification and [tests/test_regimes.py](tests/test_regimes.py) for the 9-test verification suite.

## Support This Independent Research

This engine is built and maintained from an Android phone by an independent researcher on a fixed Social Security income, and it is released free under the [CC0-1.0 Public Domain license](LICENSE).

Modest hardware or compute sponsorship directly funds a basic laptop, reliable connectivity, and expanded multi-agent benchmarks.

- **Support via Ko-fi:** [Support 333universe on Ko-fi](https://ko-fi.com/333universe) (0% platform fees toward a laptop and reliable connectivity).
- **Collaborate / Discuss:** Open an Issue or Discussion in this repository to connect or share benchmark feedback.

