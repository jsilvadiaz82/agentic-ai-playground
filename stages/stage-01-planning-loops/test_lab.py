import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

run_demo = _lab.run_demo

def test_replans_steps_2_to_5():
    state = run_demo()
    assert 'CRITICAL' in state.critique_log[0]
    assert len(state.steps) == 5
    assert 'live schema' in state.steps[1].lower()
