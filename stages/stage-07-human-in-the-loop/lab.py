"""Stage 07: Human-in-the-Loop & Delegation (Confidence routing + daily digest).

Run: python3 stages/stage-07-human-in-the-loop/lab.py
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentAction:
    action_id: int
    description: str
    confidence: float


def route_actions(
    actions: list[AgentAction], confidence_threshold: float = 0.85
) -> dict[str, list[AgentAction]]:
    auto_executed: list[AgentAction] = []
    daily_digest: list[AgentAction] = []
    for action in actions:
        if action.confidence >= confidence_threshold:
            auto_executed.append(action)
        else:
            daily_digest.append(action)
    return {"auto_executed": auto_executed, "daily_digest": daily_digest}


def build_sample_actions(total_low: int = 50, total_high: int = 10) -> list[AgentAction]:
    low = [AgentAction(i, f"Low-conf refund check #{i}", 0.62) for i in range(1, total_low + 1)]
    high = [AgentAction(100 + i, f"Routine tag update #{i}", 0.96) for i in range(1, total_high + 1)]
    return low + high


if __name__ == "__main__":
    actions = build_sample_actions()
    routed = route_actions(actions, confidence_threshold=0.85)
    print(f"Auto-executed silently: {len(routed['auto_executed'])}")
    print(f"Grouped into 1 daily digest: {len(routed['daily_digest'])} items (1 ping, not 50!)")
