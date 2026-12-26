from pathlib import Path
import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

run_until_pause = _lab.run_until_pause

def test_pause_and_resume_after_restart(tmp_path: Path):
    ckpt = tmp_path / 'ckpt.json'
    paused = run_until_pause(ckpt, approval_granted=False)
    assert paused['status'] == 'PAUSED_WAITING_FOR_HUMAN'
    resumed = run_until_pause(ckpt, approval_granted=True)
    assert resumed['status'] == 'COMPLETED'
    assert 'await_slack_approval' in resumed['history']
