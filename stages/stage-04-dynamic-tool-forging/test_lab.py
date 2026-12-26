import pytest
import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("lab_" + Path(__file__).parent.name.replace("-", "_"), Path(__file__).with_name("lab.py"))
_lab = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _lab
_spec.loader.exec_module(_lab)

RAW_API_DOC = _lab.RAW_API_DOC
forge_and_register = _lab.forge_and_register
validate_ast = _lab.validate_ast

def test_forges_and_registers_tool():
    reg = {}
    forge_and_register(RAW_API_DOC, reg)
    assert reg['forged_fx_tool']('USD_CAD')['mock_rate'] == 1.38

def test_blocks_unsafe_import():
    with pytest.raises(ValueError):
        validate_ast('import os')
