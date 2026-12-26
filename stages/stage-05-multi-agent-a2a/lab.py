"""Stage 05: Multi-Agent Topologies & A2A Protocols (Typed state + Weighted voting).

Run: python3 stages/stage-05-multi-agent-a2a/lab.py
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentMessage:
    sender: str
    proposal: str
    confidence: float
    evidence_count: int


def run_researcher() -> AgentMessage:
    return AgentMessage("Researcher", "use_cache_with_ttl", confidence=0.82, evidence_count=4)


def run_coder() -> AgentMessage:
    return AgentMessage("Coder", "use_direct_api", confidence=0.75, evidence_count=1)


def run_reviewer() -> AgentMessage:
    return AgentMessage("Reviewer", "use_cache_with_ttl", confidence=0.90, evidence_count=3)


def resolve_conflict(messages: list[AgentMessage], role_weights: dict[str, float]) -> str:
    scores: dict[str, float] = {}
    for msg in messages:
        weight = role_weights.get(msg.sender, 1.0)
        scores[msg.proposal] = scores.get(msg.proposal, 0.0) + (msg.confidence * weight)
    return max(scores, key=lambda k: scores[k])


def run_demo() -> dict[str, object]:
    messages = [run_researcher(), run_coder(), run_reviewer()]
    weights = {"Researcher": 1.0, "Coder": 1.2, "Reviewer": 1.5}
    winner = resolve_conflict(messages, weights)
    return {"messages": messages, "winner": winner}


if __name__ == "__main__":
    result = run_demo()
    for m in result["messages"]:
        print(f"  [{m.sender}] -> {m.proposal} (conf={m.confidence})")
    print("Winning decision (weighted vote):", result["winner"])
