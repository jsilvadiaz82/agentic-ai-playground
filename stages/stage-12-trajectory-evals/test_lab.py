import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

GOLDEN_DAG = _lab.GOLDEN_DAG
ci_merge_gate = _lab.ci_merge_gate
should_shadow_route = _lab.should_shadow_route

def test_shadow_rate_and_ci_gate():
    assert sum(should_shadow_route(i, 5) for i in range(100)) == 5
    assert ci_merge_gate(GOLDEN_DAG, GOLDEN_DAG)['pass'] is True
    assert ci_merge_gate(GOLDEN_DAG, ['parse_request', 'query_db'])['pass'] is False
