import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

run_demo = _lab.run_demo

def test_killswitch_halts_and_degrades():
    state = run_demo()
    assert state.halted is True
    assert state.degraded is True
    assert state.spent_usd <= 0.50
    assert state.model == 'flash-lite'
