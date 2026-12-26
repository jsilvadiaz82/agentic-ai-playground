"""Stage 12: Trajectory Evals & Shadow Swarms (5% shadow traffic + CI merge gate).

Run: python3 stages/stage-12-trajectory-evals/lab.py
"""
from __future__ import annotations


GOLDEN_DAG = ["parse_request", "validate_policy", "query_db", "format_reply"]


def should_shadow_route(request_id: int, percent: int = 5) -> bool:
    return (request_id % 100) < percent


def diff_trajectory(golden: list[str], candidate: list[str]) -> list[str]:
    issues: list[str] = []
    if golden != candidate:
        issues.append(f"Expected trajectory {golden}, got {candidate}")
    return issues


def ci_merge_gate(golden: list[str], candidate: list[str]) -> dict[str, object]:
    diffs = diff_trajectory(golden, candidate)
    return {"pass": len(diffs) == 0, "issues": diffs}


if __name__ == "__main__":
    shadow_hits = [i for i in range(100) if should_shadow_route(i, percent=5)]
    print(f"Shadow-routed requests ({len(shadow_hits)}%): {shadow_hits}")

    good_v2 = ["parse_request", "validate_policy", "query_db", "format_reply"]
    bad_v2 = ["parse_request", "query_db", "format_reply"]  # skipped validate_policy!

    print("Good v2 gate:", ci_merge_gate(GOLDEN_DAG, good_v2))
    print("Bad v2 gate:", ci_merge_gate(GOLDEN_DAG, bad_v2))
