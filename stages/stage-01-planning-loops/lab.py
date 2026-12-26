"""Stage 01: Autonomous Planning & Reasoning Loops.

Run: python3 stages/stage-01-planning-loops/lab.py
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class PlanState:
    goal: str
    steps: list[str]
    completed: list[dict[str, str]] = field(default_factory=list)
    critique_log: list[str] = field(default_factory=list)


def draft_initial_plan(goal: str) -> list[str]:
    return [
        f"1. Gather raw requirements for: {goal}",
        "2. Use cached legacy summary without checking live schema",
        "3. Write transformation script directly to production",
        "4. Skip dry-run validation to save time",
        "5. Send completion report to stakeholders",
    ]


def execute_step(step: str) -> dict[str, str]:
    # Simulated deterministic execution of step 1 discovering a mismatch
    return {
        "step": step,
        "output": "Schema mismatch detected: column 'net_cad' renamed to 'net_profit_cad'.",
        "status": "warning",
    }


def critique_output(result: dict[str, str]) -> str:
    if "Schema mismatch" in result["output"]:
        return "CRITICAL: Legacy cache is stale. Rewrite steps 2-5 to fetch live schema and add dry-run check."
    return "OK: Proceed with remaining plan."


def replan_remaining_steps(critique: str) -> list[str]:
    if "CRITICAL" in critique:
        return [
            "2. Fetch live schema contract before transforming",
            "3. Update field mapping ('net_cad' -> 'net_profit_cad') in staging",
            "4. Run automated dry-run & unit tests on sample rows",
            "5. Publish verified report + schema-drift note",
        ]
    return []


def run_demo(goal: str = "Sync Amazon.ca weekly profit report") -> PlanState:
    state = PlanState(goal=goal, steps=draft_initial_plan(goal))
    first_step = state.steps[0]
    result = execute_step(first_step)
    state.completed.append(result)

    critique = critique_output(result)
    state.critique_log.append(critique)

    new_tail = replan_remaining_steps(critique)
    if new_tail:
        state.steps = [first_step, *new_tail]
    return state


if __name__ == "__main__":
    final = run_demo()
    print("Goal:", final.goal)
    print("Step 1 output:", final.completed[0]["output"])
    print("Critique:", final.critique_log[0])
    print("\nUpdated 5-step plan:")
    for s in final.steps:
        print(" ", s)
