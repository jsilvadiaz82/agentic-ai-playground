import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

run_demo = _lab.run_demo

def test_maps_click_center_and_detects_diff():
    mark, coords, changed = run_demo()
    assert mark == 4
    assert coords == (510, 276)
    assert changed is True
