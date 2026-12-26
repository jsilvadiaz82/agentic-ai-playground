"""Stage 11: Swarm FinOps & Cost Kill-Switches ($0.50 cap + model cascade).

Run: python3 stages/stage-11-finops-killswitch/lab.py
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class FinOpsState:
    max_budget_usd: float = 0.50
    max_depth: int = 8
    spent_usd: float = 0.0
    model: str = "frontier-pro"
    degraded: bool = False
    halted: bool = False


def step_with_guardrail(state: FinOpsState, projected_step_cost: float, depth: int) -> FinOpsState:
    if depth > state.max_depth:
        state.halted = True
        return state
    if state.spent_usd + projected_step_cost > state.max_budget_usd:
        state.halted = True
        state.degraded = True
        state.model = "flash-lite"
        return state
    state.spent_usd = round(state.spent_usd + projected_step_cost, 4)
    return state


def run_demo() -> FinOpsState:
    state = FinOpsState(max_budget_usd=0.50)
    for depth in range(1, 12):
        step_with_guardrail(state, projected_step_cost=0.14, depth=depth)
        if state.halted:
            break
    return state


if __name__ == "__main__":
    final = run_demo()
    print(
        f"Spent: ${final.spent_usd:.2f} | Halted: {final.halted} | "
        f"Degraded: {final.degraded} | Fallback model: {final.model}"
    )
