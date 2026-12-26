"""Stage 06: Agentic Memory & Latent State (Episodic compression & restore).

Run: python3 stages/stage-06-agentic-memory/lab.py
"""
from __future__ import annotations

import json
from dataclasses import dataclass


@dataclass(frozen=True)
class MemoryEvent:
    turn: int
    text: str
    priority: int  # 1=noise, 5=critical fact


def compress_session(events: list[MemoryEvent], max_chars: int = 160) -> str:
    """Keep highest-priority events first (semantic eviction) and serialize compact state."""
    ranked = sorted(events, key=lambda e: (-e.priority, -e.turn))
    kept: list[dict[str, object]] = []
    used = 0
    for ev in ranked:
        if used + len(ev.text) > max_chars:
            continue
        kept.append({"turn": ev.turn, "fact": ev.text})
        used += len(ev.text)
    return json.dumps({"episodic_snapshot": sorted(kept, key=lambda x: int(x["turn"]))})


def restore_session(snapshot_json: str) -> list[str]:
    data = json.loads(snapshot_json)
    return [item["fact"] for item in data["episodic_snapshot"]]


if __name__ == "__main__":
    session = [
        MemoryEvent(1, "User said hello and asked how the day is going.", priority=1),
        MemoryEvent(2, "Target market is Amazon.ca FBA in CAD.", priority=5),
        MemoryEvent(3, "Casual joke about coffee.", priority=1),
        MemoryEvent(4, "Minimum ROI buy gate is 30% and $2.50 CAD profit.", priority=5),
    ]
    snapshot = compress_session(session, max_chars=120)
    print("Compressed snapshot:", snapshot)
    print("Restored on new worker:", restore_session(snapshot))
