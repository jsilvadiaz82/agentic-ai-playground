import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

build_sample_actions = _lab.build_sample_actions
route_actions = _lab.route_actions

def test_groups_50_low_confidence_into_digest():
    routed = route_actions(build_sample_actions(50, 10))
    assert len(routed['daily_digest']) == 50
    assert len(routed['auto_executed']) == 10
