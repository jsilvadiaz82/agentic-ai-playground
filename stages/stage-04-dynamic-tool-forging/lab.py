"""Stage 04: Dynamic Tool Forging & Discovery (Doc -> AST-checked wrapper -> Registry).

Run: python3 stages/stage-04-dynamic-tool-forging/lab.py
"""
from __future__ import annotations

import ast
import re
from typing import Callable


RAW_API_DOC = """
ENDPOINT: GET /v1/fx-rate
PARAM: pair (str) - e.g. USD_CAD
RETURNS: float conversion rate
"""


def parse_api_doc(doc: str) -> dict[str, str]:
    endpoint = re.search(r"ENDPOINT:\s*(.+)", doc)
    param = re.search(r"PARAM:\s*(\w+)", doc)
    if not endpoint or not param:
        raise ValueError("Could not parse raw API doc.")
    return {"endpoint": endpoint.group(1).strip(), "param": param.group(1).strip()}


def generate_wrapper_source(spec: dict[str, str], fn_name: str = "forged_fx_tool") -> str:
    return (
        f"def {fn_name}({spec['param']}: str) -> dict:\n"
        f"    return {{'endpoint': {spec['endpoint']!r}, 'input': {spec['param']}, 'mock_rate': 1.38}}\n"
    )


def validate_ast(source: str) -> None:
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            raise ValueError("Imports are forbidden in forged tools.")


def forge_and_register(doc: str, registry: dict[str, Callable]) -> str:
    spec = parse_api_doc(doc)
    source = generate_wrapper_source(spec)
    validate_ast(source)
    namespace: dict[str, object] = {}
    exec(compile(source, "<forged>", "exec"), {"__builtins__": {}}, namespace)
    fn = namespace["forged_fx_tool"]
    assert callable(fn)
    # Sandbox smoke test before registering
    probe = fn("USD_CAD")
    assert probe["mock_rate"] == 1.38
    registry["forged_fx_tool"] = fn
    return source


if __name__ == "__main__":
    registry: dict[str, Callable] = {}
    code = forge_and_register(RAW_API_DOC, registry)
    print("Forged tool code:\n" + code)
    print("Test call result:", registry["forged_fx_tool"]("USD_CAD"))
