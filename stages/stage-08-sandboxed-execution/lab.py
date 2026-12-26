"""Stage 08: Sandboxed Execution & MicroVMs (AST policy + timeout + rollback).

Run: python3 stages/stage-08-sandboxed-execution/lab.py
"""
from __future__ import annotations

import ast
import subprocess
import sys


BLOCKED_IMPORTS = {"urllib", "requests", "socket", "http", "subprocess"}


def check_ast_policy(code: str) -> None:
    tree = ast.parse(code)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BLOCKED_IMPORTS:
                    raise PermissionError(f"Network/OS import blocked by sandbox: {root}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in BLOCKED_IMPORTS:
                raise PermissionError(f"Network/OS import blocked by sandbox: {root}")


def run_sandboxed(code: str, timeout_s: float = 1.5) -> dict[str, object]:
    snapshot = {"balance": 100}
    try:
        check_ast_policy(code)
        proc = subprocess.run(
            [sys.executable, "-I", "-c", code],
            capture_output=True,
            text=True,
            timeout=timeout_s,
            check=False,
        )
        if proc.returncode != 0:
            return {"ok": False, "error": proc.stderr.strip(), "rolled_back": True, "state": snapshot}
        return {"ok": True, "output": proc.stdout.strip(), "rolled_back": False, "state": snapshot}
    except (PermissionError, subprocess.TimeoutExpired) as exc:
        return {"ok": False, "error": str(exc), "rolled_back": True, "state": snapshot}


if __name__ == "__main__":
    print("Safe code:", run_sandboxed("print(sum(range(5)))"))
    print("Network attempt:", run_sandboxed("import urllib.request\nprint('nope')"))
    print("Timeout attempt:", run_sandboxed("while True: pass", timeout_s=0.3))
