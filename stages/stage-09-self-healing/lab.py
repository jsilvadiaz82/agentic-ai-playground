"""Stage 09: Self-Healing & Automated Debugging (Trace -> reflect -> rewrite -> retry).

Run: python3 stages/stage-09-self-healing/lab.py
"""
from __future__ import annotations

import traceback


BUGGY_CODE = "def calc(a, b):\n    return a / b\nresult = calc(10, 0)"


def rewrite_on_traceback(code: str, tb_text: str) -> str:
    if "ZeroDivisionError" in tb_text:
        return "def calc(a, b):\n    return 0 if b == 0 else a / b\nresult = calc(10, 0)"
    return code


def self_heal(initial_code: str, max_retries: int = 3) -> dict[str, object]:
    code = initial_code
    attempts: list[str] = []
    for attempt in range(1, max_retries + 1):
        env: dict[str, object] = {}
        try:
            exec(compile(code, "<agent_code>", "exec"), {}, env)
            return {"ok": True, "attempt": attempt, "result": env.get("result"), "attempts": attempts}
        except Exception:
            tb = traceback.format_exc()
            attempts.append(tb.strip().splitlines()[-1])
            code = rewrite_on_traceback(code, tb)
    return {"ok": False, "attempt": max_retries, "attempts": attempts}


if __name__ == "__main__":
    outcome = self_heal(BUGGY_CODE)
    print("Self-heal outcome:", outcome)
