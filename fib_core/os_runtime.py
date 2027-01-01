"""
fib_core/os_runtime.py (v3.0)
The FIB Cybernetic Operating System (OS) Runtime, Process Scheduler & Interrupt Bus.

Elevates FIBKernel from a single-cycle state machine into a full Process / Processor / OS:
- PROCESS: Registered domain workloads & nested VSM trees mounted into the OS.
- PROCESSOR: Executes deterministic 4-stage FIB instruction cycles (Fit, Match, AddUp, IRQ).
- OS KERNEL: Manages system clock ticks, routes 0.0001 algedonic interrupts (IRQs) between
  child and parent processes, and enforces topological immune scheduling via audit_kernel().
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from fib_core.kernel import FIBKernel
from fib_core.audit import audit_kernel

@dataclass
class ProcessControlBlock:
    """OS Process Control Block (PCB) tracking a mounted FIBKernel process."""
    pid: int
    kernel: FIBKernel
    priority: int = 1  # Higher number runs earlier; children typically run before parents
    status: str = "READY"  # READY, RUNNING, HEALING, SUSPENDED
    ticks_executed: int = 0
    interrupts_handled: int = 0

class FIBOSRuntime:
    """
    Cybernetic Microkernel OS (`v3.0`).
    Schedules mounted FIBKernel processes, dispatches input queues, routes 0.0001
    algedonic interrupts across parent/child hierarchies, and audits system health per tick.
    """

    def __init__(self, os_name: str = "FIB_Cybernetic_OS"):
        self.os_name = os_name
        self.clock_tick: int = 0
        self.process_table: Dict[int, ProcessControlBlock] = {}
        self.irq_log: List[Dict[str, Any]] = []
        self._next_pid: int = 1

    def mount_process(self, kernel: FIBKernel, priority: int = 1) -> int:
        """Mounts a FIBKernel (adapter or nested VSM node) into the OS Process Table."""
        pid = self._next_pid
        self._next_pid += 1
        # Ensure closed-loop immune reflex is active under OS management
        kernel.auto_audit = True
        self.process_table[pid] = ProcessControlBlock(
            pid=pid,
            kernel=kernel,
            priority=priority,
        )
        return pid

    def tick(self, workload_map: Dict[int, Any]) -> Dict[str, Any]:
        """
        Advances the OS system clock by 1 tick:
        1. Schedules processes by priority (bottom-up: child units -> parent executives).
        2. Executes each process's 1.0 -> (3 x 0.3333) + 0.0001 processor pipeline.
        3. Logs 0.0001 algedonic interrupts (IRQs) and updates Process Control Block states.
        """
        self.clock_tick += 1
        tick_events: List[Dict[str, Any]] = []

        # Schedule highest priority first (e.g., priority=10 children before priority=1 parent)
        scheduled_pcbs = sorted(
            self.process_table.values(),
            key=lambda pcb: pcb.priority,
            reverse=True,
        )

        for pcb in scheduled_pcbs:
            if pcb.status == "SUSPENDED":
                continue

            if pcb.pid not in workload_map:
                continue

            pcb.status = "RUNNING"
            raw_input = workload_map[pcb.pid]
            step_result = pcb.kernel.step(raw_input)
            pcb.ticks_executed += 1

            # Track 0.0001 Algedonic Interrupts (IRQs)
            irq_count = len(step_result["emerged_this_cycle"]) + len(step_result["escalated_to_parent"])
            if irq_count > 0:
                pcb.interrupts_handled += irq_count
                self.irq_log.append({
                    "tick": self.clock_tick,
                    "pid": pcb.pid,
                    "process": pcb.kernel.name,
                    "emerged": step_result["emerged_this_cycle"],
                    "escalated": step_result["escalated_to_parent"],
                })

            # Update PCB health status based on closed-loop self-audit
            if step_result["self_audit_compliant"]:
                pcb.status = "READY"
            else:
                pcb.status = "HEALING"

            tick_events.append({
                "pid": pcb.pid,
                "process": pcb.kernel.name,
                "status": pcb.status,
                "output": step_result["output"],
                "emerged": step_result["emerged_this_cycle"],
                "escalated": len(step_result["escalated_to_parent"]),
            })

        return {
            "os": self.os_name,
            "tick": self.clock_tick,
            "events": tick_events,
            "system_health": self.system_audit(),
        }

    def system_audit(self) -> Dict[str, Any]:
        """Runs a global Topological & Trajectory Audit across every active OS process."""
        reports = {}
        all_healthy = True
        for pid, pcb in self.process_table.items():
            if pcb.ticks_executed == 0:
                continue
            verdict = audit_kernel(pcb.kernel)
            reports[f"PID_{pid}_{pcb.kernel.name}"] = {
                "compliant": verdict["compliant"],
                "basin": verdict["trajectory"]["basin"],
                "os_status": pcb.status,
            }
            if not verdict["compliant"]:
                all_healthy = False

        return {
            "all_processes_compliant": all_healthy,
            "total_irqs_routed": len(self.irq_log),
            "processes": reports,
        }
