"""Stage 03: Durable Execution & State Machines (Crash + Resume).

Run: python3 stages/stage-03-durable-execution/lab.py
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


NODES = ["fetch_invoice", "validate_amount", "await_slack_approval", "execute_payment", "done"]


def save_checkpoint(path: Path, state: dict[str, Any]) -> None:
    path.write_text(json.dumps(state, indent=2), encoding="utf-8")


def load_checkpoint(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"current_node": NODES[0], "approved": False, "history": []}
    return json.loads(path.read_text(encoding="utf-8"))


def run_until_pause(path: Path, approval_granted: bool = False) -> dict[str, Any]:
    state = load_checkpoint(path)
    while state["current_node"] != "done":
        node = state["current_node"]
        if node == "fetch_invoice":
            state["invoice_id"] = "INV-2026-042"
            state["history"].append(node)
            state["current_node"] = "validate_amount"
        elif node == "validate_amount":
            state["amount_cad"] = 480.0
            state["history"].append(node)
            state["current_node"] = "await_slack_approval"
        elif node == "await_slack_approval":
            if not approval_granted:
                state["status"] = "PAUSED_WAITING_FOR_HUMAN"
                save_checkpoint(path, state)
                return state
            state["approved"] = True
            state["history"].append(node)
            state["current_node"] = "execute_payment"
        elif node == "execute_payment":
            state["history"].append(node)
            state["current_node"] = "done"
            state["status"] = "COMPLETED"
        save_checkpoint(path, state)
    return state


if __name__ == "__main__":
    ckpt = Path(__file__).parent / ".checkpoint_demo.json"
    if ckpt.exists():
        ckpt.unlink()
    paused = run_until_pause(ckpt, approval_granted=False)
    print("Run 1 (before crash):", paused["status"], "at node:", paused["current_node"])
    resumed = run_until_pause(ckpt, approval_granted=True)
    print("Run 2 (after restart + approval):", resumed["status"], "history:", resumed["history"])
    ckpt.unlink(missing_ok=True)
