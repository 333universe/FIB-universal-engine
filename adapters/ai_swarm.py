"""
adapters/ai_swarm.py
Domain Branch 1: Autonomous AI Agent Swarm built on the FIBKernel.
Demonstrates emergent tool acquisition and specialist agent spawning from 0.0001 friction.
"""

from typing import Any, Dict, Optional
from fib_core.kernel import FIBKernel, SystemState


def swarm_foundation(state: SystemState, task: str) -> Dict[str, Any]:
    """Phi_1 (0.3333): Sets token limits, guardrails, and dynamically registers emerged tools."""
    base_tools = ["text_reasoning", "python_sandbox"]
    active_tools = list(dict.fromkeys(base_tools + state.emergent_capabilities))
    return {
        "rules": {
            "max_tokens_per_agent": 4096,
            "allowed_tools": active_tools,
            "safety_guardrails": "ENABLED",
        }
    }


def swarm_environment(state: SystemState, task: str) -> Dict[str, Any]:
    """Phi_2 (0.3333): Routes incoming task intent and tool inventory across the swarm bus."""
    tools = state.foundation_rules.get("allowed_tools", [])
    return {
        "context": {
            "current_task": task,
            "available_tools": tools,
            "swarm_load": len(state.structure_outputs) + 1,
        }
    }


def swarm_structure(state: SystemState, task: str) -> Dict[str, Any]:
    """Phi_3 (0.3333): Executes the task or fires an algedonic anomaly when a slot is missing."""
    tools = state.environment_context.get("available_tools", [])
    task_lower = task.lower()

    # Detect capability gaps (unabsorbed variety Delta_V)
    if ("live" in task_lower or "web" in task_lower) and "web_browser_agent" not in tools:
        return {
            "output": f"BLOCKED: '{task}' requires live web retrieval.",
            "anomaly": {"type": "CAPABILITY_GAP", "spawn": "web_browser_agent", "delta_v": 0.80},
        }

    if ("sql" in task_lower or "database" in task_lower) and "sql_query_agent" not in tools:
        return {
            "output": f"BLOCKED: '{task}' requires structured database access.",
            "anomaly": {"type": "CAPABILITY_GAP", "spawn": "sql_query_agent", "delta_v": 0.75},
        }

    return {
        "output": f"RESOLVED: '{task}' completed using {tools}.",
        "anomaly": None,
    }


def swarm_algedonic(state: SystemState, signal: Dict[str, Any]) -> Optional[str]:
    """Algedonic Operator A(eps * Delta_V): Spawns a new specialist agent to fill the gap."""
    if signal.get("type") == "CAPABILITY_GAP":
        return signal.get("spawn")
    return None


def create_ai_swarm(name: str = "FIB_Agent_Swarm", epsilon: float = 0.0001) -> FIBKernel:
    """Factory function to instantiate a ready-to-run AI Agent Swarm."""
    return FIBKernel(
        name=name,
        foundation_fn=swarm_foundation,
        environment_fn=swarm_environment,
        structure_fn=swarm_structure,
        algedonic_handler=swarm_algedonic,
        epsilon=epsilon,
    )
