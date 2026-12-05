import pytest
import mobile.galleryvideo as mod

CASES = [
    ("gvd_predecode", (1,)),
    ("gvd_remount_resume", (1,)),
    ("gvd_release_on_switch", (1,)),
    ("gvd_last_frame", (1,)),
    ("gvd_orientation", (1,)),
    ("gvd_av_clock", (1,)),
    ("load_galleryvideo", (1,)),
    ("build_galleryvideo", (1,)),
    ("render_galleryvideo", (1,)),
    ("validate_galleryvideo", (1,)),
    ("metrics_galleryvideo", (1,)),
    ("audit_galleryvideo", (1,)),
    ("fallback_galleryvideo", (1,)),
    ("determinism_galleryvideo", (1,)),
    ("replay_galleryvideo", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
