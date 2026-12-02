import pytest
import mobile.savegallery as mod

CASES = [
    ("sgi_permission_first", (1,)),
    ("sgi_item_result", (1,)),
    ("sgi_atomic_write", (1,)),
    ("sgi_denied_guidance", (1,)),
    ("sgi_unique_name", (1,)),
    ("sgi_cleanup_partial", (1,)),
    ("load_savegallery", (1,)),
    ("build_savegallery", (1,)),
    ("render_savegallery", (1,)),
    ("validate_savegallery", (1,)),
    ("metrics_savegallery", (1,)),
    ("audit_savegallery", (1,)),
    ("fallback_savegallery", (1,)),
    ("determinism_savegallery", (1,)),
    ("replay_savegallery", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
