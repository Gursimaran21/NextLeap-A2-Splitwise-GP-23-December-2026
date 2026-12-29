from pathlib import Path
import json
import pandas as pd
import tempfile

from src.evidence_log import looks_like_pii, is_http_url, url_or_note_ok, dup_ids, load_json_df, save_json_df, agreement_summary


def test_pii_and_url_helpers():
    assert looks_like_pii('test@example.com')
    assert looks_like_pii('call +919876543210')
    assert not looks_like_pii('split was confusing')
    assert is_http_url('https://example.com')
    assert not is_http_url('http://example.com')
    assert url_or_note_ok('https://example.com/x')
    assert url_or_note_ok('Public page note')
    assert not url_or_note_ok('')


def test_dup_ids_and_json_df_roundtrip():
    df = pd.DataFrame([{'id':'1'},{'id':'2'},{'id':'1'}])
    assert dup_ids(df) == ['1']
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / 'x.json'
        save_json_df(p, df)
        loaded = load_json_df(p, pd.DataFrame())
        assert len(loaded) == 3
        missing = load_json_df(Path(td) / 'missing.json', pd.DataFrame([{'a':1}]))
        assert missing.iloc[0]['a'] == 1


def test_agreement_summary():
    df = pd.DataFrame([
        {'error':'', 'theme_match':True, 'stage_match':False, 'signal_match':True},
        {'error':'', 'theme_match':False, 'stage_match':False, 'signal_match':True},
    ])
    s = agreement_summary(df)
    assert s['rows'] == 2
    assert s['theme_agreement_pct'] == 50.0
    assert s['signal_agreement_pct'] == 100.0

if __name__ == '__main__':
    test_pii_and_url_helpers()
    test_dup_ids_and_json_df_roundtrip()
    test_agreement_summary()
    print('ok')
