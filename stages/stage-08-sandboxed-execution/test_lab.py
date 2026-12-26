import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

run_sandboxed = _lab.run_sandboxed

def test_blocks_network_and_runs_safe_code():
    assert run_sandboxed('print(2 + 2)')['output'] == '4'
    blocked = run_sandboxed('import urllib.request')
    assert blocked['ok'] is False and blocked['rolled_back'] is True
