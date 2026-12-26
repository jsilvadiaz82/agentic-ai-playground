import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

MemoryEvent = _lab.MemoryEvent
compress_session = _lab.compress_session
restore_session = _lab.restore_session

def test_evicts_low_priority_and_restores_facts():
    events = [
        MemoryEvent(1, 'Small talk about weather.', 1),
        MemoryEvent(2, 'ROI buy gate is 30%.', 5),
    ]
    snap = compress_session(events, max_chars=25)
    restored = restore_session(snap)
    assert restored == ['ROI buy gate is 30%.']
