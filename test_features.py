import sys
sys.path.insert(0, "detection")
from bytecode_features import extract_features


def features_of(tmp_path, code):
    f = tmp_path / "c.bin"
    f.write_text(code)
    return extract_features(f)


def test_feature_count(tmp_path):
    assert len(features_of(tmp_path, "6001600101")) == 268


def test_push_data_is_skipped(tmp_path):
    # PUSH1 0x55: the 0x55 is data, not an SSTORE instruction
    assert features_of(tmp_path, "6055")[0x55] == 0
